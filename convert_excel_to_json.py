#!/usr/bin/env python3
"""Convert EMSA MRV Excel file to website JSON files.

Usage:
  python3 convert_excel_to_json.py [year] [excel_file]

  year       - reporting year (default: 2024)
  excel_file - path to Excel file (default: auto-detected from data/ dir)
"""

import json
import openpyxl
import re
import sys
import glob
from collections import defaultdict

YEAR = int(sys.argv[1]) if len(sys.argv) > 1 else 2024


def latest_version_file(year):
    """Pick the highest-numbered data/{year}-v<N>-*.xlsx file. Plain
    alphabetical sort breaks once a version number crosses a digit
    boundary (e.g. 'v100' sorts before 'v67'), so sort by the parsed
    integer instead."""
    pattern = f'data/{year}-v*.xlsx'
    matches = glob.glob(pattern)
    if not matches:
        print(f"ERROR: No Excel file found matching {pattern}")
        sys.exit(1)

    def version(path):
        m = re.search(r'-v(\d+)-', path)
        return int(m.group(1)) if m else -1

    return max(matches, key=version)


if len(sys.argv) > 2:
    EXCEL_FILE = sys.argv[2]
else:
    EXCEL_FILE = latest_version_file(YEAR)

# 2024 onward: EMSA splits each reporting period into "Full ERs" and
# "Partial ERs" sheets, with an expanded column set (CO2eq, company, ETS
# scope, fuel_tonnes). 2020-2023: a single sheet named just the year,
# a narrower column set, and no company or CO2eq data at all - the
# regulation's schema before the 2024 expansion.
LEGACY_YEAR = YEAR < 2024

SHEET_FULL   = f'{YEAR} Full ERs'
SHEET_PARTIAL = f'{YEAR} Partial ERs'
HEADER_ROWS  = 3  # skip first 3 rows (headers)

# Column indices (0-based)
COL_IMO = 0
COL_NAME = 1
COL_TYPE = 2
COL_EFFICIENCY = 4
COL_REGISTRY = 5
COL_COMPANY_IMO = 8   # Company/DoC holder IMO number
COL_COMPANY = 9
COL_FUEL  = 23       # Total fuel consumption [m tonnes]
COL_CO2   = 28       # Total CO₂ emissions [m tonnes]
COL_CO2EQ = 58       # Total CO2eq emissions [m tonnes]
COL_CO2EQ_ETS = 67   # CO2eq emissions to be reported under Directive 2003/87/EC [m tonnes]
COL_FPT_MASS = 74    # Fuel consumption per transport work (mass)
COL_FPT_VOLUME = 76  # (volume)
COL_FPT_DWT = 78     # (dwt)
COL_FPT_PAX = 80     # (pax)
COL_FPT_FREIGHT = 82 # (freight)

FPT_COLS = {
    'mass': COL_FPT_MASS,
    'volume': COL_FPT_VOLUME,
    'dwt': COL_FPT_DWT,
    'pax': COL_FPT_PAX,
    'freight': COL_FPT_FREIGHT,
}

# Legacy (pre-2024) single-sheet column indices - same IMO/name/type/
# efficiency/registry positions as the modern schema, but fuel/CO2/FPT
# columns sit earlier since the expanded ETS/CO2eq columns don't exist yet.
LEGACY_COL_FUEL = 22
LEGACY_COL_CO2  = 24
LEGACY_FPT_COLS = {
    'mass': 34,
    'volume': 35,
    'dwt': 36,
    'pax': 37,
    'freight': 38,
}

# Company grouping by company IMO numbers (subsidiaries share parent IMO)
# group_name -> list of company IMO numbers
COMPANY_GROUPS = {
    'MSC Group': ['1535947', '0750415', '5908969'],
    'Maersk': ['5808451', '1135952'],
    'CMA CGM Group': ['5427869', '5463827', '0194433', '6376154', '1826240'],
    'Carnival Corporation': ['0196718', '5375992', '1996500', '2057932', '1890038'],
    'Evergreen Marine': ['0344771', '4201057'],
}


