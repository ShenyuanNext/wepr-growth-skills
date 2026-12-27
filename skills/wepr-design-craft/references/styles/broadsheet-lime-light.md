---
name: broadsheet-lime-light
tags: [editorial, magazine, clean, light-mode, minimal, serif, lime-accent, crisp, data-focused, tech]
surface: web-saas
---

# Broadsheet Lime Light

## Style Scope

This guide is self-contained. Apply its palette, radius ceiling, hairline borders, and typographic voice only when this preset is selected. Structural wrappers stay transparent (no fills, borders, or drop shadows unless intentionally a card, panel, input, button, or data table).

## Ready-to-Use CSS Tokens

```css
:root {
  --bg-page: #FFFFFF;
  --bg-alternate: #FAFAFA;
  --surface-card: #FFFFFF;
  --surface-inset: #F5F5F5;
  --surface-ink: #171717;
  --surface-ink-soft: #303030;

  --text-primary: #262626;
  --text-secondary: #525252;
  --text-muted: #737373;
  --text-faint: #A3A3A3;
  --text-on-ink: #FFFFFF;
  --text-on-accent: #171717;

  --border-hairline: #E5E5E5;
  --border-subtle: #F0F0F0;
  --border-strong: #D4D4D4;
  --border-ink: #171717;

  --accent-lime: #A3E635;
  --accent-lime-soft: #ECFCCB;
  --accent-mint: #7EE2B8;
  --color-success: #16A34A;
  --color-warning: #F59E0B;
  --color-danger: #DC2626;

  --font-sans: "Geist", "Inter", "Noto Sans SC", system-ui, sans-serif;
  --font-serif-emphasis: "Fraunces", "Noto Serif SC", Georgia, serif;
  --font-data: "Inter", system-ui, sans-serif;
}
```

## Style Summary

A paper-white product page that borrows its manners from a broadsheet newspaper: near-black ink on white, `1px` hairline rules instead of shadows, and **one italic serif word dropped inside an otherwise sans-serif headline** to carry the emphasis. Surfaces are `#FFFFFF` and `#FAFAFA`, separated by `#E5E5E5` hairlines rather than drop shadows, so the page stays flat and crisp.

The single accent is an electric lime (`#A3E635`), strictly rationed: the primary button, the "most popular" pricing badge, one bar in a seven-bar chart, one verified state. Against a quiet newsprint page, a lime chip reads like a highlighter stroke on paper — which is why a second competing accent would ruin it.

### Key Aesthetics

- **Hairline structure, zero shadows**: `1px` `#E5E5E5` rules define cards, table rows, and section boundaries.
- **One italic serif word inside a sans headline**: `Geist` carries the headline; a single word switches to `Fraunces` italic. *(For CJK headlines, swap one key phrase to a serif weight/highlight instead of synthetic italic.)*
- **Rationed electric lime**: **at most one `#A3E635` element per viewport height**, always paired with `#171717` ink text (white on lime fails contrast).
- **Tight radius ceiling (`8px` max)**: `4px` and `8px` only (`9999px` for pills/avatars) — oversized rounded corners break the printed editorial tension.
- **Live-product proof panels**: hero and feature areas show a real structured answer card / readout rather than abstract illustrations.
- **Data as body copy**: analytics blocks share the page's editorial typography, with `36–48px` tabular numerals doing the shouting.

## Color System

### Core Backgrounds

| Token | Value | Usage |
|---|---|---|
| Page Background | `#FFFFFF` | Root page ground |
| Page Alternate | `#FAFAFA` | Alternating sections, table headers, quiet bands |
| Card Surface | `#FFFFFF` | Cards and panels distinguished by their `1px` hairline |
| Inset Surface | `#F5F5F5` | Inputs, chips, code wells |
| Ink Panel | `#171717` | The one inverted block per page (code blocks, callouts) |
| Ink Panel Soft | `#303030` | Elevated rows inside an inverted block |

### Text & Border Tokens

| Token | Value | Usage |
|---|---|---|
| Ink | `#262626` | Headlines, body copy, table values |
| Ink Secondary | `#525252` | Supporting copy, descriptions |
| Ink Muted | `#737373` | Metadata, timestamps, column headers |
| Ink Faint | `#A3A3A3` | Placeholders, disabled labels |
| On Ink / On Accent | `#FFFFFF` / `#171717` | Text on dark blocks / text on lime fills |
| Hairline / Subtle / Strong | `#E5E5E5` / `#F0F0F0` / `#D4D4D4` | Card borders, inner dividers, focused inputs |
| Ink Border | `#171717` | Emphasized featured pricing tier or selected card |

### Accent Law

| Token | Value | Usage |
|---|---|---|
| Primary Lime | `#A3E635` | Primary CTA, featured badge, peak chart bar |
| Lime Soft | `#ECFCCB` | Only tinted lime background allowed |
| Mint | `#7EE2B8` | Secondary chart series, healthy status |
| Success / Warning / Danger | `#16A34A` / `#F59E0B` / `#DC2626` | Semantic statuses only |

If two controls in the same viewport compete for lime, the more actionable one keeps `#A3E635` and the other drops to a `#171717` outline button.

## Typography

| Level | Size | Font | Weight | Tracking | Line Height | Usage |
|---|---|---|---|---|---|---|
| Display | `48px` | Geist (+ 1 Fraunces italic word) | 600 | `-1.5px` | `1.1` | Hero headline |
| Title 1 | `36px` | Geist | 600 | `-1px` | `1.2` | Section headlines, big metrics |
| Title 2 | `20px` | Geist | 600 | `0` | `1.25` | Card titles, pricing tier names |
| Title 3 | `16px` | Geist | 600 | `0` | `1.3` | Sub-headings, row titles |
| Body Large | `16px` | Geist | 400 | `0` | `1.55` | Hero sub-copy, section intros |
| Body | `14px` | Geist | 400 | `0` | `1.55` | Card copy, feature lists, table cells (CJK: `1.7`) |
| Label | `13px` | Geist | 600 | `0` | `1.3` | Buttons, active nav |
| Caption / Data | `12px` | Inter (`tabular-nums`) | 400–500 | `0` | `1.3` | Metadata, chart labels, chips |
| Eyebrow | `11px` | Geist | 600 | `+1.2px` | `1.2` | Uppercase section labels |

Reserve `Fraunces` italic solely for headline emphasis and pull quotes — never italicize labels or captions.

## Spacing, Layout & Radius

- **Container**: centered `max-width: 1200px`, generous section padding (`80–96px` vertical).
- **Hero**: left copy column (`max-width: 520px`) + right live-answer / product-proof panel.
- **Pricing**: 3 equal tiers; emphasize the middle tier with a `1px solid #171717` border + lime badge, not oversized scale distortion.
- **Corner radius**: `0px` (dividers/rules), `2px` (chart bars), `4px` (chips/tags/inputs), **`8px` ceiling** (cards, panels, buttons, pricing tiers), `9999px` (pills, avatars, toggles, status dots).
- **Icons**: Lucide outline (`1.5–2px` stroke), `14–16px` in buttons/lists, `#262626` ink or `#737373` muted.
