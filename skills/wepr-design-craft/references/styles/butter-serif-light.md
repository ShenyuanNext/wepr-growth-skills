---
name: butter-serif-light
tags: [editorial, serif, dual-font, display, light-mode, warm-tones, colorful, rounded, soft-corners, friendly]
surface: web-landing
---

# Butter Serif Light

## Style Scope

This guide is self-contained. Apply its palette, radius scale, spacing, and component treatments only when this preset is selected — do not mix tokens or borders from other presets. Treat structural layout wrappers as transparent by default (no background fill, border, `border-radius`, or `box-shadow` unless the element is intentionally a card, input, button, badge, media container, or navigation surface). Hierarchy comes from spacing, typography, and explicit filled surfaces.

## Ready-to-Use CSS Tokens

```css
:root {
  --bg-page: #FFFFEB;
  --surface-sand: #E4E4D0;
  --surface-sand-quiet: #EEEBE3;
  --surface-paper: #F5F4F0;
  --surface-paper-bright: #FFFDF9;
  --band-inverted: #1A1A1A;
  --band-teal: #034F46;

  --text-primary: #1A1A1A;
  --text-secondary: rgba(26, 26, 26, 0.70);
  --text-muted: rgba(26, 26, 26, 0.50);
  --text-soft-solid: #71716E;
  --text-on-dark: #FFFFEB;
  --wash-on-dark: rgba(255, 255, 235, 0.10);
  --wash-ink: rgba(26, 26, 26, 0.15);

  --accent-teal: #034F46;
  --accent-lilac: #F0D7FF;
  --accent-mint: #34D399;
  --accent-coral: #FF6C4C;
  --accent-amber: #FFA946;

  --font-display: "EB Garamond", "Noto Serif SC", Georgia, serif;
  --font-ui: "Figtree", "Noto Sans SC", system-ui, sans-serif;
}
```

## Style Summary

A butter-cream page with **no lines on it anywhere**. The ground is `#FFFFEB` — a warm, faintly yellow off-white, not a grey ivory — and structure comes entirely from big soft-cornered blocks of colour dropped onto it: a sand panel here, a deep-teal section there, one long near-black band in the middle of the page. There is not a single border stroke in the whole system; where another style would draw a `1px` rule, this one changes the fill.

The voice lives in one typographic move on every large headline: a roman serif phrase interrupted by an italic phrase of the same face (*"Built around **how you work**"*, *"4× faster **than typing**"*, *"Don't type, **just speak.**"*). `EB Garamond` carries the whole line at weight `400`, and the italic run is the only thing that changes. Display type runs large (`64–120px`) and tight (`-0.03em` tracking, `line-height: 0.95–1.0`) so a two-line headline reads as one sculpted block.

The two faces split cleanly by size: **EB Garamond owns everything `20px` and above; Figtree owns everything `20px` and below**. Body copy is `Figtree 16px/500` in near-black, and secondary copy uses the same ink at `70%` opacity so it stays warm against the butter-cream ground rather than turning cold grey.

### Key Aesthetics

- **Butter-cream ground**: `#FFFFEB` is the page itself — never a card fill.
- **Zero strokes**: no borders, no dividers, no hairlines; separation is fill against fill.
- **Roman interrupted by italic**: one phrase per large headline switches to `EB Garamond` italic (same face, size, and baseline). *(For CJK text, substitute weight contrast or a surface highlight rather than synthetic italic.)*
- **Clean face split at 20px**: `EB Garamond` at `≥20px`, `Figtree` at `≤20px`; neither crosses.
- **Oversized tight display**: `64–120px` at `-0.03em` tracking and `0.95–1.0` line height.
- **Ink at three opacities**: `#1A1A1A` at `100% / 70% / 50%` instead of separate cold greys.
- **Big soft corners**: `32–48px` on cards and full-bleed bands; `9999px` capsules on every button and tag.
- **Crayon accents as whole surfaces**: mint, coral, lilac, and amber appear strictly as filled blocks or pills — never as text color, outlines, or gradients.
- **One drawn line**: at most one thick organic black SVG ribbon sweeping across a section edge as the signature visual device.

## Color System

### Core Backgrounds

| Token | Value | Usage |
|---|---|---|
| Page Background | `#FFFFEB` | The whole page; sections sit directly on it |
| Sand Surface | `#E4E4D0` | Cards, feature panels, standard raised blocks |
| Sand Quiet | `#EEEBE3` | Secondary sand one step closer to the page |
| Paper Panel | `#F5F4F0` | Inset panels inside a sand card |
| Paper Bright | `#FFFDF9` | Lightest surface for a panel sitting on a coloured ground |
| Inverted Band | `#1A1A1A` | At most one full-bleed near-black section per page |
| Deep Teal Band | `#034F46` | Second full-bleed band, and primary dark pill surface |

