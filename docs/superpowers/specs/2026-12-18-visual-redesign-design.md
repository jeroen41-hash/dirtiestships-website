# DirtiestShips.com Visual Redesign — Design Doc

## Intent and why

The site's current visual design was flagged as dated and cluttered: a generic
tiled stock-photo background competing with the data, six-plus unrelated
accent colors with no shared logic despite CII/fuel having a real severity
order, a flat nav where every link (including the year selector) gets the
same teal-pill treatment, and headline stats (ships tracked, total CO2,
2020-2025 trend) hidden behind click-to-open modals instead of shown as a
visible hero. A Claude Artifacts design canvas mockup
(https://claude.ai/artifact/WYVsX3gjRwV7dHBWpQB5aU) was built to explore a
fix and iterated through two review passes. This doc scopes turning that
mockup into real changes on the live site.

Key finding from scoping: most of what the mockup seemed to "add" (search,
autocomplete, sort, filters, year switching, live EUA price, ETS cost calc)
already works on the live site today. This is a **visual restyle of working
pages**, not a functionality rebuild. Two mockup ideas are already shipped
from earlier work this session (ship→company cross-links, unified LNG
fuel-band thresholds).

## Goals

- Replace the stock-photo background with the navy palette from the mockup.
- Collapse the ad-hoc accent-color sprawl into one brand accent (teal) plus
  one coherent severity ramp (green→red) reused for every CII/fuel signal.
- Fix a real, pre-existing bug found during scoping: `css/styles.css` defines
  `.cii-rating-a` through `.cii-rating-e` **twice**, with two different color
  sets (lines 1398-1402 and 2083-2087) — whichever wins the cascade is
  accidental, not designed.
- Make the hero stats (ships tracked, total CO2, 2020-2025 trend) visible
  inline instead of hidden behind the `trend-overlay` click-to-open modal.
- Give the nav real hierarchy: quiet text links, one visually distinct
  primary action, instead of uniform teal pills on every clickable element.
- Add a small sort-cue (↕) to sortable table headers across the hand-maintained
  table pages (`index.html`, `charts.html`, `compare.html`, `companies.html`,
  `countries.html`).

## Non-goals

- cleanestships.com. Confirmed out of scope — dirtiestships.com only, for now.
- Breadcrumbs on ship/company pages. This is a genuinely new feature (not a
  restyle) that requires editing `generate_ship_pages.py` /
  `generate_company_pages.py` and regenerating ~23,863 + hundreds of static
  pages in one shot — a large, all-or-nothing mechanical step that doesn't
  fit "incremental commits per page." Deferred to a separate follow-up if
  wanted later.
- Rebuilding search, filtering, sorting, year-switching, or the EUA
  price/ETS cost pipeline. All already work; only their visual skin changes.
- Changing page content/copy, data, or URLs. SEO-relevant markup
  (`<h1>`/`<h2>`/`<h3>`, FAQPage JSON-LD) added earlier this session on
  `cii.html`/`chart.html`/`countries.html` stays as-is.

## Anti-goals

- No single big-bang commit touching all ~10 templates at once. Explicit
  user preference: incremental commits per page, each independently
  deployable and verifiable against the live site, matching the pattern
  used for every other fix this session.
- No regression to the table's semantic HTML or sortability — real
  `<table>`/`<th data-sort>` behavior must survive restyling untouched.

## Constraints

- Color/typography tokens come from the approved mockup: background
  `#0B111A`, panel `#121B27`, hairline border `rgba(255,255,255,0.07)`,
  primary text `#E8EDF2`, muted text `#8695A7`, brand accent `#35D6C6`,
  severity ramp `#4ADE80 → #A8E05F → #F5C84C → #F2924B → #F2685C`
  (A→E; the mockup's first review pass moved CII-A off `#34D399` specifically
  because it sat too close to the brand teal in hue).
- Fuel-type badges (LNG/Methanol/etc.) must NOT reuse the brand teal —
  use a distinct indigo (`#7B93D1` in the mockup) so they don't read as
  interactive brand elements. This was a real self-inflicted bug caught in
  the mockup's own review; the live site's fuel coloring (in `js/fuel-bands.js`
  and `getCFactorFuel`) needs the same separation applied.
- Typography is unchanged — the live site already uses Space Grotesk +
  JetBrains Mono, matching the mockup; no font work needed.
- Existing `@media` breakpoints (900px/768px/600px in `css/styles.css`)
  must keep working after the restyle — this is a value-level color/spacing
  change layered onto working responsive CSS, not a rebuild of it.

## Approaches considered

1. **Full rebuild**: throw out `index.html`/`ship.html`/`company.html` and
   rebuild from the mockup's markup, reimplementing search/sort/filter/fetch
   logic fresh. Rejected — throws away working, tested JS for no reason and
   is the highest-risk, highest-effort path.
2. **Restyle in place** (chosen): keep all existing markup IDs/classes/JS
   untouched wherever they drive real behavior (search, sort, filters, year
   switching, EUA fetch, ETS calc), and change only CSS values, add the small
   set of genuinely new elements (sort-cue glyphs, inline trend sparkline
   markup replacing the modal-only trend), and consolidate color constants.
   Lowest risk, matches "incremental commits per page."
3. **CSS-only, no behavior changes at all** (making the trend stats stay
   hidden behind the modal). Rejected — the buried-stats critique was one of
   the three original design complaints; leaving it untouched would ship a
   restyle that doesn't fix one of the three things it was for.

Going with #2.

## Decided scope (what gets built)

Ordered for incremental, independently-verifiable commits — each step ships
and gets verified live before the next starts, per the pattern used all
session (push → poll GitHub Actions → curl the live page to confirm).

1. **Design tokens**: add the new CSS custom properties (background, panel,
   border, text, brand accent, severity ramp, fuel-indigo) to
   `css/styles.css` without removing old values yet (additive, zero visual
   change on its own — a safe first commit).
2. **Fix the CII color duplicate bug** and repoint both rating-color
   definitions at the new severity-ramp tokens (one commit, affects every
   page showing a CII letter grade: `cii.html`, `ship.html`, `index.html`,
   `company.html`).
3. **Fuel-badge color separation**: repoint `js/fuel-bands.js` /
   `getCFactorFuel` color values off brand teal onto the new fuel-indigo
   token (one commit).
4. **Background swap**: replace the stock-photo body background with the
   navy token (one commit, global but low-risk — single CSS rule).
5. **Nav hierarchy restyle**: CSS-only change to `.nav-sister`/nav link
   styles — quiet text by default, one distinct primary-action treatment
   (one commit).
6. **Hero stat visibility**: smallest JS/markup change in scope — make the
   trend sparkline render inline next to the existing stat boxes rather
   than only inside the `trend-overlay` modal (keep the modal too, as a
   "more detail" expansion, so nothing is removed, just also surfaced).
   Touches `index.html` only (one commit).
7. **Table restyle + sort-cue glyphs**: CSS + a small markup addition (↕
   span) on the five hand-maintained table pages — likely one commit per
   page to stay incremental, or grouped if the diff is trivially identical
   across them (decide at plan time).
8. **Full-page visual sweep**: apply the consolidated tokens to the
   remaining page chrome (cards, borders, spacing) page by page —
   `ship.html`, `company.html`, `charts.html`, `compare.html`,
   `companies.html`, `countries.html`, `cii.html`, `FAQ.html`, `blog.html`,
   `news.html` — one commit per page, each verified live before the next.

## What's left to the builder

- Exact CSS selectors touched per step (the plan should name them precisely
  per the codebase at plan time, since `css/styles.css` may drift between
  now and implementation).
- Whether step 7's five pages become one commit or five, based on how
  similar their actual table markup turns out to be.
- Order of step 8's page-by-page sweep (no dependency between pages; any
  order is fine).
- Visual QA pass after each commit against the real `@media` breakpoints,
  using the same live-verification pattern (curl + Actions polling) used
  for every fix this session.
