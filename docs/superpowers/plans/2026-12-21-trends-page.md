# Trends Page Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship a new standalone `trends.html` page — a long-form editorial scroll telling the 2020–2025 shipping-emissions story from data the site already has — linked from the main nav and from the per-year pages.

**Architecture:** Pure static HTML/CSS/JS, no build step, matching every other page on this site. Chart.js renders four charts from data fetched client-side at page load from the existing `/json/{year}_*.json` files (no new data pipeline, no precomputed derived JSON). The narrative prose is hand-written and hardcoded with real numbers computed once during implementation (not live-computed in the browser), same as `cii.html`'s and `rules.html`'s hand-authored stats.

**Tech Stack:** Static HTML/CSS/JS, Chart.js, the site's existing `css/styles.css` design tokens.

**Spec:** `docs/superpowers/specs/2026-12-21-trends-page-design.md`

## Global Constraints

- No hardcoded hex/rgba color literals anywhere in new code. Use `var(--token)` in CSS and `getComputedStyle(document.documentElement).getPropertyValue('--token').trim()` in JS, exactly as `index.html`'s `showTrendPopup()` already does. Tokens available: `--bg`, `--panel`, `--border`, `--text`, `--text-muted`, `--accent`, `--sev-a`..`--sev-e`, `--fuel`.
- `trends.html` gets its own `<style>` block in the page, not additions to the shared `css/styles.css` — this matches every other standalone content page (`cii.html`, `rules.html`, `news.html`, `blog.html`).
- Head block on every page on this site follows one fixed pattern — copy it verbatim from `cii.html`, substituting only the page-specific values: GA tag `G-VWX5EMQSLM`, AdSense client `ca-pub-9641573711172527`, `<meta name="description">`, `<meta name="robots" content="index, follow">`, `<link rel="canonical" href="https://dirtiestships.com/trends.html">`, `og:*` and `twitter:*` tags (site_name "Dirtiest Ships", image `https://dirtiestships.com/images/og-image.png` at 1200x630), and `<title>` in the form `<Headline> | DirtiestShips` (the newer of the site's two title conventions — this plan's call).
- Body shell follows `rules.html`'s structure: `<div class="container"><header>` with the two `header-img` ship-smoke photos, `<h1>`, `<p class="subtitle">`, `<nav>...</nav>`, `</header>`, page content, then the standard `<footer>` with `footer-links` (FAQ / Regulations / Disclaimer / Privacy Policy / mailto) and the EU MRV data-source line, matching `cii.html`/`rules.html`/`FAQ.html` exactly.
- **Nav rollout scope (decided):** add a `<a href="trends.html">Trends</a>` link to the `<nav>` block in exactly these 13 existing files, plus `trends.html` itself. Do **not** touch `ship.html`/`company.html` or regenerate `ships/*.html`/`companies/*.html` — confirmed out of scope.
  - 7-item nav variant (`Rankings, Charts, Compare, CII Ratings, News, Blog, Why?`): `index.html`, `charts.html`, `compare.html`, `cii.html`, `FAQ.html`, `disclaimer.html`, `blog.html`, `news.html`, `rules.html`, `privacy.html` (10 files — insert after `CII Ratings` / before `News`, so `Trends` reads as part of the data-presentation cluster, not next to the static content links).
  - 10-item legacy nav variant (`Ship Rankings, By Ship Type, By Company, By Country, Peer Compare, CII Ratings, Regulations, News, Blog, Why?`): `chart.html`, `companies.html`, `countries.html` (3 files — insert in the same relative spot, after `CII Ratings` / before `Regulations`).
  - Every nav already ends with the two `nav-sister` links (`↗ CleanestShips`, `↗ VoyageDistance`) — `Trends` goes before those, not after.
