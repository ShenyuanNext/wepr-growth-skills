---
name: zen-paper-light
tags: [zen, minimal, light-mode, quiet, paper, serif, japanese, editorial, studio]
surface: web-editorial
---

# Zen Paper Light

## Style Scope

This guide is self-contained. Apply its warm washi paper palette, light-weight serif headings, universal `4px` corner subtlety, and generous negative space only when this preset is selected. Keep layout containers transparent; rely on `1px` `#E7E5E4` paper hairlines and whitespace instead of shadows.

## Ready-to-Use CSS Tokens

```css
:root {
  --bg-page: #F5F1EB;
  --surface-card: #FAF8F5;
  --surface-inset: #EEEAE3;
  --surface-ink: #292524;

  --text-primary: #292524;
  --text-secondary: #57534E;
  --text-tertiary: #A8A29E;
  --text-muted: #D6D3D1;
  --text-on-ink: #FAF8F5;

  --border-default: #E7E5E4;
  --border-subtle: #EEEAE3;
  --border-active: #78716C;
  --border-ink: #292524;

  --accent-stone: #78716C;
  --accent-stone-hover: #57534E;
  --accent-stone-soft: rgba(120, 113, 108, 0.08);
  --color-success: #4D7C0F;
  --color-warning: #A16207;
  --color-error: #991B1B;

  --radius-sm: 2px;
  --radius-default: 4px;

  --font-serif: "Noto Serif", "Noto Serif SC", Georgia, serif;
  --font-sans: "Noto Sans", "Noto Sans SC", system-ui, sans-serif;
}
```

## Style Summary

A contemplative, ultra-minimal interface inspired by handmade washi paper and the Japanese concept of **ma (间)** — negative space treated as an active compositional material rather than leftover gap. Warm parchment (`#F5F1EB`) replaces cold digital white, while a muted stone accent (`#78716C`) guides attention by whisper rather than shout.

`Noto Serif` carries headings at deliberately light weights (`400–500`) for calm calligraphic poise, paired with `Noto Sans` for crisp functional copy. A near-universal `4px` radius softens corners just enough to remove harshness without drawing attention to itself.

### Key Aesthetics

- **Paper warmth**: `#F5F1EB` ground and `#FAF8F5` card surfaces with subtle golden-stone undertones.
- **Stone-muted accent (`#78716C`)**: guidance through restraint; use `#292524` ink buttons only for the single highest-priority action.
- **Light-weight serif headings**: `Noto Serif` at `400–500` weight — avoid heavy `700` display weights that shatter the calm.
- **Generous "ma" spacing**: `48–64px` major breaks and narrow reading columns (`max-width: 960px`, prose `≤640px`).
- **Paper-flat elevation**: `1px solid #E7E5E4` borders, zero drop shadows, zero gradients.
- **Muted earth semantics**: olive green `#4D7C0F`, warm ochre `#A16207`, deep crimson `#991B1B` — never neon alerts.

## Color System

| Token | Value | Usage |
|---|---|---|
| Page Background | `#F5F1EB` | Root warm parchment canvas |
| Card Surface | `#FAF8F5` | Lighter parchment cards and elevated blocks |
| Inset Surface | `#EEEAE3` | Input backgrounds, recessed panels |
| Ink Surface | `#292524` | Inverted footer or focused dark callout |
| Primary / Secondary / Tertiary Text | `#292524` / `#57534E` / `#A8A29E` | Headings / body / timestamps & helper text |
| Primary Accent / Hover | `#78716C` / `#57534E` | Stone active states, quiet links, secondary CTAs |
| Ink Accent | `#292524` | Primary CTA fill (with `#FAF8F5` text) |
| Default / Subtle Border | `#E7E5E4` / `#EEEAE3` | Card edges, calm section rules |

## Typography

| Level | Size | Font | Weight | Tracking | Line Height | Usage |
|---|---|---|---|---|---|---|
| Display | `36–44px` | Noto Serif | 400 | `0` | `1.25–1.3` | Page titles, hero headings |
| Metric | `28px` | Noto Serif | 500 | `-0.5px` | `1.15` | Featured figures |
| Title 1 | `22px` | Noto Serif | 500 | `0` | `1.3` | Section headings |
| Title 2 | `17px` | Noto Serif | 500 | `0` | `1.35` | Card titles, subsections |
| Body Large | `16px` | Noto Sans | 400 | `0` | `1.7` | Lead paragraphs, long-form reading |
| Body | `14px` | Noto Sans | 400 | `0` | `1.7` | Standard body text, lists |
| Label | `12px` | Noto Sans | 500 | `0` | `1.4` | Field labels, nav items |
| Overline | `10–11px` | Noto Sans | 500 | `+3px` uppercase (CJK: `0`) | `1.4` | Meditative section eyebrows |

## Spacing, Layout & Radius

- **Reading width**: centered `max-width: 960px` (optional quiet `220px` `#F5F1EB` sidebar for docs/writing workspaces).
- **Header**: `56px` height, `#F5F1EB` background, `1px solid #E7E5E4` bottom hairline.
- **Padding**: `10px 20px` buttons/inputs, `24–32px` cards, `40px 48px` workspace margins.
- **Corner Radius**: `2px` micro badges/tags; `4px` universal default across buttons, cards, inputs, and panels.
- **Icons**: Lucide outline (`1.5px` stroke), `#A8A29E` default muted, `#78716C` active, `#292524` high-emphasis.
