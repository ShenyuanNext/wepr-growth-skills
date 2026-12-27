---
name: wepr-design-craft
description: 网页与产品界面设计、实现及视觉审查。用于中文品牌官网、营销落地页、SaaS 工作台、数据看板、专题长文和知识卡片的布局、配色、中文排版与移动端适配。支持 HTML/CSS、React、Vue、Svelte 和 Tailwind。非独立插画生成。
---

涉及原型与视觉交付、图像交接、设计复用时，按需阅读 [专项操作](references/extension-workflows.md)。

# WEPR Design Craft

## 中文项目执行约定（优先于下方示例）

先判断交付物。只要求审查时，按「页面位置 → 用户遇到的问题 → 修改建议 → 如何复测」反馈，不改源码。要求实现时沿用项目技术栈，交付可预览页面或组件。已有品牌规范优先，不强套预设。

- 官网与获客页：首屏说清服务对象、解决的问题和下一步。用有出处的案例解释效果，再说明服务步骤、交付范围和咨询入口。没有案例时展示交付样例，不编造客户背书。新建发布页可选 editorial-orange-light。
- SEO/GEO 看板：先定义时间窗、平台、样本数和分母。例如 20 次有效回答有 8 次提及、3 次引用，分别显示 40% 与 15%，不要相加。分母为零显示“暂无样本”。真实记录不足六条时按原数展示；仅在原型中使用明确标注的模拟数据。可选 dashboard-analytics-dark。
- 中文专题与知识卡片：先排标题、摘要、论据和来源，再按目标尺寸检查断行。古籍版式选 banxin-rule，矿彩暗色选 mingsha-mineral-dark。保留品牌名和必要专业缩写，不擅改指定原文。

实现后在条件允许时用 390px 和 1440px 视口检查横向溢出、文字截断、焦点可见性和主按钮去向。宽表允许容器内横滚，不让整页横滚。检查表单时不实际提交客户信息。区分已实测与仅静态检查的项目。

Apply structural rules before styling. Use the existing project stack; no additional design software is required.

Generic color tips ("use 60-30-10", "mute your colors") do not eliminate the AI-generated look on their own. AI UIs look cheap because of **structural habits**: wrapping every group in a bordered white box, stacking identical surface colors, giving every button equal visual weight, ignoring CJK line-height/tracking physics, and shipping empty chart boxes or 3-row stub tables. This skill fixes the structure first, then locks in a cohesive visual grammar.

---

## Workflow (Follow in Order)

### 1. Classify the Task Before Reading References

Identify three things from the user request:
1. **Surface genre**:
   - Marketing / homepage / launch / pricing → **Landing**
   - Workspace / SaaS / CRM / settings / interactive tool → **Product UI**
   - Analytics / admin / monitoring / data tables → **Dashboard**
   - Editorial essay / monograph / portrait knowledge cards / presentation deck → **Editorial / Cards**
2. **Script / Language**:
   - Contains Chinese, Japanese, or Korean copy → **CJK active** (must load `cjk-typography.md`).
3. **Visual direction**:
   - Check if the user already specified a brand palette or existing design system. If an existing codebase defines brand tokens, respect them and apply only the structural rules (`references/rules/`).
   - Otherwise, select **exactly one** preset from `references/styles/INDEX.md`.

---

### 2. Progressive Loading (Read Only What Applies)

Never load all reference files at once. Load only the exact subset needed for this task:

1. **Always read**:
   - `references/rules/core-craft.md` (anti-boxing, surface stepping, 4-step text hierarchy, 8px spacing grid, responsive discipline)
2. **Read 1 genre rule** (skip if purely visual re-theming):
   - Landing / marketing page → `references/rules/landing-rhythm.md`
   - SaaS / web app / workspace / forms → `references/rules/product-ui.md`
   - Dashboard / admin / data table → `references/rules/dashboard-anatomy.md` (and `product-ui.md` for complex apps)
