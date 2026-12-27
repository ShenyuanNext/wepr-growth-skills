---
name: mingsha-mineral-dark
tags: [social-card, card-series, cjk-type, dark-mode, warm-tones, editorial, serif, display, mineral, high-contrast]
surface: cjk-cards-and-editorial
---

# Mingsha Mineral Dark (鸣沙矿彩)

## Style Scope

This guide is self-contained and crafted for **dark editorial stories, swipeable portrait knowledge cards (3:4), cultural microsites, and gallery feature pages** rooted in Chinese mineral-pigment materiality. Structural wrappers remain invisible by default; hierarchy comes from **plaster lightness steps, opaque mineral pigment blocks, and dramatic display-to-sans type contrast** — never from generic rounded UI cards or glowing dark-mode gradients.

## Ready-to-Use CSS Tokens

```css
:root {
  --bg-plaster: #21120B;
  --surface-plaster-panel: #312018;
  --surface-plaster-raised: #412E25;
  --surface-plaster-wash: #4F3E37;

  --text-shell-primary: #EFEBE2;    /* 15.27:1 on plaster */
  --text-shell-secondary: #BBB7AD;  /* 9.07:1 on plaster */
  --text-shell-muted: #8A867D;      /* 5.01:1 on plaster */
  --text-on-pigment: #EFEBE2;

  --border-plaster: #4F3E37;
  --rule-gold-foil: #D5AA55;        /* Strictly 1px corner marks & folio frames — NEVER body ink */

  /* Bright pigments: large display marks >=48px / underscores / chart bars ONLY */
  --pigment-cinnabar: #C54F3B;
  --pigment-azurite: #3577AB;
  --pigment-malachite: #479173;     /* Rarest stone: max ONCE per entire series/page */

  /* Deep pigments: opaque blocks carrying #EFEBE2 shell-white text (>=5.7:1 AA+) */
  --pigment-cinnabar-deep: #9D2E1C; /* 6.21:1 */
  --pigment-azurite-deep: #105482;  /* 6.76:1 */
  --pigment-malachite-deep: #1B674C;/* 5.71:1 */

  --font-display: "Newsreader", "Huiwen-mincho", "Noto Serif SC", "Songti SC", serif;
  --font-body: "Geist", "LXGW Neo XiHei", "Noto Sans SC", "PingFang SC", sans-serif;
  --font-data: "Geist", "IBM Plex Mono", sans-serif;
}
```

## Style Summary

A cave-wall plaster ground with stone-ground pigment laid opaquely on top of it. The root ground is `#21120B` — weathered ochre mud plaster, neither digital black nor generic brown. Above it sit surfaces stepped strictly in lightness at a constant warm hue (`#21120B → #312018 → #412E25 → #4F3E37`), paired with **opaque mineral pigments**: cinnabar red, azurite blue, malachite green, and shell white (`#EFEBE2`).

The physical relationship is **applied opaque pigment over bare plaster** — never watercolor bleed, never neon glow, never soft gradient washes.

### Key Aesthetics

- **Warm ochre plaster ramp (`#21120B → #4F3E37`)**: constant hue, stepped strictly in lightness so every panel reads as another coat of the same wall.
- **Opaque pigment, never wash**: solid color blocks read as material applied to the wall.
- **Hard pigment rationing**: **at most two mineral pigments per card/viewport, each used at most twice**. Malachite green is the rarest stone — cap it at **one appearance across the whole page or card series**.
- **Bright vs Deep pigment split**: bright tones (`#C54F3B`, `#3577AB`, `#479173`) are strictly for large display accents (`≥48px`), thick underscores, and chart bars; **deep tones (`#9D2E1C`, `#105482`, `#1B674C`) carry `#EFEBE2` text** (shell white on bright `#C54F3B` is only `3.87:1` and fails body contrast).
- **Shell white at three warm brightnesses (`#EFEBE2` / `#BBB7AD` / `#8A867D`)**: never use neutral cold grey on ochre plaster — cold grey turns muddy green immediately.
- **Gold leaf (`#D5AA55`) as `1px` rule only**: corner marks and page-number frames — **never gold text or headlines**.
- **Subtle irregular plaster flaking (optional editorial texture)**: `3–5` non-repeating off-grid SVG polygons in `#412E25` behind hero/cover margins (never overlapping text, never tiled).
- **No capsule pills**: corners are `0px` (rules/flakes), `8px` (pigment tags/marks), `16px` (controls), `24px` (plaster panels & pigment blocks) — never `9999px` UI pills.

