---
name: bauhaus-geometric-light
tags: [bauhaus, geometric, light-mode, primary-colors, bold-typography, sharp-corners, portfolio]
surface: web-portfolio
---

# Bauhaus Geometric Light

## Style Scope

This guide is self-contained. Apply its primary-color architectural triad, strict `0px` corners, single-family bold grotesk hierarchy, and flat gallery contrast only when this preset is selected. Structural layout wrappers stay transparent; never soften corners or introduce gradients/shadows.

## Ready-to-Use CSS Tokens

```css
:root {
  --bg-page: #FAFAFA;
  --surface-card: #FFFFFF;
  --surface-inset: #F5F5F5;

  --block-red: #D32F2F;
  --block-red-hover: #B71C1C;
  --block-blue: #1565C0;
  --block-yellow: #FBC02D;

  --text-primary: #212121;
  --text-secondary: #616161;
  --text-tertiary: #9E9E9E;
  --text-muted: #BDBDBD;
  --text-on-red-blue: #FFFFFF;
  --text-on-yellow: #212121;

  --border-default: #E0E0E0;
  --border-subtle: #EEEEEE;
  --border-active: #212121;

  --color-success: #2E7D32;
  --color-warning: #F57F17;
  --color-error: #C62828;

  --radius-all: 0px;

  --font-sans: "Work Sans", "Noto Sans SC", system-ui, sans-serif;
}
```

## Style Summary

A bold architectural interface channeling the 1920s **Bauhaus** movement: geometric rigor, strict `0px` right angles, and confident primary-color anchors. The `#FAFAFA` canvas behaves like a neutral gallery wall against which deliberate blocks of **Red (`#D32F2F`)**, **Blue (`#1565C0`)**, and **Yellow (`#FBC02D`)** establish hierarchy without ornament.

`Work Sans` handles the entire system with two decisive weights (`700` industrial authority for headings and labels; `400` crisp legibility for body). Every rectangle meets its neighbor at a sharp `90°` corner.

### Key Aesthetics

- **Primary color triad as structural anchors**: Red (`#D32F2F`) for primary action/focus, Blue (`#1565C0`) for secondary/navigation anchors, Yellow (`#FBC02D`) for callout highlights — **paired with `#212121` ink on yellow and `#FFFFFF` on red/blue**.
- **Zero border-radius (`0px`) everywhere**: buttons, cards, badges, inputs, modals — zero curves.
- **Single-family industrial grotesk**: `Work Sans` `700` vs `400` builds total clarity without font clutter.
- **Gallery-white canvas (`#FAFAFA`) + flat `#FFFFFF` surfaces**: zero drop shadows, zero gradients.
- **Architectural 8px grid**: asymmetric modular blocks anchored by crisp hairline rules (`#E0E0E0`) or bold color rectangles.

## Color System

| Token | Value | Usage |
|---|---|---|
| Page Background | `#FAFAFA` | Gallery-white root canvas |
| Card Surface / Inset | `#FFFFFF` / `#F5F5F5` | Flat cards / input wells |
| Primary Red / Hover | `#D32F2F` / `#B71C1C` | Primary CTA, active nav marker, bold accent block |
| Secondary Blue | `#1565C0` | Secondary CTA, navigation block, structural anchor |
| Tertiary Yellow | `#FBC02D` | Highlight callout, tag block (always `#212121` ink text) |
| Primary / Secondary / Tertiary Text | `#212121` / `#616161` / `#9E9E9E` | Headings / body / metadata |
| Default / Active Border | `#E0E0E0` / `#212121` | Hairline structure / focused crisp black outline |

Keep ≥ 70% of the screen in gallery white, crisp white, and `#212121` ink so the primary triad reads as curated museum geometry rather than a children's toy box.

## Typography

| Level | Size | Weight | Tracking | Line Height | Usage |
|---|---|---|---|---|---|
| Display | `48–56px` | 700 | `-1.5px` (CJK: `-0.01em`) | `1.0` | Hero / exhibition title |
| Metric | `36px` | 700 | `-1px` | `1.0` | KPI / featured numerals |
| Title 1 | `28px` | 700 | `-0.5px` | `1.15` | Section headings |
| Title 2 | `20px` | 700 | `0` | `1.2` | Card titles |
| Body Large / Body | `16px` / `14px` | 400 | `0` | `1.5` (CJK: `1.7`) | Lead prose / descriptions |
| Label | `12px` | 600 | `0` | `1.3` | Controls, column headers |
| Overline | `11px` | 700 | `+2px` uppercase (CJK: `0`) | `1.3` | Architectural section tags |

## Spacing, Layout & Icons

- **Layout**: `max-width: 1280px` gallery grid (or `240px` white left sidebar with `#D32F2F` active edge + fluid main surface `padding: 32px 40px`, `gap: 24–32px`).
- **Header**: `64px` height, `#FFFFFF` background, `1px solid #E0E0E0` bottom border.
- **Padding**: `10px 20px` buttons/inputs, `24–32px` cards.
- **Corner Radius**: **`0px` everywhere.**
- **Icons**: Lucide outline (`14–24px`), `#D32F2F` active red, `#1565C0` secondary blue, `#616161` default, `#FFFFFF` on red/blue, `#212121` on yellow.
