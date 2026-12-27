---
name: brutalist-luxury-dark
tags: [brutalist, luxury, dark-mode, gold-accent, monospace, high-contrast, editorial, sharp-corners]
surface: web-dark-luxury
---

# Brutalist Luxury Dark

## Style Scope

This guide is self-contained. Apply its pitch-black architectural grid, champagne-gold hairline accent, zero-radius geometry, and three-layer typography only when this preset is selected. Keep structural wrappers transparent; let crisp `#2A2A2A` / `#C9A962` borders and typographic contrast build every hierarchy level.

## Ready-to-Use CSS Tokens

```css
:root {
  --bg-page: #0A0A0A;
  --surface-card: #0D0D0D;
  --surface-sidebar: #0A0A0A;
  --surface-inset: #141414;

  --text-primary: #FFFFFF;
  --text-secondary: #8A8A8A;
  --text-tertiary: #6A6A6A;
  --text-muted: #4A4A4A;
  --text-accent: #C9A962;

  --border-default: #2A2A2A;
  --border-subtle: #1A1A1A;
  --border-accent: #C9A962;
  --border-accent-muted: rgba(201, 169, 98, 0.25);

  --accent-gold: #C9A962;
  --accent-gold-subtle: rgba(201, 169, 98, 0.16);
  --accent-gold-glow: rgba(201, 169, 98, 0.40);
  --color-error: #8B5A5A;
  --border-error: rgba(139, 90, 90, 0.25);

  --radius-all: 0px;

  --font-brand: "Playfair Display", "Noto Serif SC", Georgia, serif;
  --font-heading: "Space Grotesk", "Noto Sans SC", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", "Noto Sans SC", ui-monospace, monospace;
}
```

## Style Summary

A commanding dark interface uniting **brutalist architectural geometry** with **luxury editorial restraint**. Every corner is sharp at `0px`, forming an uncompromising grid where champagne gold (`#C9A962`) against deep obsidian (`#0A0A0A` / `#0D0D0D` / `#141414`) carries quiet opulence without gaudy gradients or glow bloat.

Three deliberate typographic layers separate identity, structure, and precision: `Playfair Display` strictly for the brand mark / signature display, `Space Grotesk` for structural headings, and `IBM Plex Mono` for all data, specifications, and technical body metadata.

### Key Aesthetics

- **Zero border-radius (`0px`) everywhere**: total geometric austerity; no soft cards or pills.
- **Champagne gold (`#C9A962`) as the sole chromatic accent**: used for active rail bars (`3px` left border), primary CTA borders/fills, focus outlines, and status markers.
- **Muted rose-umber error (`#8B5A5A`)**: harmonized to the gold-on-obsidian palette rather than jarring neon red.
- **Narrow `80px` dark icon sidebar** (for app/console mode): gold left-edge indicator on active view, no label clutter (use tooltips).
- **Three-layer typography**: classical serif brand mark + geometric sans headings + monospace precision data.
- **Surface separation by crisp borders**: `1px solid #2A2A2A` hairlines and subtle `#0A0A0A → #0D0D0D → #141414` elevation steps instead of drop shadows.

## Color System

| Token | Value | Usage |
|---|---|---|
| Page Background | `#0A0A0A` | Root obsidian canvas |
| Card Surface | `#0D0D0D` | Cards, table rows, primary panels (paired with `1px #2A2A2A` border) |
| Inset Surface | `#141414` | Nested containers, inputs, hovered rows |
| Primary / Secondary / Tertiary Text | `#FFFFFF` / `#8A8A8A` / `#6A6A6A` | Headings & KPIs / readable body (ensures AA contrast on `#0D0D0D`) / captions |
| Accent Gold | `#C9A962` | Active nav, focused inputs, primary button/accent text |
| Accent Subtle | `#C9A96228` | Hover highlight, active row wash |
| Default / Subtle Border | `#2A2A2A` / `#1A1A1A` | Structural grid lines and dividers |
| Error | `#8B5A5A` | Destructive controls and errors |

> *Contrast note:* Keep body copy on `#0A0A0A`–`#0D0D0D` at `#8A8A8A` or lighter (`≥5.7:1`) and reserve `#6A6A6A` / `#4A4A4A` strictly for large captions, inactive icons, or disabled states. On gold `#C9A962` button fills, use `#0A0A0A` dark ink text for crisp legibility.

## Typography

| Level | Size | Font | Weight | Tracking | Line Height | Usage |
|---|---|---|---|---|---|---|
| Brand / Logo | `44–48px` | Playfair Display | 700 | `-2px` (CJK: `0`) | `1.0` | Masthead / signature display |
| Display | `40px` | Space Grotesk | 600 | `-1.5px` (CJK: `0`) | `1.05` | Hero metrics & section headers |
| Title 1 | `24px` | Space Grotesk | 600 | `-1px` (CJK: `0`) | `1.15` | Section headings |
| Title 2 | `18px` | Space Grotesk | 600 | `-0.5px` (CJK: `0`) | `1.2` | Card titles |
| Body | `14px` | IBM Plex Mono (or Noto Sans SC for CJK prose) | 400 | `0` | `1.55` (CJK: `1.75`) | Technical copy, table cells |
| Label | `12px` | IBM Plex Mono | 500 | `+1.5px` uppercase (CJK: `0`) | `1.3` | Column headers, field labels |
| Caption | `11px` | IBM Plex Mono | 400 | `0` | `1.4` | Timestamps, metadata |

## Spacing, Layout & Icons

- **App shell**: optional `80px` fixed icon-only sidebar (`#0A0A0A`, `3px solid #C9A962` active left border) + fluid main column (`padding: 32px 40px`, `gap: 28–48px`).
- **Landing shell**: centered `max-width: 1200px`, hairline grid cells separated by `1px solid #2A2A2A`.
- **Padding**: `10px 16px` buttons, `8px 16px` inputs, `24–28px` cards.
- **Corner Radius**: **`0px` everywhere — no exceptions.**
- **Icons**: Lucide outline (`14–24px`), creating deliberate tension between fine organic icon strokes and sharp `0px` architectural frames; `#C9A962` active, `#6A6A6A` inactive.
