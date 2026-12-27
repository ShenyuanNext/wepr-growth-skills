---
name: banxin-rule
tags: [cjk-type, light-mode, classical, editorial, serif, dual-font, warm-tones, red-accent, sharp-corners, flat, austere, refined]
surface: cjk-editorial-and-slides
---

# Banxin Rule (版心界行)

## Style Scope

This guide is self-contained and engineered for **Chinese-native editorial layouts, cultural monographs, long-form essays, and presentation decks** where Chinese typography itself is the protagonist — never a translated footnote inside a Western template. Keep structural layout wrappers invisible by default (no fills, borders, `border-radius`, or shadows unless intentionally a `界行` rule, quote block, zebra table row, or dark `函套` bookend section). Hierarchy comes from **head/foot margin asymmetry, vertical rules, and deliberate size contrast** — never from boxed cards.

## Ready-to-Use CSS Tokens

```css
:root {
  --bg-xuan: #F3F0E9;
  --bg-xuan-deep: #E5E1D7;
  --bg-case-ink: #1E1813;
  --bg-case-ink-low: #130E0A;

  --text-ink: #2A241F;
  --text-ink-soft: #5F5A55;
  --text-ink-faint: #807A76;      /* Legal at >=24px (slide) or >=16px bold/large note only */
  --text-on-case: #F0ECE7;
  --text-on-case-dim: #B4B0AA;

  --rule-jie: #D0CBC5;            /* Non-text structural 1px rule only */
  --accent-cinnabar: #AA4331;     /* Sole accent: folio mark + at most 1 emphasis per view */
  --accent-cinnabar-wash: #F9D7CE;/* Pale ground carrying dark #2A241F ink (11.41:1) */

  --radius-all: 0px;

  /* Always put Latin/mono BEFORE the Chinese font so digits & Latin stay crisp */
  --font-display: "Source Serif 4", "Source Han Serif SC", "Noto Serif SC", "Songti SC", serif;
  --font-body: "Inter", "LXGW WenKai", "Noto Sans SC", "PingFang SC", sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;
}
```

## Style Summary

Anchored on the **page geometry of a woodblock-printed Chinese book**: **版心 (banxin)** — the type area bounded by head and foot margins; **界行 (jiehang)** — thin vertical rules separating columns; **天头 / 地脚** — a head margin noticeably taller than the foot margin; **鱼尾 (fishtail)** — the minimalist geometric folio mark at the foot; and **函套 (case ink)** — the deep dark protective slipcase bookending the opening and closing.

What is anchored is **pure page geometry, never ornament**. There is **no brush stroke, no ink wash, no seal stamp, and no cloud pattern** anywhere in this style.

Three calibrated decisions carry the entire aesthetic:
1. **Warm ink (`#2A241F`, OKLCH L0.265 C0.012 H60), never pure `#000000`**: warm xuan paper (`#F3F0E9`) reflects warm light; pure black floats artificially above it, and cold grey turns subtly green against it within one step.
2. **Asymmetric head > foot margin (`~1.35 : 1`)**: breaks the symmetric "everything centered, all four margins equal" AI template fingerprint while giving head-notes (`注疏`) a structural home.
3. **Cinnabar (`#AA4331`) rationed strictly to the folio mark and at most one highlight per view**: the instant red spreads across large fills or headers, a timeless book leaf collapses into a festival poster.

### Key Aesthetics

- **Two grounds as bookends**: dark `函套` (`#1E1813`) strictly for hero/cover, table-of-contents, and closing band; warm xuan paper (`#F3F0E9`) for all interior reading sections (never alternate light/dark randomly mid-document).
- **`界行` vertical rules as structure**: `1px` full-height `#D0CBC5` rules span the full column zone rather than hugging individual text blocks (a rule hugging a paragraph is just a disguised card border).
- **Warm neutral ramp only (H60–H88)**: zero cold blue-greys anywhere.
- **Head-note (`天头批注`) as a third text layer**: `Title / Body / 注疏` — quiet margin commentary living in the upper band.
- **Zero radius, zero shadow, zero gradient**: a printed leaf has none of the three.
- **Two rule weights only**: `1px` `界行` and `2px` divider — nothing thicker.
- **Latin/mono first in font stacks**: so numerals and Latin terms never fall back to wide, uneven CJK digits.

## Color System & Verified Contrast

