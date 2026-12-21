# Trends Page — Design Doc

## Intent and why

dirtiestships.com currently shows emissions data one year at a time (rankings, by-type, by-country, by-company — all single-year views). There's no page that tells the multi-year story: is shipping's reported CO2 going up or down, and why. We're adding one dedicated page for that story, aimed specifically at new visitors arriving from search — not at the site's existing dashboard-style users. The goal is genuine editorial content (narrative + data), not another data table, because that's what actually ranks and brings in new traffic.

## Goals

- A standalone, long-form page telling the "shipping emissions over time" story using the 6 years of EU MRV data the site already has (2020–2025).
- Strong enough as original written content to be worth indexing — not just charts with no prose.
- Internally linked both ways: from the existing nav, and out to the per-year pages (`index.html`, `countries.html`, `companies.html`, `cii.html`) so a visitor who wants to explore further has somewhere to go.
- SEO-correct: own canonical URL, Open Graph/Twitter meta tags, matching the pattern every other page on the site already uses.

## Non-goals

- Not a dashboard. No year selector, no live filtering — the data is baked into static charts at build/generation time, same as every other page's approach.
- Not a replacement for the existing per-year pages or the `index.html` trend-popup modal — this is a new, separate page.
- Not a blog post. The blog (`blog.html` + `blog/posts/*.md`) is a curated feed of dated third-party news excerpts; this is evergreen, hand-authored, chart-heavy content that the blog's markdown-render pipeline isn't built for.

## Anti-goals

- Don't fabricate a trend from two data points. Company-level data only exists for 2024 and 2025; CII ratings have no historical snapshots at all (current fleet snapshot only). Neither gets a section on this page — doing so would misrepresent what the data actually supports.
- Don't silently paper over the 2020–2023 CO2 vs. 2024–2025 CO2-equivalent methodology break (EU MRV started including methane/N2O in the reported figure from 2024). The headline number has to acknowledge this honestly in the copy, not bury it in a footnote.
- Don't claim a clean multi-year trend for every flag state. Top-20 country-list membership shifts year to year; forcing all 6 years for every country would mean inventing data for years a country wasn't in the top 20.

## Constraints