3. **Read if CJK text is present**:
   - `references/rules/cjk-typography.md` (size-banded line-height, zero negative tracking `<48px`, ≤30-char measure, punctuation taboo, zero half-translated UI)
4. **Read style selection** (when designing greenfield or restyling):
   - First inspect `references/styles/INDEX.md` to pick **one** matching preset.
   - Then read **only that single** `references/styles/<preset>.md` file and obey its tokens, font stack, corner radius law, and anti-patterns verbatim.

---

### 3. Commit to the Design Contract Before Coding

Before writing HTML/JSX/CSS, explicitly establish (internally or in a brief note):
- **Active preset** (or existing project token system) + `:root` semantic CSS custom properties (`--bg-page`, `--surface-card`, `--text-primary`, `--text-secondary`, `--text-muted`, `--accent-*`).
- **Font pairing**: include real web-safe or Google Fonts imports, with **Latin/mono declared before CJK** in mixed font stacks so numerals stay sharp and tabular.
- **Radius & border law**: honor the chosen preset strictly (e.g., `0px` everywhere for `japanese-swiss-light`, `bauhaus-geometric-light`, `brutalist-luxury-dark`, `banxin-rule`; zero borders everywhere for `butter-serif-light`; `8px` ceiling for `broadsheet-lime-light`).
- **One density mode** (`Compact`, `Medium`, or `Airy`) and **one primary action per section**.

---

### 4. Pre-Delivery Anti-Slop Audit

Verify every single item before presenting or saving the final UI:

- [ ] **No card-wrapping everything**: structural wrappers (page shell, section rows, headers) are transparent — cards exist only for genuine grouped content or records.
- [ ] **Clear surface stepping**: no two adjacent nested containers share the exact same background fill without a defined hairline boundary.
- [ ] **Text ladder active**: headings, body copy, and captions use visibly distinct lightness/opacity tiers; all body text meets ≥ 4.5:1 contrast (and chips/badges pass against *their own fill*).
- [ ] **One primary CTA per section**: secondary actions step down cleanly to Secondary / Outline / Ghost; Destructive sits right of Cancel.
- [ ] **Real, complete data**: dashboards ship real proportional SVG/CSS charts (never blank gray placeholders) and ≥ 6 varied table rows with right-aligned tabular numerals (`font-variant-numeric: tabular-nums`); data panels consider empty/loading states.
- [ ] **CJK integrity** (when applicable): 100% translated UI strings (no `"Deliver to · 上海"` leaks), body `line-height: 1.7–1.8`, zero negative `letter-spacing` under `48px`, zero synthetic `font-style: italic` on Han characters, line measure ≤ 30–35 Han chars.
- [ ] **Preset anti-patterns honored**: zero drift into generic purple/blue Tailwind gradients, zero mixed style grammars, and every "Strictly Avoid" rule in the chosen preset file is intact.
- [ ] **Responsive sanity**: single padding owner on outer content columns so edges align vertically; multi-column tables and sidebars degrade cleanly below `768px`.

---

## Reference Map

```text
references/
├── rules/
│   ├── core-craft.md          # Always load: anti-boxing, token ladder, spacing, typography
│   ├── product-ui.md          # SaaS / web apps: 8 laws, 5-level buttons, 5 data states
│   ├── landing-rhythm.md      # Marketing sites: narrative arc, band rhythm, CTA discipline
│   ├── dashboard-anatomy.md   # Analytics/admin: sidebar sink, KPI strip, charts, tables
│   └── cjk-typography.md      # CJK UIs: size-banded line-height, tracking,避头尾, zero mixed-lang
└── styles/
    ├── INDEX.md               # Selection matrix across all 10 curated presets
    ├── butter-serif-light.md
    ├── broadsheet-lime-light.md
    ├── editorial-orange-light.md
    ├── japanese-swiss-light.md
    ├── zen-paper-light.md
    ├── bauhaus-geometric-light.md
    ├── brutalist-luxury-dark.md
    ├── dashboard-analytics-dark.md
    ├── banxin-rule.md
    └── mingsha-mineral-dark.md
```
