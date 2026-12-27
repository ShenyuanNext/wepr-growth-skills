---
name: japanese-swiss-light
tags: [swiss, minimal, zen, geometric, monospace, icon-sidebar, red-accent, data-focused]
surface: web-app
---

# Japanese Swiss Light

## Style Scope

This guide is self-contained. Apply its zero-radius grid, narrow black icon rail, single Swiss red focal accent, and monospace data layer only when this preset is selected. Keep layout wrappers transparent; cards use `1px` `#E8E8E8` hairlines with zero drop shadows.

## Ready-to-Use CSS Tokens

```css
:root {
  --bg-page: #FAFAFA;
  --surface-card: #FFFFFF;
  --surface-sidebar: #0D0D0D;
  --surface-inset: #F5F5F5;

  --text-primary: #0D0D0D;
  --text-secondary: #7A7A7A;
  --text-tertiary: #B0B0B0;
  --text-muted: #D0D0D0;
  --text-on-sidebar: #FFFFFF;

  --border-default: #E8E8E8;
  --border-subtle: #F0F0F0;
  --border-sidebar: #2A2A2A;

  --accent-red: #DC2626;
  --accent-red-soft: rgba(220, 38, 38, 0.06);
  --accent-red-glow: rgba(220, 38, 38, 0.40);
  --color-success: #22C55E;
  --color-success-soft: rgba(34, 197, 94, 0.12);

  --radius-all: 0px;

  --font-ui: "Sora", "Noto Sans SC", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;
}
```

## Style Summary

A precision light workspace fusing **Swiss International Typographic Style** with **Japanese spatial restraint**. A warm off-white `#FAFAFA` canvas gives calm paper-like breathing room while a narrow `64px` solid-black icon rail creates an unmistakable architectural anchor on the left. One bold Swiss red (`#DC2626`) marks active states, live status dots, and primary actions — nothing decorative.

`Sora` headlines run compressed (`-1px` to `-2px` tracking in Latin) for dense editorial authority, paired with `IBM Plex Mono` for every metric, timestamp, table datum, and chart axis.

### Key Aesthetics

- **All corners `0px`**: zero border-radius on every card, button, input, and badge.
- **Japanese whitespace**: generous section gaps (`28–48px`) and outer padding (`32px 40px`) soften the rigid geometry.
- **Single red focal point (`#DC2626`)**: reserved strictly for active indicators, live status, and the primary CTA.
- **`64px` solid-black icon sidebar**: vertical rail (`#0D0D0D`) with crisp white active icons (`#FFFFFF`), muted `#6A6A6A` inactive icons, and accessible tooltips on hover/focus.
- **Hairline-only elevation**: `1px solid #E8E8E8` card borders, zero drop shadows.
- **Monospace data layer**: `IBM Plex Mono` (`tabular-nums`) for every numerical readout.

## Color System

| Token | Value | Usage |
|---|---|---|
| Page Background | `#FAFAFA` | Root canvas (warm off-white) |
| Card Surface | `#FFFFFF` | Cards and data containers with `1px #E8E8E8` stroke |
| Sidebar Surface | `#0D0D0D` | `64px` solid black vertical icon rail |
| Inset Surface | `#F5F5F5` | Inputs, search bars, code wells |
| Primary / Secondary / Tertiary Text | `#0D0D0D` / `#7A7A7A` / `#B0B0B0` | Headings & values / body / captions |
| Primary Accent | `#DC2626` | Primary button, active indicator, live status dot |
| Accent Light | `#DC262610` | Whisper red tint for active state surfaces |
| Success | `#22C55E` | Positive trend deltas only |

## Typography

| Level | Size | Font | Weight | Tracking | Line Height | Usage |
|---|---|---|---|---|---|---|
| Display | `40px` | Sora | 600 | `-2px` (CJK: `0`) | `1.0` | Page hero / top header |
| Metric | `36px` | IBM Plex Mono | 600 | `0` | `1.0` | Primary KPI figures |
| Title 1 | `24px` | Sora | 600 | `-1px` (CJK: `0`) | `1.15` | Section headings |
| Title 2 | `18px` | Sora | 600 | `-0.5px` (CJK: `0`) | `1.2` | Card titles |
| Body | `14px` | Sora | 400 | `0` | `1.5` (CJK: `1.7`) | Descriptions, body text |
| Data | `13px` | IBM Plex Mono | 400 | `0` | `1.4` | Table values, numeric cells |
| Label | `12px` | Sora | 500 | `+1.5px` uppercase (CJK: `0`) | `1.3` | Column headers, field labels |
| Caption | `11px` | IBM Plex Mono | 400 | `0` | `1.4` | Timestamps, chart axis ticks |

## Spacing, Layout & Radius

- **Shell**: `64px` fixed black left icon rail (`justify-content: space-between`, top nav group + bottom settings/avatar) + fluid main column (`padding: 32px 40px`, `gap: 28–48px`). On mobile (`<768px`), convert the rail into a compact `#0D0D0D` top bar.
- **Padding**: `10px 16px` buttons, `8px 16px` inputs, `24px` standard cards, `28px` metric cards.
- **Corner Radius**: **`0px` everywhere — no exceptions.** Softness comes from whitespace and `#FAFAFA`, never rounded corners.
- **Icons**: Lucide outline (`18–24px` in the black rail, `14–20px` in content), `#FFFFFF` active on rail, `#DC2626` active in content, `#7A7A7A` default.
