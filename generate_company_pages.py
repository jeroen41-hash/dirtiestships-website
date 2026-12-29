#!/usr/bin/env python3
"""
Generate one static HTML page per shipping company under companies/<slug>.html.

Each page is a byte-for-byte copy of company.html's working template (same CSS,
nav, footer, and rendering JS), except:
  - <title>, meta description, canonical, and Open Graph/Twitter tags are
    baked in with the real company name and real aggregate numbers, so search
    engines and social-preview crawlers (which don't execute JS) see correct,
    unique metadata instead of company.html's generic placeholder.
  - getCompanyFromURL() falls back to the company's real name when no ?name=
    query param is present, so the existing fetch/render logic works unchanged.
  - The "Loading..." placeholder is replaced by the real totals and ship table,
    so the page has content before (or without) JS. company.html's own render
    replaces it once the data has loaded.

Run generate_ship_pages.py first: the ship links come from json/ship_slugs.json.

Also writes json/company_slugs.json, a {company name: slug} map consumed by
companies.html and charts.html to link directly to the static pages.

Re-run this whenever the ships dataset is refreshed (same cadence as
convert_excel_to_json.py / calculate_cii_ratings.py).
"""
import json
import os
import re
import html
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
SHIPS_FILE = os.path.join(BASE, "json", "2025_ships_data.json")
TEMPLATE_FILE = os.path.join(BASE, "company.html")
OUT_DIR = os.path.join(BASE, "companies")
SLUG_MAP_FILE = os.path.join(BASE, "json", "company_slugs.json")
SHIP_SLUG_FILE = os.path.join(BASE, "json", "ship_slugs.json")
SITE = "https://dirtiestships.com"

# companies.html/charts.html display these conglomerates under a parent label
# (see COMPANY_GROUPS in convert_excel_to_json.py, grouped by company IMO).
# That parent label never appears as a raw ship.company value, so company.html's
# own filter (s.company === companyName) already returns "No ships found" for
# these on the live site - a pre-existing bug, not introduced here. Member name
# strings below were extracted directly from the source MRV Excel file by
# cross-referencing each group's company IMO numbers; fix this list by re-running
# that extraction (see git history for the one-off script) if COMPANY_GROUPS in
# convert_excel_to_json.py changes.
COMPANY_GROUPS = {
    "MSC Group": [
        "MEDITERRANEAN SHIPPING CO SRL",
        "MSC Cruise Management UK Ltd",
        "MSC SHIPMANAGEMENT LIMITED",
        "MSC Shipmanagement Ltd",
    ],
    "Maersk": ["Maersk A/S", "Maersk Line, Limited-USA"],
    "CMA CGM Group": [
        "CMA CGM ASIA SHIPPING PTE LTD",
        "CMA CGM INTERNATIONAL SHIPPING COMPANY PTE LTD",
        "CMA CGM SA",
        "CMA SHIPS GERMANY GMBH",
        "CMA SHIPS SAS",
    ],
    "Carnival Corporation": [
        "Carnival Corp",
        "Carnival Plc",
        "Costa Crociere S.p.A.",
        "Holland America Line Limited",
        "Princess Cruise Lines Ltd",
    ],
    "Evergreen Marine": [
        "EVERGREEN MARINE CORP. (TAIWAN) LTD",
        "EVERGREEN SHIPPING HOLDINGS LTD",
    ],
}


def slugify(name: str) -> str:
    s = name.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = s.strip("-")
    s = s[:80].rstrip("-")
    return s or "company"


def build_slugs(names: list[str]) -> dict[str, str]:
    counts: dict[str, int] = {}
    slugs: dict[str, str] = {}
    for name in sorted(names):
        base = slugify(name)
        n = counts.get(base, 0)
        slug = base if n == 0 else f"{base}-{n + 1}"
        counts[base] = n + 1
        slugs[name] = slug
    return slugs


def js_string(value: str) -> str:
    """Safe double-quoted JS/JSON string literal for embedding in a <script>."""
    return json.dumps(value)


def ld_json(obj) -> str:
    """JSON for a <script type="application/ld+json"> tag, safe against a
    literal '</script' sequence inside a company name breaking out of the
    script element."""
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def company_names(ships: list[dict]) -> list[str]:
    """Every company that gets a page: raw 2025 names plus the group labels."""
    raw = dict.fromkeys((s.get("company") or "").strip() for s in ships)
    raw.pop("", None)
    return list(raw) + list(COMPANY_GROUPS)


