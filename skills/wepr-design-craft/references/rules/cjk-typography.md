# CJK Typography Craft (Chinese / Japanese / Korean)

Apply this rule whenever the user request or interface copy contains **Chinese, Japanese, or Korean** text.

Almost every mainstream English UI design guide breaks down on CJK screens: Latin line-heights choke Chinese paragraphs, negative tracking causes Han characters to collide, Latin-only display fonts silently fall back to ugly system fonts, and half-translated labels instantly betray AI output.

---

## 1. 100% Language Consistency (Zero Half-Translated UI)

When the interface is in Chinese, Japanese, or Korean, translate **every single UI string**: navigation tabs, buttons, search placeholders, filter chips, empty states, table headers, timestamps, and footer links.

- Never leave stray English boilerplate (`"See all"`, `"Deliver to"`, `"Order now"`, `"Get started"`) next to CJK copy. A mixed string like `"Deliver to · 上海市"` reads immediately as broken AI output.
- Brand names, product proper nouns, technical identifiers (`API`, `JSON`, `SQL`, `Pro`), and standard units (`ms`, `MB`, `%`) may remain in their original form.

---

## 2. Font Pairing & Numeric Alignment

- **CJK Headings**: declare a real CJK-capable typeface explicitly — e.g., `"Noto Sans SC"`, `"PingFang SC"`, `"Source Han Sans SC"` (or `"Noto Serif SC"` / `"Songti SC"` for editorial serif styles); `"Noto Sans JP"` for Japanese; `"Noto Sans KR"` for Korean.
- **Never assign Latin-only display fonts** (`Space Grotesk`, `Manrope`, `Syne`, `Fraunces`, `EB Garamond`) as the sole font for CJK headings without an explicit CJK companion — otherwise the browser drops straight to mismatched system fallback.
- **Digits & Latin inside CJK copy**: render numerals, metrics, timestamps, and English terms with a crisp Latin/monospace font first in the font stack (e.g., `"Inter", "Noto Sans SC", sans-serif` for body; `"IBM Plex Mono", "JetBrains Mono", monospace` + `font-variant-numeric: tabular-nums` for data). CJK font digits are often awkwardly wide and make table columns wobble.
- **Mixed-script spacing**: insert one thin/standard space between a CJK run and an adjacent Latin word or number (`支持 63 套风格档`, `响应时间 120ms`), with **no space** between a number and its unit (`120ms`, `4.5:1`, `60%`).

---

## 3. Size-Banded Line-Height (Do Not Use Latin Defaults)

CJK characters fill nearly the full square em-box and have no ascenders/descenders to create natural inter-line air. Band `line-height` strictly by **font size**:

| Font Size | CJK `line-height` | Why |
|---|---|---|
| `≥ 64px` (Hero Display) | `1.05 – 1.15` | Keeps multi-line headlines locked as one sculpted block (`1.3` tears a 96px title apart) |
| `48 – 63px` (Large Title) | `1.15 – 1.25` | Tight editorial authority without strokes colliding |
| `32 – 47px` (Section Heading) | `1.25 – 1.4` | Balanced breathing room for 1–2 line headings |
| `14 – 18px` (Body Copy) | **`1.7 – 1.8`** | **+0.2 looser than Latin (`1.5–1.6`)** — essential so dense Han paragraphs stay effortless to scan |
| `12 – 13px` (Caption / Meta) | `1.45 – 1.55` | Compact yet cleanly separated |

---

## 4. Letter-Spacing Discipline (Stop Glyph Collisions)

- **`< 48px`: ALWAYS `letter-spacing: 0`** (or subtle `+0.01em` for light-on-dark body). **Never apply negative tracking** (`-0.02em`, `tracking-tight`) to CJK text under `48px` — Han characters already occupy their full advance width, so negative tracking makes strokes crash into each other.
- **`≥ 48px` Display Titles**: slight negative tracking is allowed up to **`-0.02em`** max (e.g., at `72px`, `-1.4px` is clean; `-3px` is broken).
- **Eyebrow / Badge Labels**: uppercase Latin micro-labels look sharp with `+0.08em` tracking (`tracking-wider`), **but CJK badges/tags keep `0` tracking** (or at most `+0.04em`). Wide letter-spacing on CJK chips explodes them into disconnected floating characters.

---

## 5. Measure, Buttons & Truncation

- **Body line length**: keep CJK reading lines to **≤ 30–35 Han characters per line** (`~480–560px` at `16px`). Long full-width Chinese paragraphs cause eye tracking fatigue; narrow the measure or split into clean columns.
- **Button & pill sizing**: each CJK glyph is roughly `1em` wide (`width ≈ charCount × fontSize + horizontalPadding`). Never force Chinese labels into narrow fixed-width English buttons that cause awkward single-character wrapping (`立即` / `体` / `验`). Give buttons `white-space: nowrap` and sufficient padding.
- **Never truncate a CJK headline with `...`**: rewrite tighter copy or adjust layout proportions instead of clipping meaning mid-phrase.

---

## 6. Punctuation Taboo Rules (避头尾法则)

Respect standard CJK line-breaking typography (`line-break: strict; word-break: normal;` in CSS, and verify visually on key headlines/cards):

- **Line-start taboo (避头)**: never allow a line to begin with closing punctuation `，。、；：？！》」』）】` — tighten copy or adjust container width if it happens in a hero title or card.
- **Line-end taboo (避尾)**: never allow a line to end with an orphaned opening mark `《「『（【`.
- **Full-width punctuation**: use proper Chinese punctuation (`，。：“”《》——`) inside Chinese prose, never half-width `, . :` mixed into Chinese sentences.