| Token | Value | Contrast / Rule | Usage |
|---|---|---|---|
| Xuan White | `#F3F0E9` | Root paper ground | Interior reading sections — never used as a card on white |
| Xuan Deep | `#E5E1D7` | `11.73:1` under Ink | Quote blocks and table zebra rows |
| Case Ink / Deep | `#1E1813` / `#130E0A` | Bookend dark ground | Opening cover / contents / closing band (`函套`) |
| Ink Text | `#2A241F` | `13.46:1` on Xuan | Headings and body copy |
| Ink Soft | `#5F5A55` | `5.99:1` on Xuan | Secondary copy, side notes, table citations |
| Ink Faint | `#807A76` | `3.72:1` on Xuan | Head-notes and folio numbers (**large text only — never body copy**) |
| Xuan on Case / Dim | `#F0ECE7` / `#B4B0AA` | `14.94:1` / `8.14:1` | Primary and secondary ink on Case Ink dark bookends |
| Jie Rule | `#D0CBC5` | Non-text rule only | Full-height `1px` vertical/horizontal `界行` lines |
| Cinnabar Folio | `#AA4331` | `5.19:1` on Xuan | Sole accent: geometric fishtail mark, folio number, single short rule (`96×2px`) |
| Cinnabar Wash | `#F9D7CE` | `11.41:1` under Ink | Pale wash behind one emphasized lead sentence (never swap roles with `#AA4331`) |

## Typography & Dual-Surface Scale

Use **at most two Chinese families** (`宋体/明体` for display + `楷体` or `黑体` for body). Never set `font-style: italic` on Han characters — Chinese has no italic, and synthetic skew deforms strokes. Emphasize via weight (`600`), a `Cinnabar Wash` highlight, or a deliberate face shift.

| Role | Slide / 1920×1080 Deck | Web / Editorial Article | Line Height | Usage |
|---|---|---|---|---|
| Cover / Hero Title | `96px` (≤2 lines) | `44–56px` | `1.08–1.15` | Opening cover (`函套` ground) |
| Closing Statement | `64px` | `34–40px` | `1.15` | Closing band |
| Section / Page Title | `56px` | `28–34px` | `1.22` | Interior chapter headings |
| Subheading / TOC | `40px` | `20–24px` | `1.3` | Contents entries, sub-sections |
| Quote Block | `36px` | `20–22px` | `1.8` | `Xuan Deep` bracketed pull quote (≤4 lines) |
| Body Copy | `32px` | `16–18px` | **`1.75`** | Main reading prose (**≤30–35 Han chars per line**) |
| Marginalia / Side Note | `26px` | `13–14px` | `1.6` | `天头批注`, right-column `注疏`, table source |
| Folio Numeral | `24px` mono | `12–13px` mono | `1.2` | Foot folio mark below geometric fishtail |

*Note:* Keep `宋体/楷体` display titles crisp — above giant display sizes on low-DPI screens, clean heavy `Noto Sans SC` prevents hairline stroke shimmer. Always follow `../rules/cjk-typography.md` (zero negative tracking below `48px`, strict line-start/line-end punctuation taboo).

## Signature Structural Motifs

1. **`界行` (`1px solid #D0CBC5`)**: spans the full vertical height of the content zone with `24–32px` horizontal text clearance on each side. Narrow the main Chinese body column to `~60–65%` width (`8/12` columns) and pair it with a `3/12` marginalia note column across the `界行` rule — the rule is *why* the narrowed readable measure feels architecturally grounded instead of floating in empty space.
2. **Parallel Reading Split (`其说` / `我见`)**: two equal columns split by one full-height `1px` `界行` rule; highlight the opening thesis sentence of the right column on `Cinnabar Wash (#F9D7CE)`.
3. **Geometric Fishtail Folio (`鱼尾`)**: centered in the footer — two minimalist `8px` isosceles triangles pointing tip-to-tip with a `4px` gap in `#AA4331` (pure SVG geometry — never draw literal fish), with the monospace page/chapter number centered `12px` below.
4. **Tables**: `2px solid #2A241F` under the header, `1px solid #D0CBC5` between body rows (**no rule under the final row**), optional zebra fill in `#E5E1D7`, zero border-radius.

## Strictly Avoid (Anti-Patterns)

- **No ink wash, brushwork, dry-brush textures, red seal stamps, cloud motifs, key-fret borders, or decorative vertical clichés** — the identity is structural book geometry, not a tourist template.
- **No `border-radius`, no drop shadows, no gradients** anywhere.
- **No card boxes wrapping body copy on xuan paper** — the paper itself is the container.
- **No cinnabar as a large header bar, button wall, or multi-bar chart palette.**
- **No cold greys (`#64748B`, `#9CA3AF`)** mixed into the warm H60 paper palette.
- **No symmetric equal top/bottom margins** — preserve the taller `天头` (head) over `地脚` (foot) proportion.