def static_content(name: str, fleet: list[dict], ship_slugs: dict[str, str]) -> str:
    """Pre-rendered #content, mirroring the markup company.html's JS produces."""
    e = html.escape
    total = sum(s.get("co2eq") or 0 for s in fleet)
    rows = "".join(
        f'<tr><td class="rank">{i}</td>'
        f'<td><a class="fleet-link" href="ships/{ship_slugs[s["imo"]]}.html">{e(s["name"])}</a></td>'
        f'<td>{e(s.get("type") or "")}</td>'
        f'<td class="co2-value">{s.get("co2eq") or 0:,.2f}</td>'
        f'<td class="co2-value">{format(s["c_factor"], ".4f") if s.get("c_factor") else "-"}</td></tr>\n'
        for i, s in enumerate(fleet, 1)
    )
    return f"""        <div id="content">
            <div class="ship-hero"><div class="ship-hero-content"><div class="ship-hero-info">
                <h1 class="ship-hero-name">{e(name)}</h1>
                <div class="quick-stats">
                    <div class="quick-stat"><div class="quick-stat-value">{total / 1_000_000:.2f}M</div><div class="quick-stat-label">Tonnes CO2-eq</div></div>
                    <div class="quick-stat"><div class="quick-stat-value">{len(fleet)}</div><div class="quick-stat-label">Ships</div></div>
                </div>
            </div></div></div>
            <div class="chart-container">
                <div class="chart-title">Ships ({len(fleet)}) — Sorted by CO2-eq</div>
                <div class="table-container"><table>
                    <thead><tr><th>#</th><th>Ship Name</th><th>Type</th><th>CO2-eq (tonnes)</th><th>C-Factor</th></tr></thead>
                    <tbody>
{rows}                    </tbody>
                </table></div>
            </div>
        </div>
"""


