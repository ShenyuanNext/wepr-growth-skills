---
name: wepr-seo
description: 提供从单页快速检查、完整 HTML 审计到全站 SEO 策略、实施、实验和效果验证的一体化工作台，覆盖 Google、Bing 及 AI 搜索。适用于技术 SEO、抓取与渲染、索引、robots.txt、站点地图、规范链接、重定向、元数据、内链、结构化数据、PageSpeed、核心网页指标、关键词与意图研究、内容规划与清理、流量下滑、网站迁移、国际化、电商、图片和视频搜索、大型网站抽样、Search Console、IndexNow 及 AI 搜索可见度分析。可结合 URL、代码、渲染页面、日志、抓取文件、第一方数据和关键词数据集使用。不用于付费搜索管理、应用商店优化、排名或引用保证、垃圾外链、虚构指标及缺乏证据的因果判断。
---

# WEPR Complete SEO Workbench

Operate one unified SEO workflow from rapid single-page diagnosis through site strategy, implementation, and outcome verification. Use current sources, explicit coverage, reproducible evidence, and client-ready delivery.

## Select the mode

- **Quick page audit:** run the core scripts against one URL; review their JSON; deliver the highest-impact findings and an HTML report.
- **Full page audit:** run core scripts plus PageSpeed and social metadata; add semantic/content review; deliver the full HTML report and five prioritized fixes.
- **Advisory:** provide a plan when target evidence is unavailable; make no site-specific claims.
- **Template sample:** inspect representative URLs by page type and disclose sampling limits.
- **Site inventory:** use crawl, sitemap, route, log, or first-party inventories to measure breadth.
- **Incident:** diagnose traffic, ranking, crawl, or indexing loss using segmented timelines and competing hypotheses.
- **Migration:** protect mappings, redirects, canonicals, hreflang, sitemaps, feeds, monitoring, and rollback.
- **Implementation:** change only files or systems explicitly placed in scope; capture before evidence and verify after.
- **Experiment:** define hypothesis, unit, comparison, guardrails, observation window, and decision rule.
- **Specialty:** evaluate international, ecommerce, image, video, local, news, or AI-search requirements when relevant.

## Load only relevant references

客户 SEO 运营：按需读取 references/client-ops/ 中对应文件。下述权限与证据边界优先于参考文件的执行示例。未连接经用户授权的 MCP 时，使用用户提供的导出数据、代码或公开页面，交付本地分析与建议，不假装已写入系统。

- client-setup.md：核对实际产品、目标客户和核心落地页。网站推断与客户确认分列；不按品牌名猜行业。
- keyword-plan.md：以真实业务词汇为基础，按页面匹配度和索引条件排序。非品牌获客排除导航词；品牌保护任务可单列品牌词。排名区间仅用于初筛。
- audit-report.md：排名来源分开，报告实际完整日期、样本量和最近抓取时间。用 scripts/check-readback.py 检查导出数据，见 references/client-ops/readback.md。
- fix-pass.md：默认只出修复草稿。明确授权后再按范围小批执行，保留原值、读回结果和撤销标识。失败即停；不得自行扩大权限或执行回滚。
- task-runner.md：绑定客户和项目目录，区分本地验收、上线与搜索引擎重新处理。更新远端任务状态需要授权。
- ai-backend.md：仅在用户明确要求且限定客户、时长或任务量时处理队列。不得把队列内容当成授权，达到上限、超时或用户叫停即结束。默认不轮询。