### Text Colors

| Token | Value | Usage |
|---|---|---|
| Ink | `#1A1A1A` | Headlines, body copy, everything primary |
| Ink 70% | `#1A1A1AB3` | Secondary copy, descriptions, captions |
| Ink 50% | `#1A1A1A80` | Uppercase eyebrows, metadata, disabled labels |
| Ink Soft | `#71716E` | Rare label requiring a solid grey instead of alpha |
| On Dark | `#FFFFEB` | All text on the inverted band, teal band, and dark pills |
| On Dark Soft | `#FFFFEB1A` | Whisper-level wash on dark for a resting surface |

### Borders & Washes

There are **no borders** on cards, inputs, or dividers. Use low-alpha fills for subtle interactive state separation:
- `Ink Wash`: `#1A1A1A26` (pressed/selected state on light)
- `Sand Wash`: `#E4E4D01A` (resting row inside a coloured section)

### Accent Colors

| Token | Value | Usage |
|---|---|---|
| Teal | `#034F46` | Section ground, primary dark pill, tile surfaces |
| Lilac | `#F0D7FF` | Primary CTA pill (paired with `#1A1A1A` ink text) |
| Mint | `#34D399` | One stat or status block per page |
| Coral | `#FF6C4C` | One emphasis block, opposite the mint one |
| Amber | `#FFA946` | Third and last crayon, for a single highlight tile |

**Accent law**: crayon colours are surfaces, never ink or outlines. Use at most **three of the four** on a page, **each exactly once**. Gradients are permitted **only** as photo scrims (`linear-gradient(180deg, transparent, rgba(0,0,0,0.7))`), never on buttons, cards, or backgrounds.

## Typography

| Level | Size | Font | Weight | Tracking | Line Height | Usage |
|---|---|---|---|---|---|---|
| Display XL | `120px` | EB Garamond | 400 | `-0.03em` | `0.95` | Closing statement (one line, once) |
| Display L | `96px` | EB Garamond | 400 | `-0.03em` | `0.95–1.0` | Hero headline |
| Display | `75px` | EB Garamond | 400 | `-0.03em` | `1.0` | Full-bleed band openers |
| Title 1 | `64px` | EB Garamond | 400 | `-0.03em` | `1.0` | Major section headlines |
| Title 2 | `48px` | EB Garamond | 400 | `-0.03em` | `1.0` | Big stat values, sub-headlines |
| Title 3 | `32px` | EB Garamond | 400 | `-0.03em` | `1.05` | Card titles, feature headings, pull quotes |
| Lead | `20px` | Figtree | 500 | `0` | `1.3` | Hero sub-copy, section intros |
| Body | `16px` | Figtree | 500 | `0` | `1.45` | Default body copy (CJK: `1.7`) |
| Label | `14px` | Figtree | 500 | `0` | `1.3` | Navigation, buttons, list rows, footer links |
| Eyebrow | `14px` | Figtree | 500 | `+0.08em` | `1.2` | Uppercase section labels at Ink 50% |
| Caption | `13px` | Figtree | 500 | `0` | `1.3` | Metadata, units, footnotes |

- Never bold `EB Garamond` above `400`; scale carries the authority.
- Put the single italic emphasis phrase on the **promise**, not a plain noun, and only at `≥64px`.

## Spacing & Layout Pattern

- **Content container**: centered `max-width: 1240px`.
- **Gap scale**: `8px` (icon+label in pill), `16px` (card internals), `24px` (headline to sub-copy), `32px` (card grid), `48px` (section header to content), `80px` (sub-blocks), `120–160px` (major page sections).
- **Padding scale**: `10px 20px` (pills/buttons), `12px 24px` (tags), `24px` (inset panels), `40px` (sand cards), `80px 64px` (section blocks), `120px 64px` (full-bleed bands).
- **Full-bleed bands**: at most two per page (`#1A1A1A` and `#034F46`), inset slightly with `32–48px` rounded corners so the butter-cream ground peeks around their edges.
- **Comparison block**: two side-by-side panels inside one sand card — the teal half asks, the paper half answers.

## Corner Radius & Icons

| Value | Usage | Rationale |
|---|---|---|
| `4–8px` | Inline chips, tiny inset wells | Smallest elements stay crisp |
| `12–16px` | Nested cards inside a panel, image masks | One step tighter than their parent container |
| `32px` | Sand cards, section blocks | Signature container softness |
| `48px` | Full-bleed bands | Large surfaces need large corners to read soft |
| `9999px` | Every button, pill, tag, avatar | Every interactive control is a capsule — never an `8px` rectangle |

- **Icons**: Lucide outline (`2px` stroke, rounded caps), used sparingly (`14–20px`) — let typography and colour blocks lead rather than icon grids.
