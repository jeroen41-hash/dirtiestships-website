#!/usr/bin/env python3
"""
Generate one static HTML page per ship under ships/<slug>.html.

Same approach as generate_company_pages.py: each page is a byte-for-byte
copy of ship.html's working template (same CSS, nav, footer, and rendering
JS), except:
  - <title>, meta description, canonical, and Open Graph/Twitter tags are
    baked in with the real ship name/IMO/type/flag, so search engines and
    social-preview crawlers (which don't execute JS) see correct, unique
    metadata instead of ship.html's generic placeholder.
  - getIMOFromURL() falls back to the ship's real IMO when no ?id= query
    param is present, so the existing fetch/render logic works unchanged.
  - The "Loading..." placeholder is replaced by the real ship details and yearly
    emissions, so the page has content before (or without) JS. ship.html's own
    render replaces it once the data has loaded.
  - A short summary with links to the company and to other ships of the same
    company follows #content and stays on the page.

Covers every IMO that has ever appeared in any yearly ships file (2020-2025),
not just json/ship/*.json (vessel-spec scraping didn't cover every IMO, but
ship.html itself only needs yearly emissions data to render, so every IMO
in those files is a real, indexable page on the live site today).

Also writes json/ship_slugs.json, a {imo: slug} map consumed by index.html,
company.html, compare.html, cii.html, and ship.html itself to link directly
to the static pages.

Re-run this whenever the ships dataset is refreshed (same cadence as
convert_excel_to_json.py / calculate_cii_ratings.py).
"""
import json
import os
import re
import html
from collections import defaultdict

from generate_company_pages import build_slugs, company_names

BASE = os.path.dirname(os.path.abspath(__file__))
YEARS = ["2025", "2024", "2023", "2022", "2021", "2020"]
TEMPLATE_FILE = os.path.join(BASE, "ship.html")
OUT_DIR = os.path.join(BASE, "ships")
SLUG_MAP_FILE = os.path.join(BASE, "json", "ship_slugs.json")
SITE = "https://dirtiestships.com"


def slugify(name: str) -> str:
    s = name.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = s.strip("-")
    s = s[:60].rstrip("-")
    return s or "ship"


def js_string(value: str) -> str:
    return json.dumps(value)


def ld_json(obj) -> str:
    """JSON for a <script type="application/ld+json"> tag, safe against a
    literal '</script' sequence inside a ship/company name breaking out of
    the script element."""
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


# Readable singular nouns for titles, where the MRV type name isn't one already.
TYPE_LABELS = {
    "Passenger ship (Cruise Passenger ship)": "Cruise ship",
    "Other ship types (Offshore)": "Offshore vessel",
    "Other ship types": "Ship",
}
RELATED_SHIPS = 8


def tonnes(ship: dict, year: str) -> float:
    return ship["co2eq"] if year >= "2024" else ship["co2"]


def metric(year: str) -> str:
    return "CO2-eq" if year >= "2024" else "CO2"


def summary(ship: dict, year: str, fleet_size: int) -> str:
    return (
        f"{ship['name']} reported {tonnes(ship, year):,.0f} tonnes {metric(year)} under EU MRV in {year}, "
        f"rank #{ship['rank']:,} of {fleet_size:,} ships."
    )


