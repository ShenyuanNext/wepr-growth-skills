---
name: dashboard-analytics-dark
tags: [data-focused, dark-mode, dashboard, monospace, cyan-accent, sidebar, tech]
surface: web-dashboard
---

# Dashboard Analytics Dark

## Style Scope

This guide is self-contained. Apply its dark slate elevation ramp, cyan analytical accent, six-series chart palette, `6–8px` tool radius system, and IBM Plex typography only when this preset is selected. Pair directly with `../rules/dashboard-anatomy.md` for sidebar footer-sink, real charts, and strict table craft.

## Ready-to-Use CSS Tokens

```css
:root {
  --bg-page: #111827;
  --surface-card: #1F2937;
  --surface-sidebar: #111827;
  --surface-inset: #1A2332;
  --surface-row-alt: #19222F;

  --text-primary: #F9FAFB;
  --text-secondary: #9CA3AF;
  --text-tertiary: #6B7280;
  --text-muted: #4B5563;
  --text-accent: #06B6D4;

  --border-default: #293548;
  --border-subtle: #1F2937;
  --border-active: #06B6D4;
  --border-focus-ring: rgba(6, 182, 212, 0.28);

  --accent-cyan: #06B6D4;
  --accent-cyan-subtle: rgba(6, 182, 212, 0.14);
  --color-success: #10B981;
  --color-warning: #F59E0B;
  --color-error: #EF4444;

  --chart-1: #06B6D4;
  --chart-2: #8B5CF6;
  --chart-3: #F59E0B;
  --chart-4: #10B981;
  --chart-5: #F43F5E;
  --chart-6: #F97316;

  --radius-sm: 4px;
  --radius-control: 6px;
  --radius-card: 8px;
  --radius-panel: 12px;

  --font-sans: "IBM Plex Sans", "Noto Sans SC", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;
}
```

## Style Summary

A disciplined, data-dense dark analytics interface built for observability consoles, SaaS admin workspaces, and real-time monitoring tools. Instead of harsh `#000000` black, the `#111827` slate canvas steps cleanly into `#1A2332` inset wells and `#1F2937` card panels, while sharp cyan (`#06B6D4`) illuminates active filters, selected chart series, and primary interactive controls.

`IBM Plex Sans` governs navigation and explanatory copy, while `IBM Plex Mono` (`tabular-nums`) locks every KPI figure, table cell, chart tick, and timestamp into crisp vertical alignment.

### Key Aesthetics

- **Two-face IBM Plex discipline**: `IBM Plex Sans` for prose & nav; `IBM Plex Mono` for every number, metric, and timestamp.
- **Cyan analytical focal point (`#06B6D4`)**: clearly distinct from emerald (`#10B981`) up-trends and red (`#EF4444`) down-trends.
- **Calibrated 6-series chart palette**: cyan, violet, amber, emerald, rose, orange — all balanced in luminance against `#1F2937`.
- **Tool-grade `6px / 8px` radius system**: `6px` controls and inputs, `8px` cards and chart panels — structured and engineered, never fluffy.
- **Compact information density**: `240px` sidebar (`icon + label` with grouped uppercase headers) + crisp `3–4` KPI row + `2`-column charts + full-width dense data table.

## Color System

### Core Backgrounds & Borders

| Token | Value | Usage |
|---|---|---|
| Page Background / Sidebar | `#111827` | Root slate canvas and navigation rail |
| Card Surface | `#1F2937` | KPI cards, chart containers, table wrapper |
| Inset Surface | `#1A2332` | Inputs, search bars, nested wells |
| Table Row Alt | `#19222F` | Optional subtle zebra tint (use hairline OR zebra, not both) |
| Default / Active Border | `#293548` / `#06B6D4` | Subtle card edge & table rules / focused input & active series |

### Text & Semantic Tokens

| Token | Value | Usage |
|---|---|---|
| Primary / Secondary / Tertiary | `#F9FAFB` / `#9CA3AF` / `#6B7280` | Headings & KPIs / body / timestamps & axis labels |
| Primary Accent | `#06B6D4` | Primary action, active nav item, selected tab, peak bar |
| Success / Warning / Error | `#10B981` / `#F59E0B` / `#EF4444` | Positive deltas & healthy / pending / alerts & failures |

### Multi-Series Chart Ramp

1. `#06B6D4` (Cyan — primary) · 2. `#8B5CF6` (Violet) · 3. `#F59E0B` (Amber) · 4. `#10B981` (Emerald) · 5. `#F43F5E` (Rose) · 6. `#F97316` (Orange)

## Typography

| Level | Size | Font | Weight | Tracking | Line Height | Usage |
|---|---|---|---|---|---|---|
| Display KPI | `34–36px` | IBM Plex Mono | 600 | `-1px` | `1.0` | Primary hero KPI figures |
| Title 1 | `24px` | IBM Plex Sans | 600 | `-0.5px` | `1.2` | Page & major section headings |
| Title 2 | `18px` | IBM Plex Sans | 600 | `0` | `1.25` | Chart & table card titles |
| Data Large | `20px` | IBM Plex Mono | 600 | `0` | `1.2` | Secondary totals, panel summaries |
| Body | `14px` | IBM Plex Sans | 400 | `0` | `1.5` (CJK: `1.7`) | Descriptions, helper copy |
| Data Cell | `13–14px` | IBM Plex Mono | 400 | `0` | `1.4` | Table numbers, IDs, latencies |
| Label | `12px` | IBM Plex Sans | 500 | `+1px` uppercase (CJK: `0`) | `1.3` | Column headers, sidebar section headers |
| Caption | `11px` | IBM Plex Mono | 400 | `0` | `1.4` | Chart axes, timestamps |

## Spacing, Layout & Radius

- **Shell**: `240px` fixed sidebar (`justify-content: space-between`, top brand + nav groups, bottom profile footer) + fluid main column (`padding: 24px 32px`, `gap: 24px`).
- **KPI strip**: `3–4` equal-width cards (`gap: 20px`, card padding `20px`).
- **Charts row**: `2` equal columns (`gap: 24px`), real proportional SVG/flex bars or concentric SVG donuts.
- **Table**: `padding: 10px 16px` cells, `gap: 0` between rows, rounded outer container (`8px` + `overflow: hidden`).
- **Corner Radius**: `0px` rules/bars · `4px` status tags · `6px` buttons/inputs/chips · `8px` cards/tables/modals · `12px` featured summary panels.
- **Icons**: Lucide outline (`14–20px`), `#06B6D4` active, `#9CA3AF` default, `#4B5563` disabled.