- No new data pipeline. Data sources are only the existing `json/{year}_ships_data.json`, `json/{year}_ships_by_type.json`, `json/{year}_countries_top20.json` for `year` 2020–2025, fetched client-side with `fetch('json/${year}_..._data.json?v=2')` exactly as `index.html` already does (cache-busting query param included).
- 2024 and 2025 ship records carry `co2eq`/`total_co2eq` only, no `co2`/`total_co2`; 2020–2023 carry `co2`/`total_co2` only. Any aggregate spanning the boundary must read the field that exists for that year and the copy must say so explicitly — never silently sum mismatched fields.
- `{year}_ships_by_type.json`'s categories are not stable across years: 2023+ splits `"Passenger ship (Cruise Passenger ship)"` out of `"Passenger ship"`; 2024+ splits `"Other ship types (Offshore)"` out of `"Other ship types"`. Any year-to-year category comparison must merge each sub-category's `co2`/`co2eq` and `count` back into its parent category first.
- `{year}_countries_top20.json` lists only the top 20 flag states for that year. A state absent from a given year's list contributes no data point for that year — never substitute zero or interpolate.
- `trends.html` is new, high-value editorial content: add it to `sitemap-pages.xml`'s "High-value pages" block (`priority 0.7`, `changefreq monthly` — matching `FAQ.html`'s cadence, since this is evergreen prose, not a frequently-changing listing).

## Review Focus