def parse_float(val):
    """Parse a cell value to float, returning None for invalid values."""
    if val is None:
        return None
    if isinstance(val, (int, float)):
        return float(val) if val != 0 else None
    s = str(val).strip()
    if s in ('', 'N/A', 'Division by zero!', '0', '0.0'):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def parse_str(val):
    """Parse a cell value to string."""
    if val is None:
        return ''
    return str(val).strip()


def load_registry_mapping():
    """Load registry -> country mapping from existing data."""
    with open('data/registry_country_mapping.json') as f:
        return json.load(f)


def build_company_imo_lookup():
    """Build company_imo -> group_name lookup from COMPANY_GROUPS."""
    lookup = {}
    for group, imos in COMPANY_GROUPS.items():
        for imo in imos:
            lookup[imo] = group
    return lookup


def load_sheet(ws, registry_map, seen_imos=None):
    """Parse a Full or Partial ERs worksheet, return list of ship dicts."""
    if seen_imos is None:
        seen_imos = set()
    ships = []
    skipped = 0
    for row in ws.iter_rows(min_row=HEADER_ROWS + 1, values_only=True):
        imo = parse_str(row[COL_IMO])
        if not imo or imo == 'N/A':
            skipped += 1
            continue
        if imo in seen_imos:
            skipped += 1
            continue

        co2eq = parse_float(row[COL_CO2EQ])
        if co2eq is None or co2eq <= 0:
            skipped += 1
            continue

        fpt = {}
        for key, col in FPT_COLS.items():
            val = parse_float(row[col])
            if val is not None:
                fpt[key] = round(val, 2)

        registry = parse_str(row[COL_REGISTRY])
        country = registry_map.get(registry, registry)

        fuel  = parse_float(row[COL_FUEL])
        co2   = parse_float(row[COL_CO2])
        c_factor = round(co2 / fuel, 4) if (fuel and fuel > 0 and co2 and co2 > 0) else None

        # CO2eq emissions to be reported under Directive 2003/87/EC (EU ETS) -
        # EMSA already applies the intra/extra-EU voyage-counting rules here,
        # so this is the correct ETS-scope tonnage, not total co2eq. Column
        # only exists from the 2024 schema onward; defaults to 0 for ships
        # with no EU/EEA-touching voyages.
        co2eq_ets = parse_float(row[COL_CO2EQ_ETS]) if len(row) > COL_CO2EQ_ETS else None

        ship = {
            'imo': imo,
            'name': parse_str(row[COL_NAME]),
            'type': parse_str(row[COL_TYPE]),
            'efficiency': parse_str(row[COL_EFFICIENCY]),
            'registry': registry,
            'company': parse_str(row[COL_COMPANY]),
            'company_imo': parse_str(row[COL_COMPANY_IMO]),
            'co2eq': round(co2eq, 2),
            'co2eq_ets': round(co2eq_ets, 2) if co2eq_ets else 0,
            'country': country,
            'fuel_per_transport': fpt,
        }
        if c_factor is not None:
            ship['c_factor']     = c_factor
            ship['fuel_tonnes']  = round(fuel, 2)
        ships.append(ship)
        seen_imos.add(imo)
    return ships, skipped


