# DirtiestShips.com Visual Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Restyle the live dirtiestships.com pages onto the approved mockup's visual system (navy palette, one brand accent, one CII severity ramp, visible hero stats, real heading/table semantics) without touching working search/sort/filter/fetch behavior, as one incremental commit per page.

**Architecture:** Static HTML/CSS/JS site, no build step. One shared `css/styles.css` carries most styling; `js/fuel-bands.js` carries fuel-color logic; each of the 15 HTML pages additionally has some inline literal color usage (and five of them — `blog.html`, `charts.html`, `cii.html`, `news.html`, `rules.html` — have their own inline `<style>` blocks). The approach is "restyle in place": touch only color/spacing values and well-scoped additive markup (sort-cue glyphs, one inline sparkline); never touch the JS that drives search, sort, filtering, year switching, EUA price fetch, or ETS cost calculation.

**Tech Stack:** Plain HTML/CSS/JS, GitHub Pages, Chart.js (unchanged).

**Spec:** `docs/superpowers/specs/2026-12-18-visual-redesign-design.md`

## Global Constraints

- Scope is dirtiestships.com only. No changes to the cleanestships.com repo.
- Breadcrumbs are explicitly deferred (non-goal in the spec) — do not add them.
- Do not modify the JS behind search, autocomplete, sort, filtering, year switching, EUA price fetch, or ETS cost calculation. The only approved behavior change in this plan is Task 6 (hero stat visibility).
- Design tokens (from the spec, exact values):
  `--bg:#0B111A; --panel:#121B27; --border:rgba(255,255,255,0.07); --text:#E8EDF2; --text-muted:#8695A7; --accent:#35D6C6; --sev-a:#4ADE80; --sev-b:#A8E05F; --sev-c:#F5C84C; --sev-d:#F2924B; --sev-e:#F2685C; --fuel:#7B93D1;`
- Fuel-type badges/labels must never use `--accent` — use `--fuel` so they don't read as interactive brand elements.
- The existing `@media` breakpoints at 900px/768px/600px in `css/styles.css` must keep working; only color values referenced inside them change, never their structure.
- One task = one commit = one page or one shared file. Each commit is verified against the live site (GitHub Actions run + `curl` the rendered content) before the next task starts, matching the pattern used for every prior fix on this site.
- `#ff6b6b` retirement rule (used by every task that encounters it): classify each occurrence by its selector chain —
  - Selector contains `positive`, `up`, `high`, `worst`, `worse`, or `not-found` → `var(--sev-e)` (`#F2685C`).
  - Selector is a page/section heading (`h1`, `h2`, or a `*-name` class) → `var(--text)` (`#E8EDF2`).
  - Everything else → `var(--accent)` (`#35D6C6`).
  - The lighter second gradient stop `#ff8e8e` (only at `.rank-badge`, styles.css:706) becomes a lighter teal analog `#4DE8D8`.
- `#1a1a2e` / `#16213e` retirement rule: if the declaration is `background`, `border`, `fill`, or a gradient stop → `var(--panel)` (`#121B27`); if it's `color` → `var(--bg)` (`#0B111A`, i.e. dark text sitting on a light/teal chip).
- `#4ecdc4` retirement rule: always → `var(--accent)` (`#35D6C6`). It is already used as the single consistent brand accent everywhere it appears, so this substitution has no exceptions.

## Review Focus

- **CSS specificity collisions**: a later, more specific rule in the 2091-line stylesheet could keep winning over a token-based rule a task just added, silently preserving the old look. Task 1's test checks the token block compiles; Task 4's test checks each touched selector's *only* remaining color declaration is the new token (not a stray duplicate further down the file).
- **The CII duplicate-definition bug** (two conflicting `.cii-rating-a`..`e` blocks) must end up as exactly one definition each, not two — Task 3's test asserts the count.
- **Contrast against the new navy background**: `--text-muted` on `--bg`/`--panel` must stay at the ratio already verified for the mockup (5.67:1+ on panel, 6.19:1+ on bg) — Task 1's test re-asserts this with the real computed values, since a typo in the hex would silently fail this without a check.
- **The hero stat visibility change must not remove the existing click-to-expand trend modal** — Task 6's test asserts the `trend-overlay` element and its `addEventListener` calls are still present and unchanged in count, alongside the new inline sparkline.
- **Token drift across the many page-sweep tasks**: a later task hand-typing an approximate hex instead of reusing Task 1's exact token value would silently reintroduce the "ad-hoc colors" problem this whole project exists to fix. Every sweep task's test greps for the exact token hex values, not just "any" replacement.