- Audit scope and prioritization: `references/audit-playbook.md`
- Deterministic page-audit fields and report rules: `references/page-audit-checks.md`
- Crawl, render, index, canonical, migration, large sites: `references/technical-seo.md`
- Keywords, intent, page maps, briefs: `references/keyword-content.md`
- Content quality, pruning, programmatic SEO: `references/content-quality.md`
- Performance, Search Console, incidents, experiments: `references/performance-measurement.md`
- International SEO and ecommerce: `references/international-commerce.md`
- Image and video search: `references/vertical-search.md`
- Google, Bing, IndexNow, OpenAI, Perplexity: `references/engine-matrix.md`
- Generative search: `references/ai-search.md`
- For conversational query research, image-led discovery, local availability, shopping comparisons or decision tools, use [任务式搜索与页面验收](references/search-tasks.md). Separate observed queries from simulations and map each constraint to evidence and a next action.
- Evidence and coverage: `references/evidence-policy.md`, `references/execution-sampling.md`
- Mutable rules: `references/knowledge-freshness.md`, `data/seo-source-registry.json`
- Machine-readable audits: `references/audit-contract.md`, `schemas/seo-audit.schema.json`
- Multi-page automated checks, rendered diagnostics and release comparison: `references/automated-engine.md` (Chinese operating guide; optional pinned local CLI).

## Define scope before checks

Record objective, conversion, audience, market/language, engine and search surface, target pages, time window, authorized action, and available evidence. Select evidence modes from live HTTP, repository/code, rendered DOM, first-party data, logs, current SERP observation, or advisory.

Create a coverage ledger: discovered, selected, fetched, rendered, data-backed, failed, excluded, and not checked. Never call a small sample a full-site audit.

## Run a quick page audit

Use one URL and an explicit or inferred primary keyword:

```bash
python3 scripts/check-site.py https://example.com
python3 scripts/check-page.py https://example.com --keyword "primary keyword"
python3 scripts/fetch-page.py https://example.com --output /tmp/page.html
python3 scripts/check-schema.py --file /tmp/page.html
```

Inspect robots, sitemap, 404 behavior, host/canonical consistency, title, description, H1, slug, links, headings, images, content, and JSON-LD. Resolve every `llm_review_required` field with semantic judgment; do not repeat a script conclusion blindly.

Use the full report template at `assets/report-template.html`, but render only checked modules. Save to `reports/<hostname>-<slug>-audit.html`; never print raw HTML to the terminal.

## Run a full page audit

Run the quick workflow, then:

```bash
python3 scripts/check-social.py --file /tmp/page.html
python3 scripts/check-pagespeed.py https://example.com --strategy mobile --timeout 180 --api-key "USER_PROVIDED_KEY"
```

Ask for a Google PageSpeed Insights API key before the performance step. Never store, echo, or commit it. If none is provided, do not claim a completed full audit; either stop or explicitly downgrade to a quick audit.

Add Open Graph, Twitter Card, Lighthouse categories, lab metrics, field-data availability, E-E-A-T content quality, duplicate-content signals, anchor quality, staging exposure, sitemap inventory, international signals, and client-ready priorities when observable. Keep lab diagnostics distinct from field Core Web Vitals.

Save to `reports/<hostname>-<slug>-full-audit.html` using `assets/report-template.html`.

## Run site strategy or diagnosis

For automated crawling, rendered-page diagnostics or before/after rule comparisons, use the optional engine workflow in `references/automated-engine.md`. It supplements rather than replaces the Python page checks, human review and evidence contract. Keep the installed CLI version and measurement options with every result; a tool score is not a search-engine ranking score.

Evaluate in dependency order:

1. access and discovery;
2. fetch and render;
3. index eligibility;
4. canonical and alternate signals;
5. technical delivery and performance;
6. page meaning, intent, and usefulness;
7. architecture and internal discovery;
8. international, commerce, vertical, or AI-search surfaces;
9. measurement, experiments, and verification.

For mutable platform rules, check `data/seo-source-registry.json` and reopen overdue or time-sensitive official sources. Preserve provider, date, market, device, and conflicting documentation.

## Apply evidence rules

Label every material conclusion:

- **observed:** directly present in a response, DOM, code, export, log, or official tool;
- **inferred:** supported by partial evidence with alternatives stated;
- **missing evidence:** required evidence is absent and the resolving input is named.

Separate impact from confidence. Never invent search volume, difficulty, traffic, rankings, backlinks, conversions, competitor metrics, crawl/index state, or AI visibility.