def main() -> None:
    with open(SHIPS_FILE, encoding="utf-8") as f:
        data = json.load(f)
    ships = data.get("ships", data)

    by_company: dict[str, list[dict]] = defaultdict(list)
    for s in ships:
        by_company[(s.get("company") or "").strip()].append(s)

    slugs = build_slugs(company_names(ships))

    with open(SHIP_SLUG_FILE, encoding="utf-8") as f:
        ship_slugs = json.load(f)

    with open(SLUG_MAP_FILE, "w", encoding="utf-8") as f:
        json.dump(slugs, f, ensure_ascii=False, separators=(",", ":"))

    with open(TEMPLATE_FILE, encoding="utf-8") as f:
        template = f.read()

    # Pages live one directory down (companies/<slug>.html), so every relative
    # URL in the template (css/, images/, json/ fetches, nav hrefs) would
    # otherwise resolve against companies/ instead of the site root. A <base>
    # tag fixes all of them at once without rewriting each reference.
    old_doctype_head = "<head>\n    <!-- Google tag (gtag.js) -->\n"
    assert old_doctype_head in template, "company.html <head> opening changed - update old_doctype_head"
    new_doctype_head = f'<head>\n    <base href="{SITE}/">\n    <!-- Google tag (gtag.js) -->\n'
    template = template.replace(old_doctype_head, new_doctype_head, 1)

    old_head = (
        '    <meta name="description" content="View CO2 emissions data for this shipping company. '
        'See all ships and total emissions from EU MRV data.">\n'
        '    <meta name="robots" content="noindex, follow">\n'
        '    <link rel="canonical" href="https://dirtiestships.com/company.html">\n'
        "\n"
        "    <!-- Open Graph / Facebook -->\n"
        '    <meta property="og:type" content="website">\n'
        '    <meta property="og:site_name" content="Dirtiest Ships">\n'
        '    <meta property="og:image" content="https://dirtiestships.com/images/og-image.png">\n'
        '    <meta property="og:image:width" content="1200">\n'
        '    <meta property="og:image:height" content="630">\n'
        "\n"
        "    <!-- Twitter -->\n"
        '    <meta name="twitter:card" content="summary_large_image">\n'
        '    <meta name="twitter:image" content="https://dirtiestships.com/images/og-image.png">\n'
        "\n"
        '    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9641573711172527"\n'
        '     crossorigin="anonymous"></script>\n'
        "    <title>Company Details - Dirtiest Ships</title>\n"
        '    <script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://dirtiestships.com/"},{"@type":"ListItem","position":2,"name":"Companies","item":"https://dirtiestships.com/companies.html"},{"@type":"ListItem","position":3,"name":"Company Details"}]}</script>\n'
    )
    assert old_head in template, "company.html head block changed - update the generator's old_head string"

    old_js = (
        "        function getCompanyFromURL() {\n"
        "            const params = new URLSearchParams(window.location.search);\n"
        "            return params.get('name');\n"
        "        }\n"
    )
    assert old_js in template, "company.html getCompanyFromURL() changed - update the generator's old_js string"

    old_filter = "                        .filter(s => s.company === companyName)\n"
    assert old_filter in template, "company.html ship filter line changed - update the generator's old_filter string"

    old_load_fn = "        function loadCompanyData() {\n"
    assert old_load_fn in template, "company.html loadCompanyData() changed - update the generator's old_load_fn string"

    old_content = (
        '        <div id="content">\n'
        '            <div class="loading">Loading company data...</div>\n'
        "        </div>\n"
    )
    assert old_content in template, "company.html #content placeholder changed - update the generator's old_content string"

    os.makedirs(OUT_DIR, exist_ok=True)

    for name, slug in slugs.items():
        is_group = name in COMPANY_GROUPS
        members = COMPANY_GROUPS[name] if is_group else [name]
        fleet = sorted(
            (s for m in members for s in by_company.get(m, [])),
            key=lambda s: -(s.get("co2eq") or 0),
        )
        count = len(fleet)
        ships_label = f"{count} ship{'s' if count != 1 else ''}"
        total = sum(s.get("co2eq") or 0 for s in fleet)
        text = f"{name}: {ships_label} reported {total:,.0f} tonnes CO2-eq under EU MRV in 2025."
        if count > 1:
            text += f" Highest: {fleet[0]['name']} ({fleet[0]['co2eq']:,.0f} t). See emissions per ship."
        description = html.escape(text, quote=True)
        canonical = f"{SITE}/companies/{slug}.html"
        title = og_title = html.escape(f"{name} – CO2 Emissions of {ships_label}", quote=True)
        breadcrumb = ld_json({
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "Companies", "item": f"{SITE}/companies.html"},
                {"@type": "ListItem", "position": 3, "name": name},
            ],
        })

        new_head = (
            f'    <meta name="description" content="{description}">\n'
            '    <meta name="robots" content="index, follow">\n'
            f'    <link rel="canonical" href="{canonical}">\n'
            "\n"
            "    <!-- Open Graph / Facebook -->\n"
            '    <meta property="og:type" content="website">\n'
            f'    <meta property="og:url" content="{canonical}">\n'
            f'    <meta property="og:title" content="{og_title}">\n'
            f'    <meta property="og:description" content="{description}">\n'
            '    <meta property="og:site_name" content="Dirtiest Ships">\n'
            '    <meta property="og:image" content="https://dirtiestships.com/images/og-image.png">\n'
            '    <meta property="og:image:width" content="1200">\n'
            '    <meta property="og:image:height" content="630">\n'
            "\n"
            "    <!-- Twitter -->\n"
            '    <meta name="twitter:card" content="summary_large_image">\n'
            f'    <meta name="twitter:url" content="{canonical}">\n'
            f'    <meta name="twitter:title" content="{og_title}">\n'
            f'    <meta name="twitter:description" content="{description}">\n'
            '    <meta name="twitter:image" content="https://dirtiestships.com/images/og-image.png">\n'
            "\n"
            '    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9641573711172527"\n'
            '     crossorigin="anonymous"></script>\n'
            f"    <title>{title}</title>\n"
            f'    <script type="application/ld+json">{breadcrumb}</script>\n'
        )

        new_js = (
            "        function getCompanyFromURL() {\n"
            "            const params = new URLSearchParams(window.location.search);\n"
            f"            return params.get('name') || {js_string(name)};\n"
            "        }\n"
        )

        page = template.replace(old_head, new_head, 1).replace(old_js, new_js, 1)
        page = page.replace(old_content, static_content(name, fleet, ship_slugs), 1)

        if is_group:
            members_js = json.dumps(COMPANY_GROUPS[name])
            page = page.replace(old_filter, "                        .filter(s => companyMembers.includes(s.company))\n", 1)
            page = page.replace(
                old_load_fn,
                f"        const companyMembers = {members_js};\n\n{old_load_fn}",
                1,
            )

        out_path = os.path.join(OUT_DIR, f"{slug}.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(page)

    print(f"Generated {len(slugs)} company pages in {OUT_DIR}/")
    print(f"Wrote slug map: {SLUG_MAP_FILE}")


if __name__ == "__main__":
    main()