- A flag state that drops out of the top 20 for some year in 2020–2025 (e.g. Singapore, absent from 2023's top 5 per the brainstorming recon) must render as a shorter line ending at its last top-20 year, never a zero or an interpolated value. Task 6 owns this.
- The 2023→2024 boundary in `#emissions-growth` and `#flag-state-shifts` must be visually marked and the copy must name the CO2→CO2-eq reporting change explicitly — a reader must not be able to read the headline number or the flag-state shifts as a clean apples-to-apples trend across that boundary. Tasks 2, 3, and 6 own this.
- The `#fleet-composition` 2020-vs-2025 comparison must merge 2023's cruise-ship split and 2024's offshore split back into their parents before computing shares — an unmerged comparison would show a category "appearing from nowhere" in a later year. Task 5 owns this.
- New code in `trends.html` must contain zero hardcoded hex or rgba color literals — this was the exact defect class the just-finished visual redesign spent its final review fixing sitewide, and it's easy for new code to reintroduce. Task 1 and every later task touching `trends.html`'s `<style>`/`<script>` own this.
- The closing section's outbound links (`index.html`, `countries.html`, `companies.html`, `cii.html`) and every edited nav's new `trends.html` link must resolve to real files at the exact relative paths used — a typo'd filename or wrong relative path would 404 silently on a static site with no link checker. Tasks 1 and 7 own this.

---

### Task 1: `trends.html` page skeleton

**Files:**
- Create: `trends.html`

**Interfaces:**
- Produces: the five section anchors later tasks attach content to — `#emissions-growth`, `#fleet-growth`, `#fleet-composition`, `#flag-state-shifts`, and a closing section (no anchor needed, it's not individually linked). Each is a `<section>` with that `id`, an `<h2>`, an empty `<div class="chart-wrapper"><canvas id="...-chart"></canvas></div>`, and an empty `<p>` for the paragraph Task 2 fills in.
- Produces: the page's own `<style>` block, started with layout/typography rules only (long-form scroll, max line length under 80ch for body text per the frontend-design skill's guidance, headings, section spacing, anchor-link offset for the fixed header if one exists) — chart-specific CSS (legend colors, etc.) is added by whichever task first needs it.

- [ ] **Step 1: Write `trends.html`'s `<head>`** per the Global Constraints' head-block pattern, copied from `cii.html` and substituted for this page. Canonical URL: `https://dirtiestships.com/trends.html`.
- [ ] **Step 2: Write the body shell** per the Global Constraints' body-shell pattern (header with ship-smoke images, `<h1>`, subtitle, nav, footer). For `<h1>`/subtitle text, use a placeholder (`<h1>Shipping Emissions: The 2020–2025 Trend</h1>`) — Task 2 may adjust wording once the real headline number is known, but the structure is fixed here.
- [ ] **Step 3: Add the nav**, using the 7-item variant text from the Global Constraints, with `<a href="trends.html" class="active">Trends</a>` inserted after `CII Ratings` and before `News`.
- [ ] **Step 4: Add the hero block** (headline `<h1>` already in Step 2, plus a `<p class="lead">` for the lead paragraph — empty for now) and the five placeholder sections described in this task's Interfaces block, in the order: `#emissions-growth`, `#fleet-growth`, `#fleet-composition`, `#flag-state-shifts`, closing.
- [ ] **Step 5: Add the closing section's methodology note and the four outbound links** (`index.html`, `countries.html`, `companies.html`, `cii.html`) as real `<a href="...">` tags — text content can be a placeholder, but the `href`s must be correct now.
- [ ] **Step 6: Verify**: `python3 -c "import pathlib; assert pathlib.Path('trends.html').exists()"` and open the file in a browser (or `python3 -m http.server` + curl) — confirm the nav renders with a `Trends` link, all five section anchors exist (`grep -c 'id="' trends.html` should show the 5 anchors plus any head-block ids), and none of `#`, `grep -iE '#[0-9a-f]{3,6}|rgba\(' trends.html` matches (zero hardcoded colors). Expected: file exists, anchors present, zero color-literal matches.
- [ ] **Step 7: Commit.**

```bash
git add trends.html
git commit -m "Add trends.html page skeleton: head, nav, body shell, section anchors"
```

---

### Task 2: Compute the real numbers and write the page's prose

**Files:**
- Modify: `trends.html` (hero headline/lead, each section's `<p>`, closing methodology note)
- Create (throwaway, not committed): a scratch Python script under the session scratchpad that reads `json/{year}_ships_data.json`, `json/{year}_ships_by_type.json`, `json/{year}_countries_top20.json` for 2020–2025 and prints: total CO2/CO2-eq and ship count per year; the 2020-vs-2025 % change (computed two ways — 2020→2023 CO2-only, and 2020→2025 including the methodology break, both stated); each ship-type's 2020 and 2025 share of total emissions after merging 2023's/2024's sub-category splits into their parents; each flag state's presence/absence and % share of that year's total in every year of 2020–2025, for whichever states are in 2025's top 5.

**Interfaces:**
- Consumes: none (first task to read real data; later chart tasks (3–6) will re-derive the same aggregates in JS and must match this script's numbers).
- Produces: the exact numeric values Tasks 3–6 must reproduce in their charts — this script's printed output is the oracle those tasks verify their JS against.

- [ ] **Step 1: Write and run the scratch analysis script**, printing the five figures above to stdout.
- [ ] **Step 2: Verify the output makes sense**: total ship counts should rise monotonically or near-monotonically year over year (reporting fleet grows), Liberia should be #1 by emissions in every year (confirmed during brainstorming recon), and the 2025 top-5 states should include Singapore even though it wasn't in 2023's top 5 (confirmed during brainstorming recon). Expected: all three sanity checks hold; if not, debug the script before trusting its numbers.
- [ ] **Step 3: Write the hero headline and lead paragraph** in `trends.html`, stating the real 2020-to-2025 change and explicitly naming the methodology break as part of the sentence (per the design doc's example phrasing), using Step 1's numbers.
- [ ] **Step 4: Write the `#emissions-growth` paragraph** — what moved and when, using Step 1's per-year totals.
- [ ] **Step 5: Write the `#fleet-growth` paragraph** — whether the rise tracks fleet growth or per-ship increases, using Step 1's per-year ship counts.
- [ ] **Step 6: Write the `#fleet-composition` paragraph** — which ship type(s) drive the total, using Step 1's merged 2020-vs-2025 shares. Do not claim a category "appeared" if its apparent 2023/2024 growth is actually the sub-category split being un-merged incorrectly — reread Step 1's merge logic before writing this paragraph.
- [ ] **Step 7: Write the `#flag-state-shifts` paragraph** — notable share shifts among 2025's top 5, using Step 1's per-country per-year shares, with a one-line pointer to the methodology note for any state whose share/rank move crosses the 2023→2024 boundary.
- [ ] **Step 8: Write the closing methodology note** — the CO2/CO2-eq break, data source (EU MRV), scope (EU/EEA ports) — and finalize the four outbound links' anchor text.
- [ ] **Step 9: Verify**: read back all five numeric claims in `trends.html` against the scratch script's printed output — every number in the prose must trace to a number the script printed. Expected: exact match (rounding to the precision stated in the copy is fine; a different magnitude or direction is not).
- [ ] **Step 10: Commit.**

```bash
git add trends.html
git commit -m "Write trends.html's headline, section prose, and methodology note"
```

---

### Task 3: Shared year-data loader + `#emissions-growth` chart

**Files:**
- Modify: `trends.html` (`<script>` block)

**Interfaces:**
- Produces: `loadYearlyTotals(): Promise<Record<string, {ships: number, emissions: number, co2Field: 'co2'|'co2eq'}>>` — fetches all six `json/{year}_ships_data.json?v=2` files (years `['2020','2021','2022','2023','2024','2025']`), resolving once all six have loaded (use `Promise.all`, not the fire-and-forget `.then()` chain `index.html` uses, since later tasks need a single awaited result rather than a live-updating global). Tasks 4 and 6 consume this function rather than fetching `ships_data.json` again.
- Consumes: nothing from earlier tasks.

- [ ] **Step 1: Implement `loadYearlyTotals()`** as specified above, reading `data.total_co2eq` for years `>= '2024'` and `data.total_co2` otherwise (same year-field rule as `index.html`'s `showTrendPopup()`).
- [ ] **Step 2: Implement the `#emissions-growth` chart**: a Chart.js line chart over the six years' emissions (in million tonnes), reading `--accent` for the line color via `getComputedStyle` (same pattern as `index.html`'s `tokenStyle`/`accentColor` lines) and `--sev-e` to color or annotate the 2024 data point distinctly from the rest, marking the methodology break. Call `loadYearlyTotals()` and render once it resolves.
- [ ] **Step 3: Verify**: open `trends.html` in a browser (or headless curl of the rendered page's console output if no browser is available — add a temporary `console.log(JSON.stringify(totals))` before removing it), and compare the six years' emissions values against Task 2's scratch script output. Expected: exact match for every year. Also run `grep -iE '#[0-9a-f]{3,6}|rgba\(' trends.html` — expect zero matches still.
- [ ] **Step 4: Commit.**

```bash
git add trends.html
git commit -m "Add shared year-data loader and emissions-growth chart to trends.html"
```

---

### Task 4: `#fleet-growth` chart

**Files:**
- Modify: `trends.html` (`<script>` block)

**Interfaces:**
- Consumes: `loadYearlyTotals()` from Task 3 — do not add a second fetch of `ships_data.json`.

- [ ] **Step 1: Implement the `#fleet-growth` chart**: a Chart.js line chart over the same six years' `ships` counts from the already-loaded `loadYearlyTotals()` result, using `--accent` via `getComputedStyle`.
- [ ] **Step 2: Verify**: compare the six years' ship counts rendered against Task 2's scratch script output. Expected: exact match. Re-run the zero-hardcoded-color grep. Expected: still zero matches.
- [ ] **Step 3: Commit.**

```bash
git add trends.html
git commit -m "Add fleet-growth chart to trends.html"
```

---

### Task 5: `#fleet-composition` chart (ship-type 2020 vs. 2025)

**Files:**
- Modify: `trends.html` (`<script>` block)

**Interfaces:**
- Consumes: nothing from earlier tasks (fetches `ships_by_type.json` independently, since Tasks 3/4's loader only covers `ships_data.json`).
- Produces: `mergeTypeSubcategories(rows: {type: string, co2?: number, co2eq?: number, count: number}[]): Map<string, {value: number, count: number}>` — folds `"Passenger ship (Cruise Passenger ship)"` into `"Passenger ship"` and `"Other ship types (Offshore)"` into `"Other ship types"`, summing `co2`/`co2eq` (whichever field is present) and `count`. No other task consumes this function, but name it exactly this way in case a future page needs the same merge.

- [ ] **Step 1: Fetch `json/2020_ships_by_type.json?v=2` and `json/2025_ships_by_type.json?v=2`.**
- [ ] **Step 2: Implement `mergeTypeSubcategories()`** as specified, applied to both years' rows.
- [ ] **Step 3: Implement the `#fleet-composition` chart**: a Chart.js chart comparing each merged category's share of that year's total between 2020 and 2025 (grouped bar, or two stacked bars — builder's choice of chart type, as long as it supports a "which categories grew/shrank" reading), using `--accent` and `--sev-a`..`--sev-e` or similar tokens for category colors via `getComputedStyle`.
- [ ] **Step 4: Verify**: compare the rendered 2020 and 2025 per-category shares against Task 2's scratch script output (which already performed the same merge). Expected: exact match for every merged category, and the merged `"Passenger ship"`/`"Other ship types"` totals must equal their un-merged 2020 values plus their 2023/2024-onward sub-category's value where applicable — spot-check this arithmetically for at least one category. Re-run the zero-hardcoded-color grep.
- [ ] **Step 5: Commit.**

```bash
git add trends.html
git commit -m "Add fleet-composition chart (2020 vs 2025, merged ship-type categories) to trends.html"
```

---

### Task 6: `#flag-state-shifts` chart

**Files:**
- Modify: `trends.html` (`<script>` block)

**Interfaces:**
- Consumes: `loadYearlyTotals()` from Task 3, for each year's `total_co2`/`total_co2eq` denominator.
- Consumes: nothing else from earlier tasks (fetches `countries_top20.json` independently for all six years).

- [ ] **Step 1: Fetch `json/{year}_countries_top20.json?v=2` for all six years.**
- [ ] **Step 2: Determine 2025's top 5 states** from `json/2025_countries_top20.json`'s first 5 entries.
- [ ] **Step 3: For each of those 5 states, build a per-year % share series** across 2020–2025: for a year where the state appears in that year's top-20 list, its share is `(state's co2/co2eq that year) / (that year's total_co2/total_co2eq from loadYearlyTotals())`; for a year where it's absent from the top-20 list, the series has **no data point** for that year (use `null` in the Chart.js dataset, which Chart.js renders as a gap, not a zero — do not substitute `0`).
- [ ] **Step 4: Implement the `#flag-state-shifts` chart**: a Chart.js multi-line chart, one line per state, each line's color read via `getComputedStyle` from a distinct token (e.g. cycle through `--accent`, `--sev-a` through `--sev-e` as needed for 5 lines), with the 2023→2024 boundary visually marked the same way Task 3 marked it.
- [ ] **Step 5: Verify**: confirm Singapore's line has no 2023 data point (absent from 2023's top 5 — and check whether it's absent from 2023's full top 20 using the fetched data; if present in the top 20 but outside the top 5, it still gets a data point, since the series covers "top-20 presence," not "top-5 presence," per the design doc) and that every other state's rendered shares match Task 2's scratch script output. Expected: exact numeric match where a state has data, and a genuine gap (not a zero) for a year it's missing from the top 20. Re-run the zero-hardcoded-color grep.
- [ ] **Step 6: Commit.**

```bash
git add trends.html
git commit -m "Add flag-state-shifts chart to trends.html"
```

---

### Task 7: Nav rollout + sitemap entry

**Files:**
- Modify: `index.html`, `charts.html`, `compare.html`, `cii.html`, `FAQ.html`, `disclaimer.html`, `blog.html`, `news.html`, `rules.html`, `privacy.html` (7-item nav variant, insert after `CII Ratings`)
- Modify: `chart.html`, `companies.html`, `countries.html` (10-item legacy nav variant, insert after `CII Ratings`)
- Modify: `sitemap-pages.xml`

**Interfaces:** none (this task touches no code Tasks 1–6 wrote).

- [ ] **Step 1: In each of the 10 files using the 7-item nav variant**, insert `<a href="trends.html">Trends</a>` immediately after the `<a href="cii.html">CII Ratings</a>` line and before the `News` link.
- [ ] **Step 2: In each of the 3 files using the 10-item legacy nav variant**, insert the same link in the same relative position (after `CII Ratings`, before `Regulations`).
- [ ] **Step 3: Add `trends.html` to `sitemap-pages.xml`**, in the "High-value pages" block, `priority 0.7`, `changefreq monthly`.
- [ ] **Step 4: Verify**: `grep -L 'href="trends.html"' index.html charts.html compare.html cii.html FAQ.html disclaimer.html blog.html news.html rules.html privacy.html chart.html companies.html countries.html` should print nothing (every file now contains the link); `grep -c 'href="trends.html"' <each file>` should print exactly `1` for each (not duplicated); `grep trends.html sitemap-pages.xml` should match. Also confirm none of the 13 files' *other* nav links were altered: `git diff --stat` should show exactly one inserted line per file (plus the `<li>`-equivalent single `<a>` line), nothing else.
- [ ] **Step 5: Commit.**

```bash
git add index.html charts.html compare.html cii.html FAQ.html disclaimer.html blog.html news.html rules.html privacy.html chart.html companies.html countries.html sitemap-pages.xml
git commit -m "Add Trends nav link across the site and list trends.html in sitemap-pages.xml"
```