## Color System & Verified Contrast

| Token | Value | Contrast on Ground / Role |
|---|---|---|
| Plaster Ground | `#21120B` | Root canvas — never reused as a card fill |
| Plaster Panel / Raised / Wash | `#312018` / `#412E25` / `#4F3E37` | Raised block / nested panel or flake / quiet row |
| Shell White Primary / Secondary / Muted | `#EFEBE2` / `#BBB7AD` / `#8A867D` | `15.27:1` / `9.07:1` / `5.01:1` on `#21120B` |
| Cinnabar Bright / Deep | `#C54F3B` / `#9D2E1C` | Display marks (`≥48px`) / text-bearing block (`6.21:1`) |
| Azurite Bright / Deep | `#3577AB` / `#105482` | Data bars & markers / text-bearing block (`6.76:1`) |
| Malachite Bright / Deep | `#479173` / `#1B674C` | Rare highlight (once total) / text-bearing block (`5.71:1`) |
| Gold Leaf Foil | `#D5AA55` | Strictly `1px` frame lines and corner brackets |

**Gradient rule**: at most **one** whisper-quiet radial niche glow (`radial-gradient(circle at 50% 28%, rgba(138,134,125,0.12), transparent 65%)`) on the opening cover hero only. Zero gradients on cards, pigments, or buttons.

## Typography & Dual-Surface Scale

Write the Latin font **first** in every `font-family` declaration so numerals and English terms render in crisp `Newsreader` / `Geist` (`font-variant-numeric: tabular-nums`) while Han glyphs fall through seamlessly to `汇文明朝体` / `Noto Serif SC` or `Noto Sans SC`. Never apply `font-style: italic` to CJK text.

| Level | 1080×1440 Portrait Card | Desktop Web Editorial | Font | Weight | Line Height |
|---|---|---|---|---|---|
| Display XL / Hero | `120–168px` | `52–68px` | Display Serif | 700 | `1.05–1.10` |
| Interior Display | `88px` | `38–44px` | Display Serif | 700 | `1.15` |
| Title 1 / Section | `64px` | `28–32px` | Body Sans | 700 | `1.25` |
| Title 2 / Card Title | `48px` | `20–24px` | Body Sans | 600 | `1.30` |
| Body Copy | `36–40px` (`36px` floor) | `16–18px` | Body Sans | 400 | **`1.70`** |
| Caption / Folio | `32px` (`32px` floor) | `12–13px` | Body Sans / Mono | 400 | `1.50` |

- Use **at most 4 levels** of this scale on any single card or viewport.
- Tracking: `0.02em` on CJK body on dark plaster (prevents halation bleed), `0` on titles, `-0.01em` max on giant display (`≥88px` card / `≥52px` web). Never apply `-0.05em` Latin display tracking to Han glyphs.

## Layout & Spacing Discipline

- **3:4 Portrait Card Mode (`1080×1440`)**: `96px` top / `80px` sides / `128px` bottom padding (extra bottom clearance for mobile social feed UI chrome); one headline + one focal content structure per card; bottom-right page number framed in `1px solid #D5AA55`.
- **Web Editorial / Microsite Mode**: centered `max-width: 1080px` on `#21120B`, `40–56px` internal padding on plaster panels (`#312018`, `border-radius: 24px`) and deep-pigment callout blocks (`#9D2E1C` or `#105482`), generous `72–96px` section spacing, subtle `1px solid #D5AA55` corner index tags.
- **Icons**: Lucide outline (`2px` stroke, square caps), used sparingly as list/index markers only — prefer numerals, foil rules, and pigment blocks over icon decoration.

## Strictly Avoid (Anti-Patterns)

- **No figurative motifs**: no flying apsaras, lotuses, desert dunes, camel bells, or caisson ceiling clip-art — the moment representational tropes appear, a museum pigment system collapses into a tourism poster.
- **No brushwork, ink bleed, dry-brush textures, or seal stamps**: this is opaque stone pigment on plaster, not ink painting.
- **No gold text or gold headlines**: gold is strictly a `1px` foil rule; gold headlines instantly read like a banquet menu.
- **No bright pigment (`#C54F3B`, `#3577AB`, `#479173`) as a background behind body text** — always use the paired `-deep` tone.
- **No third pigment on the same card/screen**, and **no pill-shaped (`9999px`) controls**.
