# 66 项扩展功能索引 / Extension map

按任务合并，不重复注册旧命令。表中列的是公开工作流，不表示原插件全部在仓库中。私有价目、账号、同步客户端、个人素材库、视频渲染及多端工具仍需自备。外部调用须明确目标、权限和费用；缺少组件时只交付本地草稿及未完成项。

|任务|公开入口|执行方法|
|---|---|---|
|AI 接入|[wepr-engineering](../skills/wepr-engineering/SKILL.md)|先读锁文件确定 Laravel 与 SDK 版本；按项目已有 provider 封装请求、结构化输出、超时和失败降级。用模拟响应测流式中断、空结果与费用上限。|
|队列管理|[wepr-engineering](../skills/wepr-engineering/SKILL.md)|核对 Redis 连接、队列名、进程数和重试间隔，保证任务超时短于重新投递时间。测试失败重试与幂等，生产重启另需授权。|
|后端审查|[wepr-engineering](../skills/wepr-engineering/SKILL.md)|从路由跟到授权、请求校验、事务和资源序列化。用未授权访问、重复提交和关联查询次数三个用例回归。|
|界面实现|[wepr-engineering](../skills/wepr-engineering/SKILL.md)|先识别版本与构建入口，沿用已有主题变量。检查动态类名是否进入产物，测试窄屏、键盘焦点和深色模式。|
|多角色协作|[wepr-team-workbench](../skills/wepr-team-workbench/SKILL.md)|拆成互不写同一文件的任务，登记依赖、责任人、验收与停机条件。只有明确授权才启动其他代理；受限时顺序完成并留差异记录。|
|人工分派|[wepr-team-workbench](../skills/wepr-team-workbench/SKILL.md)|明确谁决策、谁执行、最迟何时需要答复，给出可直接转交的任务单；确认前不发送。|
|团队资料|[wepr-team-workbench](../skills/wepr-team-workbench/SKILL.md)|区分只读拉取、待办和回写。先列目录权限和版本差异，同名冲突保留双方版本，回写后核对远端标识。|
|工作交接|[wepr-team-workbench](../skills/wepr-team-workbench/SKILL.md)|只汇总用户指定的材料，按进度、证据、阻塞、下一步编写交接草稿；预览脱敏后由用户确认目标和附件，不默认读取聊天或上传。|
|界面操作|[wepr-team-workbench](../skills/wepr-team-workbench/SKILL.md)|每次操作确认前台目标、可见控件和成功标志；付款、发送、覆盖前核对对象与授权，状态不明先读回。|
|多端安装|[wepr-skill-maintenance](../skills/wepr-skill-maintenance/SKILL.md)|逐项列出真实源目录、目标客户端与同名冲突。链接前检查源入口和循环引用；只改授权目标，回读链接解析结果。|
|安全审查|[wepr-skill-maintenance](../skills/wepr-skill-maintenance/SKILL.md)|只读检查入口、脚本和配置，记录具体文件、行号、数据方向及触发条件。区分示例、保护性否定语和实际执行；明确授权后才隔离。|
|版本维护|[wepr-skill-maintenance](../skills/wepr-skill-maintenance/SKILL.md)|记录版本、依赖和用户修改；在临时目录验证新包与样例，比较输出差异。升级失败保留原版，不自动运行第三方安装命令。|
|叙事大纲|[wepr-video-production](../skills/wepr-video-production/SKILL.md)|从受众问题倒推开场承诺、证据、演示、反例和结尾；每段分配时长和画面，不用空镜掩盖缺证。|
|抖音脚本|[wepr-video-production](../skills/wepr-video-production/SKILL.md)|授权素材先按时间码拆口播、景别和字幕；重写为原创镜头表，逐段列动作、台词、时长、拍摄资源。|
|口播润色|[wepr-video-production](../skills/wepr-video-production/SKILL.md)|朗读后切分长句，标出重音与停顿。回查数字、限定条件及说话人，保留原意。|
|演讲训练|[wepr-video-production](../skills/wepr-video-production/SKILL.md)|记录实读时长、卡顿位置和听众复述偏差。一次只修节奏或论据之一，再录同段比较。|
|留存审查|[wepr-video-production](../skills/wepr-video-production/SKILL.md)|核对封面承诺在第几秒兑现，按首段流失和完播分开提出实验；无数据时只写假设。|
|标题与开场|[wepr-video-production](../skills/wepr-video-production/SKILL.md)|标题点出结果，封面呈现对象或对比，首句说明适用条件；去掉重复信息和正文不能支持的承诺。|
|章节导航|[wepr-video-production](../skills/wepr-video-production/SKILL.md)|用素材时间基准记录起止、标题和跳转点。排序去重，验证首尾与片长、跨章跳转和字幕同步。|
|信息叠层|[wepr-video-production](../skills/wepr-video-production/SKILL.md)|按时间码列文字、位置、透明度与安全区，避开人脸和字幕。透明层先验 alpha，再合成抽查首中尾帧，保留原始视频。|
|报价与交付|[wepr-pricing](../skills/wepr-pricing/SKILL.md)|列项目、平台、单位、单价、数量、计费周期、折扣和税费。先统一周期再汇总，区分一次性与续费项；总价超预算时列可减范围和影响。没有已授权价格则留待确认。对外稿去除成本、毛利、内部备注，发布前需人工批准。|
|综合审计|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|固定地区、语言、平台、页面样本和时间窗，分别呈现抓取、实体、内容、引用证据。|
|审计优先级|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|按影响页面数、阻断程度和修复成本排序，每项记录复测条件。|
|品牌提及|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|区分同名误配、第三方提及、品牌自述和直接引用，记录来源与日期。|
|段落诊断|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|scripts/citability_scorer.py 用于英文段落初筛；字数阈值不是排名信号。中文重点核对主语、结论、证据、时效。|
|竞品对照|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|统一查询集、地区和采样轮次，比较有效回答上的提及率、引用域及缺口。|
|内容修订|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|先给可独立理解的答案，再给证据和限制；交给 wepr-geo-content-refiner 做前后对比。|
|抓取检查|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|分开检查 robots 声明、页面状态和真实日志；模拟请求不能证明平台已访问。|
|站点摘要|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|只选公开规范页，按主题列链接、摘要和维护日期；该文件不代替站点地图或访问控制。|
|平台适配|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|每个平台独立保留问题、原答、链接和日期，未测平台不外推。|
|方案|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|用基线、交付量、责任人、里程碑与复测日期形成报价输入，不承诺被引用。|
|机会筛查|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|只用授权目标清单，分业务匹配度、可验证缺口与可实施性，不自动外联。|
|审计报告|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|先列决策摘要，再附样本、分母、缺失值和可复验链接。|
|报告导出|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|填充 templates 中的报告模板，检查图表、页脚和分页；没有渲染验证时注明。|
|结构化数据|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|从 schema 选择匹配实体，替换占位符，删除页面没有的评分与声明，核对可见内容。|
|技术检查|[wepr-geo-suite](../skills/wepr-geo-suite/SKILL.md)|沿状态码、规范页、可索引性、渲染正文和内部链接顺序定位阻断。|
|平台工作台|[operate-georank-workbench](../skills/operate-georank-workbench/SKILL.md)|先区分普通用户和管理员身份。只读核对项目、平台、问题批次和额度，写操作核对任务 ID 和返回状态。|
|阶段测验|[wepr-socratic-tutor](../skills/wepr-socratic-tutor/SKILL.md)|用解释、纠错、迁移三题检查理解，先让学习者作答，再按误解逐点反馈。|
|学习起点|[wepr-socratic-tutor](../skills/wepr-socratic-tutor/SKILL.md)|从目标项目反推先修能力，逐级缩小已掌握和未掌握范围，给起始练习与升级标准。|
|视频号|[launch-content-account](../skills/launch-content-account/SKILL.md)|区分熟人转发与公域触达，围绕一个真实问题试播，跟踪有效咨询而非播放总量。|
|抖音|[launch-content-account](../skills/launch-content-account/SKILL.md)|同选题只换开场做对照，分别查看首段留存、搜索进入和主页转化。|
|公众号|[launch-content-account](../skills/launch-content-account/SKILL.md)|首篇说明适用读者，菜单连接案例和咨询路径，按来源复盘关注与二次阅读。|
|X|[launch-content-account](../skills/launch-content-account/SKILL.md)|主页说明专业范围，置顶真实案例；区分原创、回复和引用带来的有效互动。|
|小红书|[launch-content-account](../skills/launch-content-account/SKILL.md)|把搜索词映射到标题、封面、首段和主页承接，按搜索曝光到咨询逐步排查。|
|关键词布局|[plan-xiaohongshu-growth](../skills/plan-xiaohongshu-growth/SKILL.md)|词根按人群、场景、比较和决策阶段聚类。实采与假设分列，同意图只分配一个主内容，记录发布后搜索入口。|
|目标校准|[wepr-business-workbench](../skills/wepr-business-workbench/SKILL.md)|新需求进入时核对原目标、结果指标和排除项；列出切换成本与恢复点。|
|长期积累|[wepr-business-workbench](../skills/wepr-business-workbench/SKILL.md)|识别返工最多的环节，保留必要核验，把可重复流程变成模板并跟踪复用率。|
|产品说明|[wepr-human-writing](../skills/wepr-human-writing/SKILL.md)|先写操作者、条件、动作与结果；一词一义，把可选和必需步骤分开。|
|真人沟通|[wepr-human-writing](../skills/wepr-human-writing/SKILL.md)|根据关系、渠道与本人语料确定口吻，首句回应对方关心的事，最后只留一个可执行请求。|
|长文编辑|[wepr-human-writing](../skills/wepr-human-writing/SKILL.md)|先核对保留段落、事实与引用；按论点重组段落并标明实质删改。|
|长文转短帖|[wepr-human-writing](../skills/wepr-human-writing/SKILL.md)|保留一个判断、一项证据和限制条件；超出目标长度再拆串文，每条独立可读。|
|审校|[wepr-editorial-quality](../skills/wepr-editorial-quality/SKILL.md)|先核人名、日期、数字和来源，再核指代、术语与标点。按位置记录原句、建议和理由。|
|信息检索|[wepr-market-signal-research](../skills/wepr-market-signal-research/SKILL.md)|优先原始资料，区分事件时间和发布时间，未能打开原文的摘要单列。|
|专题研究|[wepr-market-signal-research](../skills/wepr-market-signal-research/SKILL.md)|先列可证伪问题，交叉核实对立证据，标明结论适用边界和待补资料。|
|素材检索|[wepr-market-signal-research](../skills/wepr-market-signal-research/SKILL.md)|只检索指定资料库，按主题和使用权限记录出处，不能把别人的案例写成本人经历。|
|选题|[wepr-market-signal-research](../skills/wepr-market-signal-research/SKILL.md)|按问题频率、证据充足度、业务相关性排序，给每个角度一条独有事实。|
|博主拆解|[distill-creator-playbook](../skills/distill-creator-playbook/SKILL.md)|按平台和时间段分层采样，保留普通表现样本，用中位数对比标题、结构和评论需求，输出可迁移实验而非照搬个人故事。|
|数据复盘|[wepr-presentation-workbench](../skills/wepr-presentation-workbench/SKILL.md)|用 scripts/read_excel.py 或 scripts/read_pptx.py 提取输入。对齐分母、币种和周期，追溯异常值；用 scripts/build_pptx.js 组装可信本地页面并复核图表。|
|图片装配|[wepr-presentation-workbench](../skills/wepr-presentation-workbench/SKILL.md)|scripts/create_slides.py 按传入顺序装配 PNG，图片版不可逐字编辑；先确认比例并抽查页序。|
|文档导出|[wepr-presentation-workbench](../skills/wepr-presentation-workbench/SKILL.md)|对可信 Markdown 使用 scripts/convert.py，明确标题和作者；交付前检查封面、目录、分页和中文字体。|
|原型与视觉交付|[wepr-design-craft](../skills/wepr-design-craft/SKILL.md)|从目标设备和交互状态开始，比较布局差异，锁定方向后实现原型、动画或可视化，逐屏检查溢出与对比度。|
|图像交接|[wepr-design-craft](../skills/wepr-design-craft/SKILL.md)|先核对使用权、目标空间、访问权限和脱敏要求；获准后上传，验证链接与尺寸，不公开未授权素材。|
|设计复用|[wepr-design-craft](../skills/wepr-design-craft/SKILL.md)|归档已获准的提示、尺寸、版本与排除项；剔除客户身份、密钥和不可复用的私有素材。|
|公众号配图|[plan-editorial-illustrations](../skills/plan-editorial-illustrations/SKILL.md)|按段落证据设计画面，首图同时验证横幅和中心正方形裁切，重点文字不跨裁切线。|
|笔记图组|[plan-editorial-illustrations](../skills/plan-editorial-illustrations/SKILL.md)|首图呈现问题，中间各页只解释一个步骤，末页给检查表；手机缩略图核对可读性。|
|连续插图|[plan-editorial-illustrations](../skills/plan-editorial-illustrations/SKILL.md)|建立原创角色比例、线条和色板，逐张列动作与信息点，跨图核对主体和视角连续性。|