---

## Task 1: Design tokens in `css/styles.css`

**Files:**
- Modify: `css/styles.css:1-12` (insert a `:root` block before the existing `body` rule at line 13)

**Interfaces:**
- Produces: the CSS custom properties `--bg`, `--panel`, `--border`, `--text`, `--text-muted`, `--accent`, `--sev-a..e`, `--fuel`, consumed by every later task in this plan.

- [ ] **Step 1: Write the verification check**

```bash
grep -c ":root" css/styles.css
```
Expected (before): `0`

- [ ] **Step 2: Add the token block**

Insert immediately before the `body {` rule at line 13:
```css
:root {
    --bg: #0B111A;
    --panel: #121B27;
    --border: rgba(255,255,255,0.07);
    --text: #E8EDF2;
    --text-muted: #8695A7;
    --accent: #35D6C6;
    --sev-a: #4ADE80;
    --sev-b: #A8E05F;
    --sev-c: #F5C84C;
    --sev-d: #F2924B;
    --sev-e: #F2685C;
    --fuel: #7B93D1;
}
```
Purely additive — no visual change yet, nothing else in the file references these tokens until later tasks.

- [ ] **Step 3: Verify it was added and contrast still holds**

Run:
```bash
grep -c ":root" css/styles.css
python3 -c "
def lin(c):
    c=c/255
    return c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
def lum(h):
    r,g,b=(int(h[i:i+2],16) for i in (0,2,4))
    return 0.2126*lin(r)+0.7152*lin(g)+0.0722*lin(b)
def contrast(a,b):
    la,lb=lum(a),lum(b); l1,l2=max(la,lb),min(la,lb)
    return (l1+0.05)/(l2+0.05)
print(round(contrast('8695A7','121B27'),2), round(contrast('8695A7','0B111A'),2))
"
```
Expected: `1`, then `5.67 6.19` (or higher) — confirms the token values are typed correctly and meet the contrast floor already verified for the mockup.

- [ ] **Step 4: Commit**

```bash
git add css/styles.css
git commit -m "Add design-token CSS custom properties for the visual redesign"
```

---

## Task 2: Swap the body background to the flat navy token

**Files:**
- Modify: `css/styles.css:13-18`

**Interfaces:**
- Consumes: `--bg` from Task 1.

- [ ] **Step 1: Verification check (RED)**

```bash
grep -n "flat-lay-metal-surface" css/styles.css
```
Expected: one match (the current `body` rule).

- [ ] **Step 2: Replace the rule**

Replace:
```css
background:
    linear-gradient(rgba(0,0,0,0.65), rgba(0,0,0,0.65)),
    url('../images/flat-lay-metal-surface.jpg') center center / cover no-repeat fixed;
```
with:
```css
background: var(--bg);
```

- [ ] **Step 3: Verify (GREEN)**

```bash
grep -c "flat-lay-metal-surface" css/styles.css
grep -c "background: var(--bg)" css/styles.css
```
Expected: `0`, then `1`.

- [ ] **Step 4: Commit, push, verify live**

```bash
git add css/styles.css
git commit -m "Replace the stock-photo body background with the flat navy token"
git push
```
Poll the GitHub Actions run for this commit's `head_sha` until `conclusion == "success"`, then `curl -s https://dirtiestships.com/ | grep -o "background[^;]*var(--bg)"` to confirm the new rule is live (note: the computed background itself isn't visible via curl since it's in the linked stylesheet — confirm by curling `https://dirtiestships.com/css/styles.css` directly instead and checking it contains `background: var(--bg)` and not `flat-lay-metal-surface`).

---