def load_legacy_sheet(ws, registry_map):
    """Parse a pre-2024 single-sheet workbook: no Full/Partial split, no
    company or CO2eq columns, only `co2` (not `co2eq`)."""
    ships = []
    skipped = 0
    seen_imos = set()
    for row in ws.iter_rows(min_row=HEADER_ROWS + 1, values_only=True):
        imo = parse_str(row[COL_IMO])
        if not imo or imo == 'N/A' or imo in seen_imos:
            skipped += 1
            continue

        co2 = parse_float(row[LEGACY_COL_CO2])
        if co2 is None or co2 <= 0:
            skipped += 1
            continue

        fpt = {}
        for key, col in LEGACY_FPT_COLS.items():
            val = parse_float(row[col])
            if val is not None:
                fpt[key] = round(val, 2)

        registry = parse_str(row[COL_REGISTRY])
        country = registry_map.get(registry, registry)

        fuel = parse_float(row[LEGACY_COL_FUEL])
        c_factor = round(co2 / fuel, 4) if (fuel and fuel > 0) else None

        ship = {
            'imo': imo,
            'name': parse_str(row[COL_NAME]),
            'type': parse_str(row[COL_TYPE]),
            'registry': registry,
            'country': country,
            'co2': round(co2, 2),
            'fuel_per_transport': fpt,
        }
        if c_factor is not None:
            ship['c_factor'] = c_factor
        ships.append(ship)
        seen_imos.add(imo)
    return ships, skipped


