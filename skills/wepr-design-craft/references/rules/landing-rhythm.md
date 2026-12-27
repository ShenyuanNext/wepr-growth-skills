# Landing Page & Marketing Rhythm

Apply this rule whenever designing or coding a **product homepage, launch page, waitlist, pricing page, or marketing microsite**.

A landing page has **one conversion intent** (sign up, install, book a demo, buy). Every section earns its vertical real estate by moving the visitor along that decision path. Sell the **transformation**, not a raw list of features.

---

## 1. Narrative Arc (Order Sections to Build Conviction)

Follow `Promise → Proof → Mechanism → Trust → Action` rather than dumping feature cards at random:

1. **Promise (Hero)**: compress the entire pitch into the first viewport — what changes for the visitor, why now, and the one action to take.
2. **Proof (Early Credibility)**: live product visual, before/after contrast, or muted customer logo strip right below the fold.
3. **Mechanism (How It Works / Key Capabilities)**: concrete workflows and real UI previews, not vague adjectives.
4. **Trust (Social Proof / Metrics / FAQ)**: real testimonials, verifiable numbers, or direct objection handling.
5. **Action (Closing CTA Band)**: high-contrast conversion climax with one clear headline and one button.

Write the real copy first, then fit the layout around it — words drive layout, not lorem ipsum.

---

## 2. Headline Hierarchy (Lead From the Top)

Rank hero headlines from strongest to weakest:

1. **Transformation** — *"Finally feel in control of your inbox"* (strongest)
2. **Outcome** — *"Ship cleaner UIs without fighting CSS"*
3. **Benefit** — *"Generate production layouts 10× faster"*
4. **Feature** — *"AI-powered layout engine"* (weakest — relegate to supporting copy)

---

## 3. Section Rhythm (The Highest-Value Visual Lever)

- **Alternate visual density**: never stack two heavy grids or two text-only walls back to back. Follow a dense section with an airy one, and a copy-led section with a visual showcase.
- **Alternate tonal bands**: pair light explanatory bands (features, specs, FAQ) with full-bleed dark or inverted emphasis bands (hero showcase, key stat callout, final CTA).
- **Let backgrounds separate sections**: alternate `--background` and `--surface` (or dark bands) instead of drawing horizontal `<hr>` dividers between every section.

---

## 4. Composition & Conversion Color Discipline

- **One alignment axis per section**: never mix centered headings with left-aligned subcopy in the same block. Use centered alignment for Hero, Pull Quotes, and CTA Bands; use left alignment for feature specs, multi-paragraph explanations, and FAQ lists.
- **Never center-align more than 2–3 lines**: longer copy always aligns left and caps at `~640px` (`55–75ch`).
- **One centered container width**: keep a consistent `max-width: 1080–1200px` across sections so vertical edges lock cleanly down the whole scroll.
- **CTA owns the primary color**: reserve `--primary` strictly for conversion actions and active states. Spending it on decorative badges, icons, or background blobs dilutes the button's pull.
- **One primary CTA per section**: pair a solid primary button with at most one quieter ghost/outline secondary button (`Docs`, `Watch demo`).

---

## 5. Imagery & Product Showcase Discipline

- Show **real product context** (rendered UI mockups, terminal sessions, live before/after comparisons, or outcome scenes) rather than generic abstract 3D blobs or stock handshakes.
- Keep **text and photography as clean siblings** (split columns or card media top + text body below). Whenever text must sit over photography, add a deliberate dark/toned gradient scrim (`linear-gradient(180deg, transparent, rgba(0,0,0,0.72))`) to guarantee ≥ 4.5:1 contrast.
- Always clip media inside rounded containers (`overflow: hidden`) and preserve natural aspect ratios (`object-fit: cover`).

---

## 6. Proven Section Archetypes

- **Navbar**: 3 clean zones (`Logo` | `3–5 nav links` | `1 primary CTA`), `space-between`, height `64–72px`. Keep it uncluttered.
- **Hero**: 1 display headline (`44–64px`) + 1 crisp subtitle (`16–20px`) + 1 primary CTA (+ optional quiet secondary link) + 1 dominant product visual. Every extra badge, floating pill, or ticker steals focus.
- **Logo Wall**: monochrome muted logos, uniform optical height, low contrast (proof, never focal competition).
- **Feature Grid**: 3–4 balanced items with equal-height cards or clean borderless columns (never wrap every tiny bullet in a nested box).
- **How It Works**: 3 numbered steps in a single horizontal row (`01` / short title / 1–2 line explanation).
- **Pricing**: 2–3 tiers side by side, with **exactly one** tier elevated (ink border or accent badge) as the recommended plan.
- **Closing CTA Band**: inverted dark or accent band, generous vertical padding (`80–112px`), single headline + single button.
- **Footer**: calm multi-column structure (brand summary + grouped links + legal/social), smaller muted typography.