def static_content(ship: dict, year: str, history: list[tuple[str, dict]], company_html: str) -> str:
    """Pre-rendered #content, mirroring the markup ship.html's JS produces."""
    e = html.escape
    flag = ship.get("country") or ship.get("registry") or ""
    rows = ""
    prev = None
    for y, s in history:
        value = tonnes(s, y)
        change, css = "-", ""
        if prev:
            pct = (value - prev) / prev * 100
            change, css = f"{pct:+.1f}%", "change-positive" if pct > 0 else "change-negative"
        rows += (
            f'<tr><td>{y}</td><td class="co2-value">{value:,.2f}</td><td>{metric(y)}</td>'
            f'<td>#{s["rank"]}</td><td class="{css}">{change}</td></tr>\n'
        )
        prev = value
    company = (
        f'<div class="quick-stat quick-stat-wide"><div class="quick-stat-value quick-stat-company">{company_html}</div>'
        '<div class="quick-stat-label">Company</div></div>'
        if company_html else ""
    )
    return f"""        <div id="content">
            <div class="ship-hero"><div class="ship-hero-content">
                <div class="ship-type-icon"></div>
                <div class="ship-hero-info">
                    <h1 class="ship-hero-name">{e(ship["name"])}</h1>
                    <div class="ship-hero-meta">
                        <span><span class="label">IMO:</span> <span class="value">{ship["imo"]}</span></span>
                        <span><span class="label">Type:</span> <span class="value">{e(ship["type"])}</span></span>
                        <span><span class="label">Flag:</span> <span class="value">{e(flag)}</span></span>
                    </div>
                    <div class="quick-stats">
                        <div class="quick-stat"><div class="quick-stat-value">#{ship["rank"]}</div><div class="quick-stat-label">{year} Rank</div></div>
                        <div class="quick-stat"><div class="quick-stat-value">{tonnes(ship, year):,.0f}</div><div class="quick-stat-label">Tonnes {metric(year)}</div></div>
                        {company}
                    </div>
                </div>
            </div></div>
            <div class="chart-container">
                <div class="chart-title">Annual Emissions History</div>
                <table class="emissions-table">
                    <thead><tr><th>Year</th><th>Emissions (tonnes)</th><th>Metric</th><th>Rank</th><th>Change</th></tr></thead>
                    <tbody>
{rows}                    </tbody>
                </table>
            </div>
        </div>
"""


def about_section(ship: dict, text: str, company_html: str, related: list[dict], slugs: dict[str, str]) -> str:
    """Summary and same-company links; sits outside #content so JS leaves it alone."""
    e = html.escape
    links = ""
    if related:
        items = "".join(f'<li><a href="ships/{slugs[s["imo"]]}.html">{e(s["name"])}</a></li>' for s in related)
        links = f"\n            <p>Other ships of {company_html}:</p>\n            <ul class=\"related-ships\">{items}</ul>"
    return f"""
        <section class="chart-container about-ship">
            <h2 class="chart-title">About {e(ship["name"])}</h2>
            <p>{e(text)}</p>{links}
        </section>
"""