def main():
    print(f"Loading {EXCEL_FILE}...")
    wb = openpyxl.load_workbook(EXCEL_FILE, read_only=True, data_only=True)

    registry_map = load_registry_mapping()

    co2_field = 'co2' if LEGACY_YEAR else 'co2eq'

    if LEGACY_YEAR:
        # Pre-2024: one sheet, named just the year, no Full/Partial split.
        ships, skipped = load_legacy_sheet(wb[str(YEAR)], registry_map)
        print(f"  {YEAR}: {len(ships)} ships ({skipped} skipped)")
    else:
        # Load Full ERs first
        full_ships, full_skipped = load_sheet(wb[SHEET_FULL], registry_map)
        seen_imos = {s['imo'] for s in full_ships}
        print(f"  Full ERs:    {len(full_ships)} ships ({full_skipped} skipped)")

        # Load Partial ERs, skipping IMOs already in Full ERs
        partial_ships, partial_skipped = load_sheet(wb[SHEET_PARTIAL], registry_map, seen_imos)
        print(f"  Partial ERs: {len(partial_ships)} ships ({partial_skipped} skipped)")

        ships = full_ships + partial_ships
        skipped = full_skipped + partial_skipped

    wb.close()
    print(f"Total: {len(ships)} ships ({skipped} skipped)")

    # Sort by co2(eq) descending, assign ranks
    ships.sort(key=lambda s: s[co2_field], reverse=True)
    for i, ship in enumerate(ships):
        ship['rank'] = i + 1

    # Strip company_imo from output (only used for grouping)
    ships_output = []
    for ship in ships:
        s = {k: v for k, v in ship.items() if k != 'company_imo'}
        ships_output.append(s)

    total_co2 = round(sum(s[co2_field] for s in ships), 2)

    # 1. Write main ships data
    ships_data = {
        'total_ships': len(ships_output),
        f'total_{co2_field}': total_co2,
        'ships': ships_output,
    }
    with open(f'json/{YEAR}_ships_data.json', 'w') as f:
        json.dump(ships_data, f, separators=(',', ':'))
    print(f"Wrote json/{YEAR}_ships_data.json: {len(ships)} ships, {total_co2:,.2f} total {co2_field.upper()}")

    # 2. Ships by type
    type_agg = defaultdict(lambda: {co2_field: 0.0, 'count': 0})
    for ship in ships:
        t = ship['type']
        type_agg[t][co2_field] += ship[co2_field]
        type_agg[t]['count'] += 1

    ships_by_type = sorted(
        [{'type': t, co2_field: round(d[co2_field], 2), 'count': d['count']}
         for t, d in type_agg.items()],
        key=lambda x: x[co2_field], reverse=True
    )
    with open(f'json/{YEAR}_ships_by_type.json', 'w') as f:
        json.dump(ships_by_type, f, separators=(',', ':'))
    print(f"Wrote json/{YEAR}_ships_by_type.json: {len(ships_by_type)} types")

    # 3. Countries top 20
    country_agg = defaultdict(lambda: {co2_field: 0.0, 'count': 0})
    for ship in ships:
        c = ship['country']
        if c:
            country_agg[c][co2_field] += ship[co2_field]
            country_agg[c]['count'] += 1

    countries_all = sorted(
        [{'country': c, co2_field: round(d[co2_field], 2), 'count': d['count']}
         for c, d in country_agg.items()],
        key=lambda x: x[co2_field], reverse=True
    )
    with open(f'json/{YEAR}_countries_top20.json', 'w') as f:
        json.dump(countries_all[:20], f, separators=(',', ':'))
    print(f"Wrote json/{YEAR}_countries_top20.json")

    if LEGACY_YEAR:
        # No company/company_imo column pre-2024 - nothing to aggregate.
        print("\nTop 3 ships:")
        for s in ships[:3]:
            print(f"  #{s['rank']} {s['name']} ({s['imo']}): {s[co2_field]:,.2f} {co2_field.upper()}")
        return

    # 4. Companies top 15 (grouped by company IMO, then by exact name)
    company_imo_lookup = build_company_imo_lookup()

    # First pass: aggregate by company IMO
    cimo_agg = defaultdict(lambda: {'co2eq': 0.0, 'co2eq_ets': 0.0, 'fuel': 0.0, 'count': 0, 'names': defaultdict(int)})
    for ship in ships:
        cimo = ship['company_imo']
        cimo_agg[cimo]['co2eq'] += ship['co2eq']
        cimo_agg[cimo]['co2eq_ets'] += ship.get('co2eq_ets', 0)
        cimo_agg[cimo]['count'] += 1
        cimo_agg[cimo]['names'][ship['company']] += 1
        cf = ship.get('c_factor', 0) or 0
        if cf > 0:
            cimo_agg[cimo]['fuel'] += ship['co2eq'] / cf

    # Second pass: merge grouped company IMOs, keep others as-is
    group_agg = defaultdict(lambda: {'co2eq': 0.0, 'co2eq_ets': 0.0, 'fuel': 0.0, 'count': 0})
    for cimo, data in cimo_agg.items():
        group = company_imo_lookup.get(cimo)
        if group:
            group_agg[group]['co2eq'] += data['co2eq']
            group_agg[group]['co2eq_ets'] += data['co2eq_ets']
            group_agg[group]['fuel'] += data['fuel']
            group_agg[group]['count'] += data['count']
        else:
            # Use the most common company name for this IMO
            label = max(data['names'], key=data['names'].get)
            group_agg[label]['co2eq'] += data['co2eq']
            group_agg[label]['co2eq_ets'] += data['co2eq_ets']
            group_agg[label]['fuel'] += data['fuel']
            group_agg[label]['count'] += data['count']

    def make_company(g, d):
        entry = {'company': g, 'co2eq': round(d['co2eq'], 2), 'co2eq_ets': round(d['co2eq_ets'], 2), 'count': d['count']}
        if d['fuel'] > 0:
            entry['c_factor'] = round(d['co2eq'] / d['fuel'], 4)
        return entry

    companies_all = sorted(
        [make_company(g, d) for g, d in group_agg.items()],
        key=lambda x: x['co2eq'], reverse=True
    )
    companies_top = companies_all[:15]

    with open(f'json/{YEAR}_companies_top15.json', 'w') as f:
        json.dump(companies_top, f, separators=(',', ':'))
    print(f"Wrote json/{YEAR}_companies_top15.json")

    with open(f'json/{YEAR}_companies_all.json', 'w') as f:
        json.dump(companies_all, f, separators=(',', ':'))
    print(f"Wrote json/{YEAR}_companies_all.json ({len(companies_all)} companies)")

    # Verification: check top 3 ships
    print("\nTop 3 ships:")
    for s in ships[:3]:
        print(f"  #{s['rank']} {s['name']} ({s['imo']}): {s['co2eq']:,.2f} CO2eq")


if __name__ == '__main__':
    main()
