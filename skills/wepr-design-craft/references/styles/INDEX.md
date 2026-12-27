# Style Presets Index (10 Curated Presets)

Pick **exactly ONE** preset before writing any CSS or UI markup. Never mix tokens, radii, or font philosophies across presets.

Choose the closest match to the client brief. Existing brand guidelines take precedence.

---

## Quick Selection Matrix

| Preset | Mode | Accent | Radius | Typography | Best For |
|---|---|---|---|---|---|
| [`butter-serif-light`](./butter-serif-light.md) | Light (Warm Cream `#FFFFEB`) | Deep Teal `#034F46` + single-use Crayon blocks | `32–48px` blocks, full pills | EB Garamond (roman + 1 italic phrase) + Figtree | Creative AI products, voice/writing tools, consumer SaaS landing pages |
| [`broadsheet-lime-light`](./broadsheet-lime-light.md) | Light (Paper `#FFFFFF`) | Rationed Electric Lime `#A3E635` (1 per viewport) | `0–8px` max, `1px` hairlines | Geist + 1 Fraunces italic word + Inter | Editorial SaaS, pricing pages, research & AI search products |
| [`editorial-orange-light`](./editorial-orange-light.md) | Light + Inverted Dark Bands | Decisive Signal Orange `#FF5A00` | `8–24px` stepped radii | Inter + Noto Sans SC + Mono | Developer tools, hard-tech launches, product-led marketing sites |
| [`japanese-swiss-light`](./japanese-swiss-light.md) | Light (`#FAFAFA`) + Black Rail | Single Swiss Red `#DC2626` | `0px` everywhere | Sora (tight tracking) + IBM Plex Mono | Precision workspaces, design-forward dashboards, pro tools |
| [`zen-paper-light`](./zen-paper-light.md) | Light (Washi `#F5F1EB`) | Quiet Stone `#78716C` | `2–4px` subtle | Noto Serif (400–500) + Noto Sans | Personal studios, publishing, contemplative reading/writing apps |
| [`bauhaus-geometric-light`](./bauhaus-geometric-light.md) | Light (Gallery `#FAFAFA`) | Primary Triad (`#D32F2F` / `#1565C0` / `#FBC02D`) | `0px` everywhere | Work Sans (700 / 400) | Portfolios, exhibitions, creative events, architectural web apps |
| [`brutalist-luxury-dark`](./brutalist-luxury-dark.md) | Dark (`#0A0A0A`) | Architectural Gold `#C9A962` | `0px` everywhere | Playfair Display + Space Grotesk + IBM Plex Mono | Flagship launches, high-contrast luxury brands, dark editorial apps |
| [`dashboard-analytics-dark`](./dashboard-analytics-dark.md) | Dark (`#111827`) | Data Cyan `#06B6D4` + 6-series chart ramp | `6–8px` tool system | IBM Plex Sans + IBM Plex Mono | Analytics consoles, observability dashboards, data-heavy admin panels |
| [`banxin-rule`](./banxin-rule.md) | Light (Xuan `#F3F0E9`) + Case Ink (`#1E1813`) Bookends | Rationed Cinnabar `#AA4331` (folio + 1 mark) | `0px` everywhere, `1px` 界行 rules | 思源宋体 / Noto Serif SC + 霞鹜文楷 / Noto Sans SC + IBM Plex Mono | CJK long-form articles, cultural microsites, executive Chinese decks (zero cliché brushwork) |
| [`mingsha-mineral-dark`](./mingsha-mineral-dark.md) | Dark (Plaster `#21120B`) | Mineral Pigments (Cinnabar / Azurite / Malachite; max 2 per page) + `1px` Gold Foil | `0px` / `8px` / `24px` (no pills) | Newsreader / 汇文明朝体 / Noto Serif SC + Geist / Noto Sans SC | Portrait knowledge cards, editorial galleries, cultural stories, dark Chinese essays |

---

## Selection Rules

1. **Match product genre first, mood second**:
   - Analytics console or admin tool → `dashboard-analytics-dark` or `japanese-swiss-light`
   - High-conversion tech landing page → `editorial-orange-light`, `broadsheet-lime-light`, or `butter-serif-light`
   - Quiet studio, docs, or writing app → `zen-paper-light`
   - Bold portfolio or visual statement → `bauhaus-geometric-light` or `brutalist-luxury-dark`
   - CJK editorial monograph, presentation deck, or swipeable knowledge cards → `banxin-rule` or `mingsha-mineral-dark`
2. **Respect anti-patterns verbatim**: every preset works *because* of what it refuses to do (e.g., zero strokes in `butter-serif-light`, zero radius in `japanese-swiss-light` / `bauhaus-geometric-light` / `brutalist-luxury-dark` / `banxin-rule`, max 1 lime accent per viewport in `broadsheet-lime-light`, zero brushwork/seals in `banxin-rule` and `mingsha-mineral-dark`).
3. **CJK pairing**: when using a Latin preset for a Chinese/Japanese/Korean interface, pair its display/body fonts with `"Noto Sans SC"` / `"Noto Serif SC"` and apply `../rules/cjk-typography.md` (override Latin negative tracking on CJK `<48px` and keep body `line-height: 1.7–1.8`).