- Static site, no build process, no shared header/nav include — every page repeats its own nav markup. Adding this page to the nav means editing all 8 existing page headers (`index.html`, `chart.html`, `charts.html`, `companies.html`, `countries.html`, `compare.html`, `cii.html`, `FAQ.html`, `disclaimer.html`, `blog.html`, `news.html`, `rules.html`, `privacy.html` — whichever subset currently share the nav block) plus the new page itself.
- Must use the design-token system from the just-finished visual redesign (`css/styles.css`'s `--bg`, `--panel`, `--text`, `--accent`, `--sev-a`..`--sev-e`, etc.) — no new hardcoded color literals, consistent with that plan's `CLAUDE.md` guidance.
- Chart.js is the established charting library site-wide; this page uses it too, following the same `getComputedStyle(...).getPropertyValue('--token')` pattern for reading tokens into canvas-rendered colors.
- Data sources are the existing per-year JSON files already in `/json/`: `{year}_ships_data.json` (`total_ships`, `total_co2`/`total_co2eq`), `{year}_ships_by_type.json`, `{year}_countries_top20.json`, for `year` in 2020–2025. No new data pipeline — this page only reads what already exists.

## Approach (decided)

Long-form narrative scroll with named, individually-linkable section anchors (approach "A+C" from the brainstorming discussion) — chosen over a short stat-grid/dashboard layout specifically because the goal is search traffic and new-visitor engagement, which rewards real written depth over a glanceable summary.

## Page structure (decided)

New file: `trends.html`, own `<style>` block (matching the convention every other standalone content page on this site already follows — `cii.html`, `news.html`, `blog.html`, etc. — rather than adding page-specific CSS to the shared `css/styles.css`).

```
[Hero] Headline stat + lead paragraph
  States the overall CO2(-eq) change from 2020 to 2025 in plain language,
  explicitly naming the 2024 CO2 → CO2-equivalent reporting change as part
  of the story (e.g., "even on a like-for-like CO2 basis through 2023,
  reported emissions were already climbing before the 2024 methane/N2O
  reporting change pushed the headline figure up further") — not a
  footnote caveat, a sentence that's part of the narrative.

#emissions-growth
  Total fleet CO2(-eq), 2020–2025. Line chart with a visual break/
  annotation marking the 2024 methodology change, plus a short paragraph
  on what moved and when.

#fleet-growth
  Total reporting ship count, 2020–2025. Line chart + paragraph framing
  whether the emissions rise tracks a larger reporting fleet or reflects
  per-ship increases — context for the headline number, not a separate
  story.

#fleet-composition
  Emissions share by ship type, 2020 vs. 2025 (derived from
  `{year}_ships_by_type.json`'s `co2`/`co2eq` and `count` fields).
  Chart + paragraph on which categories are driving the total (container
  ships are the likely lead, but the data decides what the copy says).

  **Data-handling decision (builder check caught this, settled here):**
  EU MRV's own type taxonomy isn't stable across the window — 2023 splits
  `"Passenger ship (Cruise Passenger ship)"` out of `"Passenger ship"`,
  and 2024+ splits `"Other ship types (Offshore)"` out of
  `"Other ship types"`. Merge each sub-category back into its parent
  before computing the 2020-vs-2025 comparison, for every year, so the
  comparison reflects real emissions movement and not EU MRV's reporting
  taxonomy getting more granular partway through. Don't show the
  sub-split as if it were a real new category appearing from nothing.

#flag-state-shifts
  Whichever flag states are in 2025's top 5 (from `2025_countries_top20.json`),
  each shown as its own line back through however many of the prior 5
  years that state appears in that year's top-20 list — no invented
  values for years a state drops out of the top 20, a shorter line
  for that state instead. Chart + paragraph on notable share shifts.

  **Data-handling decision (builder check caught this, settled here):**
  "Share shifts" means share of that year's total fleet emissions (%),
  not absolute CO2(-eq) value — compute it by joining each country's
  `co2`/`co2eq` against that same year's `total_co2`/`total_co2eq` from
  `{year}_ships_data.json` (already loaded for the `#emissions-growth`
  section). The CO2→CO2-eq methodology break applies here too, the same
  as the headline number: for any top-5 state whose share or rank moves
  across the 2023→2024 boundary, the paragraph needs a one-line pointer
  back to the methodology note, not a bare "country X's share jumped"
  claim that's actually partly a reporting-definition change.

[Closing] Methodology note (the CO2/CO2-eq break, data source, EU MRV
  scope) + links out to index.html, countries.html, companies.html,
  cii.html for visitors who want to explore further.
```

Nav: add a new entry labeled "Trends" across the shared nav markup on every existing page, plus the new page itself, following the already-established quiet-text nav link style from the visual redesign (no pill/CTA treatment — that was removed sitewide).

SEO: own canonical URL (`https://dirtiestships.com/trends.html`), Open Graph/Twitter Card meta tags, `<title>`/meta description written for the specific headline claim, matching every other page's existing meta-tag pattern.

## What's left to the builder

- The exact headline percentage and all specific numeric claims in the copy — these depend on running the actual numbers from the 6 years of JSON once implementation starts, not guessed now.
- Exact prose wording throughout (the structure and what each section must claim is fixed above; the sentences themselves are the builder's to write, within that structure).
- Exact chart types per section (line vs. area vs. stacked bar) — Chart.js config details, left to whoever implements, as long as each section's chart supports the claim its paragraph makes.
- Precise nav-link placement/ordering among the existing nav items, and which exact set of pages currently share identical nav markup (needs a quick audit at implementation time — the page list above is a reasonable guess, not a verified inventory).
- Meta description and OG copy wording (structure — matching every existing page's tag set — is fixed; wording isn't).
