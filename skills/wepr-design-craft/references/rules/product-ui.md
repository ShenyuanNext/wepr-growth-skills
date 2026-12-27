# Functional Product UI Laws

Apply this rule whenever designing or coding a **functional web app, SaaS workspace, CRM, settings view, internal tool, or interactive console** — interfaces people use to get work done, not marketing pages.

---

## 1. Eight Product UI Principles

1. **Purpose First**: every screen has one unmistakable primary job and one primary action. If two goals fight for attention, split them into separate views or tabs.
2. **One Dominant Region**: establish one primary work surface (editor, canvas, list, feed, detail pane) and at most one subordinate zone before reaching for a third. Avoid symmetrical grids of equal-weight boxes.
3. **Action Hierarchy (5-Level Button Ladder)**:
   - `1. Primary` — solid primary fill (`Save`, `Create`, `Publish`). **At most one per section or dialog.**
   - `2. Secondary` — subtle muted fill for a clear alternative action.
   - `3. Outline` — hairline border (`Cancel`, `Back`, `Export`).
   - `4. Ghost` — borderless inline/toolbar/nav actions.
   - `5. Destructive` — semantic red (`Delete`, `Revoke`), always requiring confirmation and paired with `Cancel` on its left.
   - Never give two sibling buttons equal visual weight. Move rare actions into an overflow (`...`) menu.
4. **Entity Integrity**: any card, header, or row representing a real record (user, order, ticket, deployment, document) must display in clear reading order:
   - **Name / Identifier** (strongest weight)
   - **Status** (semantic pill: green active, amber pending, red error, muted neutral)
   - **1–3 key metadata fields** (muted, `13–14px`)
   - **Primary action** (one visible control; secondary actions in overflow)
5. **Density Intentionality**: choose **one** density mode per screen and hold it everywhere:
   - **Compact** (tables, monitoring, logs): cell padding `8px 12px`, `gap: 8px`, body `13–14px`, controls height `32–36px`.
   - **Medium** (default SaaS screens): padding `12px 16px`, `gap: 12–16px`, body `14–15px`, controls height `40–44px`.
   - **Airy** (onboarding, settings, wizards): padding `20–24px`, `gap: 20–24px`, body `16px`, controls height `44–48px`, section gap `32–48px`.
6. **Constraint Over Decoration**: if an element does not aid navigation, comprehension, decision-making, or action, remove it. No marketing hero banners or decorative gradients inside functional apps.
7. **Recognition Over Recall**: keep navigation and primary controls in stable, predictable locations. Pair icons with explicit text labels on primary navigation and key buttons; never force users to guess icon-only mysteries unless the icon is universally unambiguous (close `×`, search, overflow `⋮`).
8. **Progressive Disclosure**: show essentials immediately; place advanced filters, raw metadata, and rare settings inside detail drawers, accordions, or secondary tabs.

---

## 2. Five Mandatory Data States

Every data-driven panel, list, or table must account for reality beyond the happy path. Never leave an unexplained blank rectangle:

1. **Populated**: realistic domain data (varied names, plausible dates, mixed statuses — never repeated placeholder copies).
2. **Loading**: skeleton rows/cards mirroring the exact column widths and layout height to prevent layout shift.
3. **Empty**: quiet icon + one-line explanation of why it's empty + one primary CTA to create the first item (or reset active filters).
4. **Error**: clear plain-language error message + explicit recovery action (`Retry` / `Check connection`).
5. **Restricted / Permission-gated** (where applicable): state what permission is missing and who/how to request access.

---

## 3. Interactive State Completeness

Every interactive control (buttons, inputs, tabs, table rows, toggles, nav links) needs coherent visual feedback across all five states:

- **Default** — calm resting state.
- **Hover** — one surface step lighter/darker or subtle border emphasis (never jarring color swaps).
- **Active / Pressed** — slight inset or deeper shade.
- **Focus-visible** — accessible `2px` focus ring (`outline-offset: 2px`) in the primary/focus token for keyboard users.
- **Disabled** — visibly reduced opacity (`0.45–0.5`) with `cursor: not-allowed` and no hover lift.

---

## 4. Spatial & Zone Discipline

- **Pick one dominant layout axis** and avoid nested scroll containers on the same axis.
- **Common product skeletons**:
  - `Rail + Work`: fixed sidebar `240–280px` + fluid main surface.
  - `Topbar + Work`: header `56–64px` + fluid workspace.
  - `Master + Detail`: list pane `320–400px` + detail pane `flex: 1`. (Inside the narrow list pane, use compact stacked rows — avatar + title + 1 meta line + status — **never** a 5-column table.)
  - `Focused Single Column`: centered work surface (`max-width: 720–960px`) on a tinted page background for settings, forms, and document editors.
- Separate zones using **surface contrast and a single `1px` hairline border**, not stacked divider lines or chunky drop shadows.
- Action alignment: right-align modal, card, and form footer actions (`justify-content: flex-end`).
