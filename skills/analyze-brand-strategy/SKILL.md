---
name: analyze-brand-strategy
description: 基于证据完整度、客户需求、品类认知、五类竞争关系和可证明的差异化，对品牌、产品、服务或企业进行分析与定位。适用于品牌分析、品牌定位、差异化、再定位、品牌年轻化、品牌或 IP 出海、渠道品牌、竞争战略、价值主张和品牌增长决策。
---

# Analyze Brand Strategy

Diagnose why a brand is chosen, trusted, remembered, and repeated. Treat famous cases as hypotheses to verify, not templates to copy.

If the request is still an undefined commercial problem rather than a brand decision, use `$wepr-business-workbench` first to define the decision, business mechanism, evidence gaps, and validation boundary.

Use `$wepr-client-discovery` when client objectives, decision ownership, scope, or acceptance remain unclear. Use `$wepr-market-signal-research` when positioning requires traceable public audience language, pains, objections, or alternatives.

## 定位报告专项

需要正式定位报告时执行以下流程；只需策略判断时使用后面的通用流程。

### Owned Job

- 为个人、课程、产品、服务或品牌生成定位报告。
- 研究五类竞争参照。
- 比较 2 至 3 套方案并推荐或降级。

### Workflow

1. 按 `references/intake-and-readiness-gate.md` 接受问答、附件或 URL，整理符合 `templates/intake-brief.schema.json` 的 `intake-brief.json`，运行 `python3 scripts/validate-intake.py intake-brief.json`。
2. 仅当校验返回 `intake_ready` 才开始检索；否则停止并使用返回的缺失项与示例，每轮追问 1 至 3 个问题。开始前回显对象、目的、范围、已收资料、自述项和待核验项。
3. 选择 `local`、`standard` 或 `deep` 研究模式。需要当前竞品、价格或市场事实时必须联网核验。
4. 读取 `references/theory-system.md`。个人 IP 或课程任务再读 `references/course-marketing-method.md`。
5. 按 `references/ai-workflow.md` 建立主张清单、竞争集合、研究计划和证据台账。
6. 按 `references/source-credibility-policy.md` 区分事实、自述、推断、假设和建议；来源必须通过权威性、主张适配、直接性、时效性、独立性和市场适配检查。
7. 按 `references/competitor-research-method.md` 研究竞争与心智位置。禁止把“未发现公开证据”写成“不存在”。
8. 按 `references/demand-and-differentiation-method.md` 分析需求、市场空位和 D6 优势，执行否决规则。
9. 通过诊断与推荐门槛后生成 2 至 3 套定位方案并压力测试，只推荐一套；不通过时只输出初步观察和补证计划。
10. 按 `references/plain-language-positioning-method.md` 生成通俗的心智快照，再进入可视化报告。
11. 先生成符合 `templates/report-data.schema.json` 的 JSON，再运行 `python3 scripts/validate-report-data.py positioning-report-data.json`。
12. 校验通过后运行 `python3 scripts/render-report.py positioning-report-data.json --out positioning-report`。
13. 运行 `python3 scripts/review-report.py positioning-report`，修复语义、图表、移动端、打印和跨格式回归；不得通过删证据或升级置信度消除警告。
14. 按 `references/report-contract.md` 核对 HTML、JSON、Markdown 的结论、指标和引用一致性。模板或图表变更再按 `references/report-review-method.md` 执行三视口与 A4 PDF 栅格化审校。

### Downgrade Rules

- 研究就绪门槛未通过：只补信息，不检索竞品、不生成方案。
- 诊断门槛未通过：只输出初步观察和补证计划。
- 无法访问外部资料且用户未提供竞品：进入本地证据模式，输出补证清单。
- 没有用户需求证据：不得宣称市场空位。
- 没有可证明优势：输出能力建设建议，不制造差异化标签。
- 涉及第一、唯一、领先或效果承诺：要求独立证据和合规审查。

### Output Contract

默认交付：

- `positioning-report.html`：离线可视化决策报告。
- `positioning-report-data.json`：唯一结构化事实源。
- `positioning-report.md`：无脚本降级版与审计记录。