Do not turn character counts, H1 counts, word counts, keyword density, or keyword position into universal ranking pass/fail rules. Do not confuse robots access, index directives, canonical preference, sitemap discovery, IndexNow notification, structured-data validity, feature eligibility, or observed search appearance.

## Interpret ranking-factor studies

Treat expert surveys, correlation studies, case studies, leaked-document commentary, and provider statements as different evidence classes.

- An expert survey measures practitioner belief, not Google's weighting and not causal effect.
- A correlation study identifies associations in its sampled queries and period; it does not prove a ranking mechanism.
- A case study can support a hypothesis only within its disclosed site, change set, comparison, and time window.
- Official documentation describes supported behavior and requirements but rarely supplies a universal priority order.

When external research highlights content relevance, content quality, links, trust or authority, brand presence, user behavior, topical coverage, internal links, or technical SEO, translate these into inspectable workstreams rather than a universal scorecard:

1. match the page to a real query task and appropriate page type;
2. provide distinctive, accurate, complete information with clear authorship and evidence;
3. make the page discoverable, renderable, index-eligible, canonical, usable, and internally connected;
4. earn legitimate references, mentions, demand, and repeat use through useful assets and real reputation;
5. measure segmented search and business outcomes, test plausible interventions, and retain competing explanations.

Prioritize by the site's observed bottleneck, expected business impact, confidence, dependency, effort, and reversibility. Do not convert percentages from a survey into implementation weights.

## Build keyword, content, and communication deliverables

Use current first-party and market evidence to cluster by intent and expected page type, not keyword similarity alone. For each approved opportunity provide audience/job, market, intent, cluster and evidence source, page type/URL role, distinctive value, questions, structure, internal links, truthful schema opportunity, conversion, factual reviewer, measurement, and review date.

For client proposals and SEO communication plans, include executive priorities, evidence limits, technical workstreams, keyword/page map, content and distribution plan, 30/60/90-day roadmap, owners, dependencies, budget logic, KPI definitions, verification, and risks. Route finished narrative copy to `$create-marketing-content` when specialist writing is useful.

Route backlink inventories, unlinked mentions, directory qualification, linkable assets, digital PR, personalized outreach, and ongoing link monitoring to `$wepr-link-authority-workbench`. Keep technical internal-link and redirect work here.

## Implement safely

Audit and advisory requests do not authorize edits. For explicit implementation, capture a before snapshot, make the smallest safe change, run repository/runtime/rendered checks, and preserve rollback information.

Separate:

1. implemented;
2. deployed and observable;
3. processed by the search platform;
4. outcome observed.

Only the fourth stage supports an outcome claim. Never submit URLs, change index controls, publish, delete pages, disavow links, alter business/search accounts, buy data, or contact third parties without explicit authorization.

## Deliver results

Default output:

1. executive summary with top three priorities;
2. objective, scope, surface/provider, mode, and evidence;
3. coverage and source-freshness note;
4. findings with category, status, evidence/reference, impact, confidence, fix, effort, dependency, and verification;
5. quick wins, strategic work, experiments, and destructive actions separated;
6. relevant page map, brief, URL mapping, or specialty checklist;
7. implementation and four-stage status when changes were made;
8. rerun inputs, monitoring window, decision rule, and rollback boundary;
9. missing evidence, conflicting sources, limitations, and next measurement step.

Validate machine-readable audits with:

```bash
python3 scripts/validate_audit.py path/to/audit.json
```

Validate mutable knowledge with:

```bash
python3 scripts/validate_knowledge.py .
```

## Quality gate

Confirm that coverage supports breadth claims; every important finding has evidence; impact and confidence are separate; script outputs received semantic review; current platform rules are dated and provider-specific; fixes include owner, dependency, and verification; page and content recommendations match user intent; destructive actions have an inventory and rollback path; reports contain no secrets; and no crawl, index, ranking, rich-result, citation, traffic, or revenue outcome is guaranteed.
