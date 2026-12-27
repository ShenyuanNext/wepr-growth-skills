# Dashboard, Admin & Data-Table Anatomy

Apply this rule whenever designing or coding an **analytics dashboard, admin panel, monitoring console, or data-table screen**.

Commit to **Compact** or **Compact-Medium** density across the whole surface. Visual identity (palette, fonts, corner radii) comes from the active style guide; these rules supply structural engineering depth.

---

## 1. Shell & Sidebar Footer-Sink Contract

Only use `Sidebar + Main` when multi-section navigation genuinely warrants it. When you do:

- **Sidebar width**: fixed `240–280px`, full viewport height (`100vh` / sticky). A sidebar is strictly a vertical navigation rail — never cram marketing headlines or horizontal navbars into it.
- **Footer-Sink Contract**: structure the sidebar as **exactly two vertical flex groups** under `justify-content: space-between`:
  - **Top group** (`justify-content: flex-start`): Brand mark + stacked nav sections (ordinary `Settings` / `Team` links stay in nav).
  - **Bottom group**: Account / workspace profile footer only.
  - *Why:* placing Brand, Nav, and Footer as three equal siblings under `space-between` leaves navigation awkwardly floating in the middle of the rail.
- **Brand-to-Nav rhythm**: use one clean vertical gap (`24–36px`) between Brand and first Nav section. Don't stack bottom padding + divider + margin and create a dead gap.
- **Nav items**: horizontal row (`gap: 12px`, `padding: 10px 16px`), `18–20px` icon + `14px` label (always icon + text unless using a dedicated 64px icon-rail style such as `japanese-swiss-light`). Active item uses **either** an accent surface tint **or** a left indicator bar — never both.
- **Nav count badges**: full pill (`border-radius: 9999px`, `padding: 2px 8px`, `11px` semibold), never a raw square box.
- **Top bar**: height `56–64px`, `padding: 0 24px`, `space-between` — page title/breadcrumbs left; search, notifications, and primary action right.

---

## 2. KPI / Metric Strip

- **3–4 equal-width cards** in one horizontal row (`gap: 16–20px`).
- **Card surface discipline**: use **either** a `1px` hairline border **or** a subtle surface fill stepped off the page background — never heavy borders + heavy shadows together.
- **Internal vertical stack** (`padding: 20–24px`, `gap: 8–12px`):
  1. Label (`12–13px`, muted, optionally uppercase with subtle tracking)
  2. Primary value (`28–38px`, bold, `font-variant-numeric: tabular-nums` or monospace)
  3. Trend chip on **its own line below the value** (never squeezed beside a `36px` numeral inside a narrow card, where it wraps or collides).
- **Semantic trend color**: upward positive = green (`--success`), downward negative = red (`--destructive`) — never reuse the brand accent for directional trends.

---

## 3. Real Charts (Never Empty Placeholder Boxes)

- Place charts in a 2-column row (`gap: 20–24px`) or full-width primary panel, each card containing **header (title left + period/filter right)** and **one clear insight**.
- Render **real proportional data** (SVG, Canvas, or flex/CSS bars with varied realistic values such as `48 / 72 / 60 / 96 / 84 / 120 / 68` across 7–12 periods) — never equal-height dummy bars and never a gray "Chart goes here" box.
- Highlight the **peak or current period** with the accent color and render remaining bars in a quiet muted tone.
- **Donut / Ring charts**: render with proper concentric SVG strokes (`stroke-dasharray` / `stroke-dashoffset`) with the primary figure centered inside.
- **Legends**: color dot (`8px`) + label + explicit `6–8px` gap + tabular value — never let text collide against numbers.
- **Tooltips**: always give floating callouts a solid surface fill (`--card`), `1px` hairline border, `6px` radius, and `8px 10px` padding so text never floats naked over gridlines.

---

## 4. Strict Data-Table Craft

- **True column alignment**: use semantic `<table>` or CSS Grid with identical column tracks for header and every body row. Never fake columns with loose flex items that drift row-to-row.
- **Role-based column widths**:
  - Identifier / Primary name: `200–250px` (may stack primary title + muted subtitle/email)
  - Flexible description / title: `1fr` (`minmax(180px, 1fr)`)
  - Status pill: `100–120px`
  - Date / Timestamp: `120–150px`
  - Numeric amount / metric: `90–120px`
  - Row actions: `72–96px`
- **Type-based alignment** (header alignment MUST match its column):
  - Text / Labels → **Left**
  - Numbers / Currency / Dates → **Right** (with `tabular-nums`)
  - Status badges & Action buttons → **Center** (or right for trailing icon actions)
- **Header row**: distinct subtle tint or `1px` bottom hairline, `12–13px` medium/semibold muted text, `padding: 12px 16px`.
- **Rows touch cleanly**: zero gap between table rows (`border-collapse: collapse` / `gap: 0`). Separate rows with **either** a `1px` bottom hairline (omitted on the final row) **or** a whisper-light zebra tint — pick one, never both. Apply `border-radius: 8–12px` + `overflow: hidden` to the **outer table container**, not individual rows.
- **Status pills**: text lives cleanly *inside* a padded pill (`border-radius: 9999px`, `padding: 2px 10px`, `12px` medium, high contrast against the pill fill).
- **Row actions**: at most 1–2 quiet inline icon buttons or a single `⋮` overflow menu in the trailing cell. Never litter every row with three colored buttons.
- **Table footer & states**: include result count + clean pagination (`32×32px` controls, `gap: 4px`, active page accented), plus design/implement **Empty** and **Loading skeleton** states.
- **Responsive fallback**: below `768px`, switch wide multi-column tables into stacked record cards (`label: value` pairs) or an intentional horizontal scroll wrapper with sticky primary column — never crush 6 columns into unreadable vertical letters.

---

## 5. Completeness & Alignment Bar

- Ship **at least 6 realistic, varied rows** in tables/lists (2–3 rows look like an unfinished wireframe).
- A complete dashboard includes: KPI strip + primary analytical visual or table + at least one supporting operational block (activity feed, status list, or quick actions).
- **Single padding owner**: section wrapper rows (`kpi-row`, `charts-row`) carry `0` horizontal padding — the main workspace column owns the outer gutter so KPI cards, charts, and tables share razor-straight left and right edges.
