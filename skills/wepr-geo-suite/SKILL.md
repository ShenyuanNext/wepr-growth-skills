---
name: wepr-geo-suite
description: 作为 WEPR GEO 项目的统一入口，负责组合调研、AI 搜索意图挖掘、全景诊断、知识资产、页面与内容生产、平台采样、效果监测、归因、实施路线图、GEOFlow 操作和客户交付。适用于跨多个工作模块、平台、季度或交付物的项目，也适用于暂时无法判断应调用哪个专项技能的情况。
---

涉及综合审计、审计优先级、品牌提及、段落诊断、竞品对照、内容修订、抓取检查、站点摘要、平台适配、方案、机会筛查、审计报告、报告导出、结构化数据、技术检查时，按需阅读 [专项操作](references/extension-workflows.md)。

# WEPR GEO Suite

Turn a GEO objective into an evidence-led delivery chain. Route focused requests directly; orchestrate only the skills required for a multi-stage project.

## Start with scope

1. Record the brand, business goal, audience, market, platforms, period, budget, conversion action, available evidence, and required files.
2. Separate public evidence, user-provided evidence, platform samples, assumptions, and unavailable data.
3. Never represent synthetic prompts, inferred competitors, or generated examples as real platform data.
4. Define success with observable indicators. Do not promise ranking, citations, recommendations, leads, or revenue.

Read [references/routing-and-delivery.md](references/routing-and-delivery.md) for the skill map, stage gates, and standard project combinations.

## Route the work

关键词实采：百度联想与相关搜索用 `wepr-baidu-keyword-research`，小红书下拉拓词用 `wepr-xiaohongshu-keyword-research`，抖音用 `wepr-douyin-keyword-research`。分平台保存截图与原始词；意图评分不是搜索量，也不是 AI 引用率。

- Baseline and opportunity map: `$wepr-geo-panorama-audit`.
- Natural-language query expansion and prompt library: `$wepr-geo-intent-miner`.
- Douyin search-box suggestions as a separate cross-platform demand signal: `$wepr-douyin-keyword-research`. Do not treat suggestions as AI answers or search-volume data.
- Brand facts and reusable evidence: `$wepr-geo-knowledge-base-builder`; use `$wepr-geo-brand-graph` when entity relationships are central.
- Existing-page diagnosis: `$wepr-geo-page-audit`; new page structure: `$wepr-geo-page-blueprint`.
- Content: `$wepr-geo-title-optimizer`, `$wepr-geo-explainer-builder`, `$wepr-geo-comparison-builder`, `$wepr-geo-ranking-article-builder`, or `$wepr-geo-content-refiner` according to format.
- Platform evidence collection: `$wepr-deepseek-crawler`, `$wepr-doubao-crawler`, or `$wepr-chatgpt-crawler`. Respect login, rate, CAPTCHA, privacy, and platform boundaries.
- Monitoring and attribution: `$wepr-geo-effect-monitor` for answer/citation signals; `$wepr-geo-tracking` for downstream conversion attribution.
- Citation research, offline reports, Chinese Web/App source differences, and evidence-led experiment design: `$wepr-geo-citation-lab`. Historical datasets inform hypotheses, not the client's current baseline.
- 30/60/90-day implementation: `$wepr-geo-execution-roadmap`.
- GEOFlow product development, system operations, frontend themes, channel sites, legacy migration, and client implementation: `$wepr-geoflow`.
- Broader WEPR channel strategy, GEO/SEO integration, and commercial growth planning: `$plan-organic-growth`; live GEOrank operations: `$operate-georank-workbench`.
- Proposal or report presentation: `$wepr-presentation-workbench`; it selects editable PPTX or single-file interactive HTML according to the delivery requirement.

## Orchestrate multi-stage projects

Default sequence:

1. Establish evidence and measurement boundaries.
2. Build a baseline and intent universe.
3. Create the fact base and entity model.
4. Prioritize pages and content by business value, evidence readiness, and platform fit.
5. Produce or revise assets with source-bound claims.
6. Sample target platforms under a documented protocol.
7. Track answer quality, citations, conversions, and confounders.
8. Convert findings into a 30/60/90-day roadmap and quarterly review.

Skip stages only when the user already provides an equivalent, current artifact. Preserve handoff fields between skills: entity IDs, source IDs, prompt IDs, page IDs, platform, sample mode, date, confidence, owner, status, and acceptance criteria.

## Delivery contract

For a client-facing project, return:

- executive summary and decision boundaries;
- source ledger and data-access statement;
- intent and platform scope;
- prioritized workstreams, owners, timeline, and dependencies;
- deliverables and acceptance tests;
- measurement baseline, sampling protocol, and attribution limits;
- risks, approvals, and unresolved inputs;
- file links for every generated artifact.

Use one canonical content structure for Markdown, HTML, Word, PDF, slides, and spreadsheets. Verify formulas, links, citations, file validity, layout overflow, and consistency before delivery.

## Quality gates

- Keep brand facts traceable to sources and dates.
- Label fact, inference, estimate, synthetic example, and real sample distinctly.
- Use natural user questions, not mechanical suffix lists.
- Compare competitors on the same dimensions and preserve legitimate strengths.
- Treat platform metrics as repeated-sample estimates, not ground truth.
- Keep platform collection low-frequency, visible, authorized, and auditable.
- Require explicit approval before live publication, destructive operations, bulk synchronization, secret access, or production activation.
- Preserve applicable legal notices when redistributing packaged skills.
