---
name: editorial-orange-light
tags: [editorial, clean, high-contrast, light-mode, bold-typography, orange-accent, confident, tech, corporate]
surface: web-landing
---

# Editorial Orange Light

## Style Scope

This guide is self-contained. Apply its palette, alternating light/dark band structure, stepped corner radii, and accent discipline only when this preset is selected. Keep structural wrappers transparent; never nest redundant white cards on top of already-clean light bands.

## Ready-to-Use CSS Tokens

```css
:root {
  --bg-page: #FAFAFA;
  --bg-alternate: #F4F4F5;
  --panel-ink: #18181B;
  --panel-deep: #09090B;
  --panel-raised: #27272A;
  --panel-inset: #3F3F46;

  --text-primary: #18181B;
  --text-secondary: #52525B;
  --text-muted: #71717A;
  --text-on-panel: #FFFFFF;
  --text-on-panel-muted: #A1A1AA;

  --border-hairline: #E4E4E7;
  --border-strong: #D4D4D8;
  --border-on-panel: #27272A;

  --accent-primary: #FF5A00;
  --accent-pressed: #E14F00;
  --accent-signal-blue: #2563EB;
  --color-success: #27C93F;
  --color-warning: #FFBD2E;
  --color-danger: #FF5F56;

  --font-sans: "Inter", "Noto Sans SC", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", "IBM Plex Mono", ui-monospace, monospace;
}
```

## Style Summary

A near-white tech marketing page that gets its structural authority from **solid near-black bands rather than decorative borders**. The page ground is `#FAFAFA`; key sections — product showcase, feature bands, closing CTA — drop onto `#18181B` or `#09090B` panels with generous internal padding so the reader moves through crisp alternating light and dark chapters.

One decisive saturated orange (`#FF5A00`) performs every accent role: primary CTA, active state, progress fill, inline link arrow. Nothing else competes with it. Every neutral belongs to one unified **Zinc ramp (`#09090B → #FAFAFA`)**, ensuring light and dark sections feel crafted from the same material.

### Key Aesthetics

- **Alternating light & near-black bands**: `#FAFAFA` page ground punctuated by full-bleed `#18181B` panels — contrast *is* the layout.
- **One decisive orange (`#FF5A00`)**: never diluted into pale peach tints or washes; secondary states step along the Zinc ramp instead.
- **Unified Zinc neutral ramp**: consistent coolness across light surfaces and dark panels.
- **Uppercase eyebrow labels**: `11–12px` semibold with `+1.5px` tracking above section headlines (keep `0` tracking for CJK tags).
- **Stepped soft-square radii**: `8px` interactive → `10px` nested card → `14px` panel → `24px` band block, so nesting always reads geometrically right.
- **Windowed product mock-ups as hero art**: realistic application chrome with real UI inside rather than empty placeholder rectangles.

## Color System

### Core Backgrounds

| Token | Value | Usage |
|---|---|---|
| Page Background | `#FAFAFA` | Root page ground, light half of band pairs |
| Page Alternate | `#F4F4F5` | Quiet strips between two light sections |
| Panel Ink | `#18181B` | Full-bleed dark sections, dark feature bands, CTA block |
| Panel Deep | `#09090B` | Application-mock chrome, darkest inset wells |
| Panel Raised | `#27272A` | Cards and rows sitting inside a dark panel |
| Panel Inset | `#3F3F46` | Inputs, tracks, and wells inside a dark panel |

### Text & Border Tokens

| Token | Value | Usage |
|---|---|---|
| Ink / Secondary / Muted | `#18181B` / `#52525B` / `#71717A` | 3-tier hierarchy on light |
| On Panel Primary / Muted | `#FFFFFF` / `#A1A1AA` | 2-tier hierarchy on dark panels |
| Accent Text | `#FF5A00` | Inline links, active labels, emphasized numerals |
| Hairline / Strong / On Panel | `#E4E4E7` / `#D4D4D8` / `#27272A` | Clean structural boundaries |

### Accent Discipline

Give `#FF5A00` to **one primary focal action per viewport**. Reserve Signal Blue (`#2563EB`) strictly if one dedicated community/testimonial band needs to break the two-tone rhythm. Never invent lighter pastel oranges for hover/selected surfaces — use `#E14F00` for pressed orange or `#F4F4F5` / `#27272A` Zinc surfaces for secondary highlights.

## Typography

| Level | Size | Weight | Tracking | Line Height | Usage |
|---|---|---|---|---|---|
| Display | `48–64px` | 700 | `-1.5px` (CJK: `-0.01em`) | `1.05` | Hero headline (2 lines max) |
| Title 1 | `32–40px` | 700 | `-0.5px` | `1.18` | Section headlines |
| Title 2 | `24px` | 600 | `0` | `1.25` | Card and panel titles |
| Title 3 | `20px` | 600 | `0` | `1.3` | Sub-headings, callouts |
| Body Large | `16px` | 400 | `0` | `1.5` (CJK: `1.7`) | Hero sub-copy, section intros |
| Body | `14px` | 400 | `0` | `1.5` (CJK: `1.7`) | Descriptions, list copy |
| Label | `14px` | 500–600 | `0` | `1.3` | Nav links, buttons, table headers |
| Eyebrow | `11px` | 600 | `+1.5px` (CJK: `0`) | `1.4` | Uppercase section markers |
| Code | `12px` | 400 | `0` | `1.5` | Monospace snippets, token values |

## Spacing, Layout & Radius

- **Container**: centered `max-width: 1200px`, outer horizontal padding `32–80px`.
- **Hero**: 2-column split — left copy (`max-width: 520px`) + right windowed product mock-up.
- **Feature grid**: 3 equal cards on an inverted `#18181B` band (`gap: 24px`, card padding `24–28px`).
- **Footer**: fixed brand column (`240px`) + auto-sized link groups + flexible newsletter column (avoid equal-flexing link columns and newsletter together so link columns don't overflow).
- **Stepped Corner Radius**:
  - `4px`: progress tracks, thin indicators
  - `8px`: buttons, inputs, small tags
  - `10px`: cards nested inside a dark panel
  - `14px`: feature panels, product mock-up frame
  - `24px`: rounded full-bleed dark band blocks
  - `9999px`: avatars, status dots, capsule pills
- **Icons**: Lucide outline (`2px` stroke, rounded caps), `#FF5A00` for primary action emphasis, `#52525B` on light, `#A1A1AA` on dark panels, `#FFFFFF` on orange fills.