def main() -> None:
    # by_year[year][imo] = ship dict, so we can pick the latest year with
    # data for each IMO, exactly like ship.html's own latestYear logic.
    by_year = {}
    for year in YEARS:
        with open(os.path.join(BASE, "json", f"{year}_ships_data.json"), encoding="utf-8") as f:
            data = json.load(f)
        ships = data.get("ships", data)
        by_year[year] = {s["imo"]: s for s in ships if s.get("imo")}

    all_imos = set()
    for year in YEARS:
        all_imos.update(by_year[year].keys())

    # Pick each ship's latest-year record for meta purposes, same order
    # ship.html uses: shipData['2025'] ? '2025' : (shipData['2024'] ? ... )
    latest = {}
    for imo in all_imos:
        for year in YEARS:
            ship = by_year[year].get(imo)
            if ship:
                latest[imo] = ship
                break

    slugs: dict[str, str] = {}
    seen_slugs: dict[str, int] = {}
    for imo in sorted(all_imos):
        ship = latest[imo]
        name = (ship.get("name") or "ship").strip()
        base = f"{slugify(name)}-{imo}"
        n = seen_slugs.get(base, 0)
        slug = base if n == 0 else f"{base}-{n + 1}"
        seen_slugs[base] = n + 1
        slugs[imo] = slug

    with open(SLUG_MAP_FILE, "w", encoding="utf-8") as f:
        json.dump(slugs, f, ensure_ascii=False, separators=(",", ":"))

    # Company links and same-company neighbours, from the 2025 fleet that
    # generate_company_pages.py builds its pages from.
    fleet_2025 = list(by_year["2025"].values())
    company_slugs = build_slugs(company_names(fleet_2025))
    by_company = defaultdict(list)
    for s in sorted(fleet_2025, key=lambda s: s["rank"]):
        by_company[(s.get("company") or "").strip()].append(s)

    with open(TEMPLATE_FILE, encoding="utf-8") as f:
        template = f.read()

    # Pages live one directory down (ships/<slug>.html), so every relative
    # URL in the template (css/, images/, json/ fetches, nav hrefs) would
    # otherwise resolve against ships/ instead of the site root. A <base>
    # tag fixes all of them at once without rewriting each reference.
    old_doctype_head = "<head>\n    <!-- Google tag (gtag.js) -->\n"
    assert old_doctype_head in template, "ship.html <head> opening changed - update old_doctype_head"
    new_doctype_head = f'<head>\n    <base href="{SITE}/">\n    <!-- Google tag (gtag.js) -->\n'
    template = template.replace(old_doctype_head, new_doctype_head, 1)

    old_head = (
        '    <meta name="description" content="View CO2 emissions data and historical trends for this ship. '
        'Track annual emissions from EU MRV data.">\n'
        '    <meta name="robots" content="noindex, follow">\n'
        '    <link rel="canonical" href="https://dirtiestships.com/ship.html">\n'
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
        "    <title>Ship Details - Dirtiest Ships</title>\n"
        '    <script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://dirtiestships.com/"},{"@type":"ListItem","position":2,"name":"Ships","item":"https://dirtiestships.com/"},{"@type":"ListItem","position":3,"name":"Ship Details"}]}</script>\n'
    )
    assert old_head in template, "ship.html head block changed - update the generator's old_head string"

    old_js = (
        "        function getIMOFromURL() {\n"
        "            const params = new URLSearchParams(window.location.search);\n"
        "            const encoded = params.get('id');\n"
        "            return encoded ? decodeId(encoded) : null;\n"
        "        }\n"
    )
    assert old_js in template, "ship.html getIMOFromURL() changed - update the generator's old_js string"

    old_content = (
        '        <div id="content">\n'
        '            <div class="loading">Loading ship data...</div>\n'
        "        </div>\n"
    )
    assert old_content in template, "ship.html #content placeholder changed - update the generator's old_content string"

    os.makedirs(OUT_DIR, exist_ok=True)

    for imo, slug in slugs.items():
        ship = latest[imo]
        name = ship.get("name") or "Unknown Ship"
        ship_type = ship.get("type") or "Ship"
        type_label = TYPE_LABELS.get(ship_type, ship_type)
        flag = ship.get("country") or ship.get("registry") or "unknown flag"
        history = [(y, by_year[y][imo]) for y in reversed(YEARS) if imo in by_year[y]]
        year = history[-1][0]

        company = (ship.get("company") or "").strip()
        company_html = html.escape(company)
        if company in company_slugs:
            company_html = f'<a href="companies/{company_slugs[company]}.html">{company_html}</a>'

        # The ships ranked just after this one (wrapping round), so links spread
        # evenly over a fleet instead of all pointing at its biggest emitters.
        # Only for ships in the 2025 data; older records may name a past company.
        fleet = by_company[company] if year == "2025" and company else []
        related = []
        if fleet:
            pos = next(i for i, s in enumerate(fleet) if s["imo"] == imo)
            related = (fleet[pos + 1:] + fleet[:pos])[:RELATED_SHIPS]

        text = summary(ship, year, len(by_year[year]))
        description = html.escape(f"{text} {type_label}, flag: {flag}, IMO {imo}.", quote=True)
        canonical = f"{SITE}/ships/{slug}.html"
        title = og_title = html.escape(f"{name} (IMO {imo}) – {type_label} CO2 Emissions", quote=True)
        breadcrumb = ld_json({
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "Ships", "item": f"{SITE}/"},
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
            "        function getIMOFromURL() {\n"
            "            const params = new URLSearchParams(window.location.search);\n"
            "            const encoded = params.get('id');\n"
            f"            return encoded ? decodeId(encoded) : {js_string(imo)};\n"
            "        }\n"
        )

        page = template.replace(old_head, new_head, 1).replace(old_js, new_js, 1)
        page = page.replace(
            old_content,
            static_content(ship, year, history, company_html)
            + about_section(ship, text, company_html, related, slugs),
            1,
        )

        out_path = os.path.join(OUT_DIR, f"{slug}.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(page)

    print(f"Generated {len(slugs)} ship pages in {OUT_DIR}/")
    print(f"Wrote slug map: {SLUG_MAP_FILE}")


if __name__ == "__main__":
    main()