先用一页心智快照说清结论，再提供需求、竞争、优势、方案、行动、风险、证据和验证计划。个人 IP 或课程增加四层一致性，课程再增加行动路径、4P 与课程机制。缺失数据展示“证据不足”，不得伪造图表或总分。

交付前 `review-report.py` 必须通过。来源时效和证据警告可保留，但必须在报告和审校结果中可见；零警告交付使用 `--strict`。

### Reference Map

- 理论：`references/theory-system.md`、`references/plain-language-positioning-method.md`、`references/course-marketing-method.md`
- 执行：`references/intake-and-readiness-gate.md`、`references/ai-workflow.md`
- 研究：`references/source-credibility-policy.md`、`references/competitor-research-method.md`
- 分析：`references/demand-and-differentiation-method.md`
- 交付：`references/report-contract.md`、`references/report-review-method.md`、`references/html-report-spec.md`、`references/metric-dictionary.md`
- 渲染资产：`assets/report-template.html`、`assets/echarts.min.js`
- 分发净化：`scripts/sanitize-package.py`（仅在重建 ZIP 后执行）

## Workflow

1. Define the decision: reposition, enter a category, reach a new generation, expand abroad, repair trust, or allocate investment.
2. Standardize the subject, objective, offer, market, target-user hypothesis, inputs, known alternatives, constraints, and unknowns. Do not start external positioning research until the minimum readiness gate is met.
3. Build an evidence ledger from customer language, product facts, behavior, channel data, research, public filings, credible media, and current market observation. Separate fact, company statement, customer evidence, observation, inference, hypothesis, and recommendation.
4. Establish the customer job, trigger, current solution, cost of inaction, decision criteria, willingness signal, market, price range, geography, language, and time horizon.
5. Map five competition roles: direct competitors, indirect alternatives, current workaround, inaction, and mental benchmark. Study the position and proof each one occupies, not only its feature list.
6. Diagnose customer value, category frame, distinctive assets, product and price architecture, distribution, experience, culture, reputation, and organizational capability.
7. Test candidate advantages across customer relevance, competitive scarcity, evidence strength, defensibility, strategic fit, and expression focus. Reject an advantage that is unimportant, common, unprovable, or detached from a choice situation.
8. Answer the positioning six questions: current position, desired position, old belief or alternative to replace, resources to enter and defend, ability to stay consistent, and alignment of expression with delivery.
9. Develop two or three materially different options. Compare target user, choice situation, category, mechanism, main alternative, proof, trade-off, execution cost, and falsification condition.
10. Recommend one direction only when demand, competition, and capability evidence support it. Otherwise label the result validate-first or insufficient-evidence and provide a proof plan.
11. Translate the chosen position into a plain-language mental snapshot plus product, content, price, channel, sales, experience, measurement, and a 30/60/90-day validation plan.
12. Mark assumptions, outdated facts, conflicting evidence, market-fit limits, and decisions that require customer research or current-source verification.

## Route by need

- Read [references/diagnostic-framework.md](references/diagnostic-framework.md) for a full brand audit.
- Read [references/evidence-positioning.md](references/evidence-positioning.md) for positioning readiness, competition roles, differentiation gates, option comparison, and recommendation states.
- Read [references/case-analysis.md](references/case-analysis.md) when studying well-known brands, youth strategy, channel brands, or international IP models.

## Deliverables

Return the relevant subset of: readiness status, research boundary, evidence ledger, one-page mental snapshot, customer task and trigger map, five-role competition set, category and current-position diagnosis, D6 advantage test, two or three positioning options, one recommended direction or downgrade state, strategic sacrifices, activation system, falsification conditions, risks, experiments, and 30/60/90-day roadmap.

## Guardrails

Do not retrofit a case to support a preferred conclusion. Do not turn an unoccupied expression into a market opportunity without demand evidence. “Not found” is not “does not exist.” Verify current revenue, market share, customer counts, prices, product availability, corporate claims, and campaign outcomes. Do not describe publicity as customer value or short-term attention as brand equity. Never use “first,” “only,” “leading,” or guaranteed outcomes without independent, market-matched evidence and compliance review.
