# Core UI Design Craft

Framework-agnostic craft laws extracted from production UI generation benchmarks. Apply these across HTML/CSS, React, Tailwind, Vue, Svelte, or native UI whenever building a screen, landing page, or web app.

> **Scope note:** These numbers target screen and web surfaces (web apps, marketing pages, mobile views). Presentation slides (16:9 decks) use a separate projection scale (32px body, 88–168px display) — never apply screen typography sizes to slides.

---

## 1. Anti-Boxing: Don't Put Everything in a Card

Wrapping every section, stat, or text group inside its own bordered white box is the #1 fingerprint of generic AI interfaces.

- Use a visible container (card, panel, modal, bordered frame) **only when it groups related interactive or record-level items for a real structural reason**.
- Structural layout wrappers (page shell, section container, header wrapper, grid row) stay **transparent** — no background fill, no border, no drop shadow.
- Create separation first with **whitespace, alignment, typography scale, and alternating full-bleed section backgrounds**, and reach for borders or cards last.

---

## 2. Semantic Token Roles & Surface Stepping

Define colors by **role**, not by raw hue name (`--surface-card` and `--text-muted`, never `--gray-500`). Bind tokens in CSS custom properties (`:root`) or your theme config so light/dark adaptation and rebranding stay coherent.

### Surface Ladder (never stack two identical surfaces)

- `--background`: outermost page canvas. Slightly tinted (e.g., `#F8FAFC`, `#FAFAFA`, `#F5F1EB`) rather than sterile `#FFFFFF`, unless the active style guide explicitly specifies paper white with hairline rules.
- `--card`: elevated panels, modals, or real cards sitting on `--background`.
- `--muted`: recessed surfaces — inputs, chips, subtle hover states, code wells.
- `--accent`: pressed states, active selections, nested emphasis.
- Every nested container steps **one level** lighter or darker than its parent. Stacking a `--card` inside another `--card` of the same fill flattens depth and forces ugly extra borders.

### 4-Step Text Hierarchy (the ladder IS the hierarchy)

1. `--foreground`: headings, primary metrics, record titles.
2. `--secondary-foreground`: body paragraphs, navigation labels.
3. `--muted-foreground`: captions, timestamps, helper copy, column headers.
4. Disabled / placeholder: lowest contrast tier (still legible for placeholders, clearly inactive for disabled controls).

Never render headings, body copy, and metadata in the same primary text color.

### Color Restraint & Semantic Isolation

- **1 primary action color + neutral scale** (plus at most 1 quiet accent if the chosen style guide defines one). Never exceed 2 saturated hues on a screen.
- Reserve `--primary` for **clickable actions, active states, and focus rings**. Using the primary color on decorative headings or random icons destroys affordance.
- Reserve semantic colors (`--success`, `--warning`, `--destructive`) strictly for system meaning; never repurpose error red or success green for brand decoration.
- **WCAG AA floor**: body text ≥ **4.5:1**, large text (≥ 24px or ≥ 18.66px bold) and UI boundaries ≥ **3:1**. Verify badges and chips against **their own background**, not the page background.

---

## 3. Typography Scale & Rhythm

- **Real scale contrast**: Display `48–64px`, Section Heading `28–36px`, Card Title `18–22px`, Body `15–16px`, Meta/Caption `12–13px`.
- **Weight discipline**: `600–700` for headings, `500` for UI labels/subtitles, `400` for body copy.
- **Inverse line-height**: tighter at display sizes (`1.02–1.15` for `40px+`), more open at body sizes (`1.5–1.6` for Latin; `1.7–1.8` for CJK — see `cjk-typography.md`).
- **Readable measure**: cap body paragraphs at `55–75ch` (`~640px` for Latin; `≤30` Han characters for CJK). Available viewport width is not permission to stretch prose across 1200px.
- **Tabular numerals**: apply `font-variant-numeric: tabular-nums` (or a monospace font) on KPI numbers, prices, timestamps, and table columns so digits align vertically without jitter.

---

## 4. 8px Spacing Grid & Contextual Padding

Pick spacing strictly from an 8px scale (`4, 8, 12, 16, 20, 24, 32, 48, 64, 80, 96, 120`) instead of arbitrary numbers. Proximity encodes relationship: gaps *between* groups must always be visibly larger than gaps *inside* a group.

- **Related inline items / icon + label**: `8–12px`
- **Form fields / card grid gutters**: `16–24px`
- **Content sections**: `24–32px` (product UI) or `48–80px` (marketing pages)
- **Marketing section vertical padding**: `80–120px`
- **Component internal padding**:
  - Cards: `20–24px`
  - Buttons: `10px 16px`
  - Inputs: `8px 16px`
  - Sidebar nav items: `10px 16px`
  - Page content column: `24–32px` (owned once by the column; inner transparent row wrappers carry `0` horizontal padding so edges stay razor-aligned)

---

## 5. Screen Layout Skeletons & Composition Recipes

Commit to **one clear layout structure** per screen rather than inventing ad-hoc nested grids:

- **Sidebar + Work Surface**: fixed sidebar `240–280px`, full viewport height; main column `flex: 1`, `padding: 24–32px`, `gap: 24px`.
- **Topbar + Content**: sticky or static header `56–64px` high, horizontal `space-between`, bottom hairline border only; centered content column (`max-width: 1040–1200px`).
- **Asymmetric 2-Column (2/3 + 1/3)**: dominant main region `flex: 1` + fixed supporting rail `320–360px`, `gap: 24px`.
- **Page Header**: horizontal `space-between`, `align-items: center` — breadcrumbs/title on the left, action group (`gap: 12px`) on the right.
- **Forms**: vertical stack `gap: 16px`; pair short related inputs (First/Last name) in a 2-column row; stack full-width fields (Email, Message) below; right-align submit actions at the bottom (`Cancel` left, `Primary` or `Destructive` right).
- **Metric Card**: `padding: 20–24px`, `gap: 4–8px` — muted label (`13–14px`) above bold tabular value (`28–36px`) above optional delta chip on its own line. Skip decorative icon boxes stuffed into corners; the number is the focal point.

---

## 6. Mobile & Responsive Restraint

- Keep the root viewport at `0` horizontal padding so full-bleed chrome, sticky headers, and full-width media reach screen edges cleanly.
- Give ordinary content sections a single shared `20–24px` horizontal gutter — never double-pad nested wrappers.
- On narrow viewports (`<768px`), collapse multi-zone shells into a single dominant column with supporting context stacked below or placed in a drawer/sheet. Never squeeze a desktop sidebar or 6-column table into a mobile screen.