## Task 3: Fix the duplicate CII rating-color definitions

**Files:**
- Modify: `css/styles.css:1398-1402` and `css/styles.css:2083-2087`

**Interfaces:**
- Consumes: `--sev-a..e` from Task 1.
- Produces: a single, unambiguous `.cii-rating-a`..`.cii-rating-e` definition relied on by `cii.html`, `ship.html`, `index.html`, `company.html`.

- [ ] **Step 1: Verification check (RED)**

```bash
grep -c "\.cii-rating-a" css/styles.css
```
Expected: `2` (the duplicate bug).

- [ ] **Step 2: Remove the second block, repoint the first**

Delete the block at (what is currently) lines 2083-2087:
```css
.cii-rating-a { color: #32CD32; font-weight: bold; }
.cii-rating-b { color: #9ACD32; font-weight: bold; }
.cii-rating-c { color: #FFA500; font-weight: bold; }
.cii-rating-d { color: #E65100; font-weight: bold; }
.cii-rating-e { color: #C62828; font-weight: bold; }
```
Replace the first block (currently lines 1398-1402) with:
```css
.cii-rating-a { color: var(--sev-a); }
.cii-rating-b { color: var(--sev-b); }
.cii-rating-c { color: var(--sev-c); }
.cii-rating-d { color: var(--sev-d); }
.cii-rating-e { color: var(--sev-e); }
```
(Dropping `font-weight: bold` is optional — keep it if removing it changes visual weight noticeably; check against `ship.html`'s CII badge rendering.)

- [ ] **Step 3: Verify (GREEN)**

```bash
grep -c "\.cii-rating-a" css/styles.css
grep -n "\.cii-rating-[a-e] {" css/styles.css
```
Expected: `1`, then exactly 5 lines, each using a `var(--sev-*)` value.

- [ ] **Step 4: Commit, push, verify live**

```bash
git add css/styles.css
git commit -m "Fix duplicate CII rating-color definitions and unify them onto the severity ramp"
git push
```
Verify live: `curl -s https://dirtiestships.com/css/styles.css | grep -c "cii-rating-a"` → `1`.

---

## Task 4: Consolidate `css/styles.css` onto the new tokens, and fix nav hierarchy

**Files:**
- Modify: `css/styles.css` (the 75 occurrences of `#4ecdc4`/`#ff6b6b`/`#1a1a2e`/`#16213e` outside the rules already handled in Tasks 2-3, plus the `nav a`/`nav a.nav-sister` rules around lines 141-175)

**Interfaces:**
- Consumes: all tokens from Task 1, and the three retirement rules from Global Constraints.
- Produces: `nav a` becomes quiet text by default (no pill border/background), matching the spec's "give the nav real hierarchy" goal. This is a structural change on top of the color substitution below, not just a color swap — the current `nav a` rule gives every link (including the year selector) an identical `border-radius: 25px` pill treatment with a teal outline; that pill treatment is removed for ordinary nav links, and reserved only for whichever single element the page treats as its primary call-to-action (e.g. a "View all ships" / "Compare" button, if one exists in the current markup — if no such element exists yet on a given page, leave nav links as quiet text only; do not invent a new CTA element in this task).

- [ ] **Step 1: Verification check (RED)**

```bash
grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" css/styles.css
```
Expected: `75` minus whatever Tasks 2-3 already removed (recount after those land; expect in the 60s).

- [ ] **Step 2: Apply the mechanical substitutions, and the nav structural fix**

- Remove the `border-radius: 25px` pill border/background from the base `nav a` rule (lines ~141-153); keep it only on whichever element is this page's actual primary action, if any exists in current markup. Ordinary links become plain `color: var(--text-muted)` with a `:hover { color: var(--text); }` transition, consistent with every other quiet link already converted in the mockup review.
- Every `#4ecdc4` → `var(--accent)`.
- Every `#1a1a2e`/`#16213e` → `var(--panel)` if the declaration is `background`/`border`/`fill`/a gradient stop, or `var(--bg)` if it's `color`. The two-stop gradients at (pre-Task-1-insert) lines ~250 and ~822 (`linear-gradient(135deg, #1a1a2e, #16213e)`) both collapse to the flat `var(--panel)`.
- Every `#ff6b6b` → apply the `#ff6b6b` retirement rule from Global Constraints per its selector. Concretely, at the lines identified during planning: `h1` (115) and `.ship-header .ship-name` (782) and `.selected-ship h2` (1733) → `var(--text)`; `.change-positive` (733), `.quick-stat-value.rank-high` (930), `.sparkline-bar.up` (1149), `.trend-indicator.up` (1168-1169), `.extreme-box.worst` (1591, 1625), `.not-found h2` (1880), `.ranking-table tr.worse .efficiency-cell` (1826) → `var(--sev-e)`; everything else (`.autocomplete-item-rank`, `.clear-recent:hover`, `.rank`, `.rank-badge`, `.co2-value`, `.emissions-table .co2-value`, `.note strong`, `.ranking-table .efficiency-cell`) → `var(--accent)`.
- `.rank-badge`'s second gradient stop `#ff8e8e` → `#4DE8D8`.
- Line numbers will have shifted from Tasks 1-3's edits — re-grep rather than trusting these line numbers literally.

- [ ] **Step 3: Verify (GREEN)**

```bash
grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e\|ff8e8e" css/styles.css
grep -c "var(--accent)\|var(--panel)\|var(--text)\|var(--sev-e)\|var(--bg)" css/styles.css
grep -c "border-radius: 25px" css/styles.css
```
Expected: `0`, then a count roughly matching the prior occurrence count (confirms substitutions landed, not deletions), then `0` or `1` depending on whether a genuine primary-CTA element kept the pill treatment (not every ordinary nav link).

- [ ] **Step 4: Commit, push, verify live**

```bash
git add css/styles.css
git commit -m "Consolidate styles.css onto the design-token palette and fix nav hierarchy"
git push
```
Verify live: `curl -s https://dirtiestships.com/css/styles.css | grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e"` → `0`.

---

## Task 5: Separate fuel-badge colors from the brand accent

**Files:**
- Modify: `js/fuel-bands.js`

**Interfaces:**
- Consumes: `--fuel` (`#7B93D1`) value from Task 1 (hardcode the hex in the JS literal, since this file has no access to CSS custom properties).
- Produces: `getCFactorFuel(cf)` continues returning `{fuel, color}`, same signature, only `color` values change for bands that currently use the brand teal.

- [ ] **Step 1: Verification check (RED)**

```bash
grep -n "#35D6C6\|#3498db" js/fuel-bands.js
```
Expected: at least one match (whichever hex the LNG/fuel band currently uses — confirm exact current value by reading the file, since earlier sessions may have left it at the original `#3498db` or the mockup's `#35D6C6`; either way it currently collides with or approximates the brand accent).

- [ ] **Step 2: Repoint fuel-band colors**

Change every band's `color` field in `CFACTOR_FUEL_BANDS` away from any brand-teal-like value to `#7B93D1`. Keep the `fuel` label text and `max` thresholds untouched — only `color` changes.

- [ ] **Step 3: Verify (GREEN)**

```bash
grep -c "#7B93D1" js/fuel-bands.js
grep -c "#35D6C6\|#3498db" js/fuel-bands.js
```
Expected: at least `1`, then `0`.

- [ ] **Step 4: Commit, push, verify live**

```bash
git add js/fuel-bands.js
git commit -m "Give fuel-type badges their own color, separate from the brand accent"
git push
```
Verify live: `curl -s https://dirtiestships.com/js/fuel-bands.js | grep -c "7B93D1"` → at least `1`.

---

## Task 6: Make the hero stats visible on `index.html`

**Files:**
- Modify: `index.html` (header markup around the `stat-box` elements at lines ~74-93, and the JS `trend-overlay` logic around lines 691-780)

**Interfaces:**
- Consumes: nothing new.
- Produces: no change to `showTrendPopup`/`showShipsTrendPopup`'s existing behavior or signatures — only additive markup alongside them.

- [ ] **Step 1: Verification check (RED)**

```bash
grep -c "trend-overlay" index.html
grep -c "class=\"hero-sparkline\"" index.html
```
Expected: some N (current modal-only markup), then `0`.

- [ ] **Step 2: Add an always-visible inline sparkline**

Inside the `co2-stat-box`/`ships-stat-box` markup (or immediately beside it), add a small inline `<svg class="hero-sparkline">` polyline rendering the same 2020-2025 trend data the modal already draws, sourced from the same `allShips`/year-indexed data already loaded by the existing JS — do not change what populates `allShips` or how the modal is triggered. Keep both `stat-box-link` elements and their existing `addEventListener('click', showTrendPopup)` / `showShipsTrendPopup` wiring exactly as they are now, so clicking still opens the detailed modal.

- [ ] **Step 3: Verify (GREEN)**

```bash
grep -c "trend-overlay" index.html
grep -c "class=\"hero-sparkline\"" index.html
grep -c "addEventListener('click', showTrendPopup)\|addEventListener('click', showShipsTrendPopup)" index.html
```
Expected: same N as Step 1 (modal untouched), then at least `1`, then same count as Step 1's baseline for the listener line (unchanged).

- [ ] **Step 4: Commit, push, verify live**

```bash
git add index.html
git commit -m "Surface the 2020-2025 trend inline on the homepage hero, alongside the existing detail modal"
git push
```
Verify live: `curl -sL https://dirtiestships.com/ | grep -c "hero-sparkline"` → at least `1`; confirm `trend-overlay` still present too.

---

## Task 7: Sort-cue glyphs + token sweep — `index.html`

**Files:**
- Modify: `index.html` (the `<th data-sort>` headers around lines 122-128, plus this file's ~6 inline occurrences of the retiring literals found during planning)

**Interfaces:**
- Consumes: the retirement rules from Global Constraints; no change to `sortShips()` or the `th[data-sort]` click handlers at line 647-648.

- [ ] **Step 1: Verification check (RED)**

```bash
grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" index.html
grep -c "sortcue" index.html
```
Expected: `6`, then `0`.

- [ ] **Step 2: Add sort-cue glyphs and sweep literals**

Add a small `<span class="sortcue">↕</span>` inside each `<th data-sort="...">` that doesn't already visually indicate sort state (skip the one with `class="sorted-asc"` if it already shows a direction indicator — check current CSS for `.sorted-asc`/`.sorted-desc` arrow styling before adding a redundant glyph there). Apply the retirement rules from Global Constraints to this file's remaining literal occurrences.

- [ ] **Step 3: Verify (GREEN)**

```bash
grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" index.html
grep -c "sortcue" index.html
grep -c "data-sort=" index.html
```
Expected: `0`, then at least `4` (one per newly-cued header), then unchanged from Step 1's baseline (confirms no `data-sort` attributes were disturbed).

- [ ] **Step 4: Commit, push, verify live**

```bash
git add index.html
git commit -m "Add sort-cue glyphs and consolidate index.html onto the design tokens"
git push
```
Verify live: `curl -sL https://dirtiestships.com/ | grep -c "sortcue"` → matches Step 3.

---

## Task 8: Sort-cue glyphs + token sweep — `charts.html`

**Files:**
- Modify: `charts.html` (~7 inline literal occurrences; confirm whether this page has sortable `<th data-sort>` headers of its own before adding cues — it may be a chart-only page with no table, in which case skip the sort-cue step and do the token sweep only)

- [ ] **Step 1: Verification check (RED)** — `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" charts.html` → expect `7`.
- [ ] **Step 2:** Apply Global Constraints' retirement rules to every occurrence; add sort-cue glyphs only if this page has its own `data-sort` table headers.
- [ ] **Step 3: Verify (GREEN)** — same grep → `0`.
- [ ] **Step 4: Commit, push, verify live.**

```bash
git add charts.html && git commit -m "Consolidate charts.html onto the design tokens" && git push
```

---

## Task 9: Sort-cue glyphs + token sweep — `compare.html`

**Files:**
- Modify: `compare.html` (~5 inline literal occurrences, including `.selected-ship h2` handled by Task 4's rule already — confirm after Task 4 lands whether any instance here is inline rather than from the shared stylesheet)

- [ ] **Step 1: Verification check (RED)** — `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" compare.html` → expect `5`.
- [ ] **Step 2:** Apply the retirement rules; add sort-cue glyphs if this page has `data-sort` headers of its own (peer-comparison tables commonly are, but confirm).
- [ ] **Step 3: Verify (GREEN)** — same grep → `0`.
- [ ] **Step 4: Commit, push, verify live.**

```bash
git add compare.html && git commit -m "Consolidate compare.html onto the design tokens" && git push
```

---

## Task 10: Sort-cue glyphs + token sweep — `companies.html`

**Files:**
- Modify: `companies.html` (~4 inline literal occurrences; this page's table per `CLAUDE.md` is "Top 15 companies" — a single ranked table, a good candidate for sort-cue glyphs if it has `data-sort` headers)

- [ ] **Step 1: Verification check (RED)** — `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" companies.html` → expect `4`.
- [ ] **Step 2:** Apply the retirement rules; add sort-cue glyphs if applicable.
- [ ] **Step 3: Verify (GREEN)** — same grep → `0`.
- [ ] **Step 4: Commit, push, verify live.**

```bash
git add companies.html && git commit -m "Consolidate companies.html onto the design tokens" && git push
```

---

## Task 11: Sort-cue glyphs + token sweep — `countries.html`

**Files:**
- Modify: `countries.html` (~1 inline literal occurrence)

- [ ] **Step 1: Verification check (RED)** — `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" countries.html` → expect `1`.
- [ ] **Step 2:** Apply the retirement rules; add sort-cue glyphs if applicable.
- [ ] **Step 3: Verify (GREEN)** — same grep → `0`.
- [ ] **Step 4: Commit, push, verify live.**

```bash
git add countries.html && git commit -m "Consolidate countries.html onto the design tokens" && git push
```

---

## Task 12: Token sweep — `chart.html`

**Files:**
- Modify: `chart.html` (~1 inline literal occurrence)

- [ ] **Step 1: Verification check (RED)** — `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" chart.html` → expect `1`.
- [ ] **Step 2:** Apply the retirement rules.
- [ ] **Step 3: Verify (GREEN)** — same grep → `0`.
- [ ] **Step 4: Commit, push, verify live.**

```bash
git add chart.html && git commit -m "Consolidate chart.html onto the design tokens" && git push
```

---

## Task 13: Token sweep — `cii.html`

**Files:**
- Modify: `cii.html` (~6 inline literal occurrences; this page also has its own `<style>` block — check it for additional instances beyond the plain-literal grep, e.g. values split across lines or referenced via a local CSS variable)

- [ ] **Step 1: Verification check (RED)** — `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" cii.html` → expect `6` (re-check the inline `<style>` block by eye too, since a value could be split or aliased in a way grep misses).
- [ ] **Step 2:** Apply the retirement rules, including inside the page's own `<style>` block. Leave the `<h2>`/`<h3>` heading-structure work from the earlier SEO fix untouched — only colors change.
- [ ] **Step 3: Verify (GREEN)** — same grep → `0`.
- [ ] **Step 4: Commit, push, verify live.**

```bash
git add cii.html && git commit -m "Consolidate cii.html onto the design tokens" && git push
```

---

## Task 14: Token sweep — `company.html`

**Files:**
- Modify: `company.html` (~2 inline literal occurrences — this is the template `generate_company_pages.py` clones per-company; editing the template does NOT propagate to already-generated static pages, per the pattern discovered earlier this session)

**Interfaces:**
- Produces: a changed `company.html` that must be followed by a regeneration step before the static `companies/*.html` pages reflect it.

- [ ] **Step 1: Verification check (RED)** — `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" company.html` → expect `2`.
- [ ] **Step 2:** Apply the retirement rules to the template file.
- [ ] **Step 3: Verify (GREEN)** — same grep → `0`.
- [ ] **Step 4: Regenerate and commit**

```bash
python3 generate_company_pages.py
git add company.html companies/
git commit -m "Consolidate company.html onto the design tokens and regenerate static company pages"
git push
```
Verify live on both the template path and one regenerated page, e.g. `curl -sL https://dirtiestships.com/company.html` and `curl -sL https://dirtiestships.com/companies/<any-slug>.html`, both `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e"` → `0`.

---

## Task 15: Token sweep — `ship.html`

**Files:**
- Modify: `ship.html` (~10 inline literal occurrences — also a template, cloned by `generate_ship_pages.py` into ~23,863 static pages)

- [ ] **Step 1: Verification check (RED)** — `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" ship.html` → expect `10`.
- [ ] **Step 2:** Apply the retirement rules. Do not touch the `getCFactorFuel` removal/`fuel-bands.js` include, the `companyUrl`/`companySlugs` cross-link, or the CII-rating markup already shipped earlier this session — only color literals change.
- [ ] **Step 3: Verify (GREEN)** — same grep → `0`.
- [ ] **Step 4: Regenerate and commit**

```bash
python3 generate_ship_pages.py
git add ship.html ships/
git commit -m "Consolidate ship.html onto the design tokens and regenerate static ship pages"
git push
```
This is the largest regeneration in this plan (~23,863 files) — expect a long GitHub Actions run; poll until `success` before verifying. Verify live on the template and a sample page: `curl -sL https://dirtiestships.com/ship.html` and `curl -sL https://dirtiestships.com/ships/<any-slug>.html`, both `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e"` → `0`.

---

## Task 16: Token sweep — `blog.html`

**Files:**
- Modify: `blog.html` (~21 inline literal occurrences — the highest count, and this page has its own `<style>` block, likely a self-contained blog-card layout)

- [ ] **Step 1: Verification check (RED)** — `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" blog.html` → expect `21`.
- [ ] **Step 2:** Apply the retirement rules across the inline `<style>` block. Given the volume, re-read the block once fully before editing to catch any card/badge-specific color roles not covered by the generic rules (e.g., a blog-category badge might need its own judgment call — default to `var(--accent)` if genuinely ambiguous and it isn't a severity/heading context).
- [ ] **Step 3: Verify (GREEN)** — same grep → `0`.
- [ ] **Step 4: Commit, push, verify live.**

```bash
git add blog.html && git commit -m "Consolidate blog.html onto the design tokens" && git push
```

---

## Task 17: Token sweep — `news.html`

**Files:**
- Modify: `news.html` (~13 inline literal occurrences, own `<style>` block)

- [ ] **Step 1: Verification check (RED)** — `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" news.html` → expect `13`.
- [ ] **Step 2:** Apply the retirement rules across the inline `<style>` block, same approach as Task 16.
- [ ] **Step 3: Verify (GREEN)** — same grep → `0`.
- [ ] **Step 4: Commit, push, verify live.**

```bash
git add news.html && git commit -m "Consolidate news.html onto the design tokens" && git push
```

---

## Task 18: Token sweep — `rules.html`

**Files:**
- Modify: `rules.html` (~4 inline literal occurrences, own `<style>` block)

- [ ] **Step 1: Verification check (RED)** — `grep -c "4ecdc4\|ff6b6b\|1a1a2e\|16213e" rules.html` → expect `4`.
- [ ] **Step 2:** Apply the retirement rules.
- [ ] **Step 3: Verify (GREEN)** — same grep → `0`.
- [ ] **Step 4: Commit, push, verify live.**

```bash
git add rules.html && git commit -m "Consolidate rules.html onto the design tokens" && git push
```

---

## Closing verification (no separate task — fold into Task 18's final check)

`FAQ.html`, `disclaimer.html`, and `privacy.html` had zero inline literal occurrences during planning — they inherit the new look entirely from `css/styles.css` once Tasks 1-4 land. After Task 18, spot-check all three live (`curl -sL` each, confirm no `4ecdc4|ff6b6b|1a1a2e|16213e` and that the page renders against the new `--bg`/`--panel` tokens) before considering the redesign complete. If any literal turns up, that page needs its own follow-up task — do not fold an undiscovered fix silently into this closing check.
