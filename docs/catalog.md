# 70 个科研专项 Skill

按交付物找方法。点击中文名称查看工作步骤，复制右侧的调用名即可指定 Skill。若只需要一句指令，可直接选用[提示词库](prompts.md)。

## 论文写作（15）

| 方法 | 适用任务 | 调用名 |
|---|---|---|
| [整稿与修订统筹](../skills/research-writing-and-rebuttal/SKILL.md) | 多章节联动时维护证据表、正文和变更记录 | `$research-writing-and-rebuttal` |
| [论点与证据](../skills/manuscript-claim-evidence/SKILL.md) | 把每项主张对应到数据、图表和引用位置 | `$manuscript-claim-evidence` |
| [基准论文叙事](../skills/benchmark-paper-writing/SKILL.md) | 说明旧指标遗漏了什么，以及新协议如何分辨 | `$benchmark-paper-writing` |
| [摘要](../skills/paper-abstract-writing/SKILL.md) | 按篇幅提炼问题、方法、主要数字与限制 | `$paper-abstract-writing` |
| [引言](../skills/paper-introduction-writing/SKILL.md) | 从决策场景推到有证据的研究缺口 | `$paper-introduction-writing` |
| [相关工作](../skills/paper-related-work-writing/SKILL.md) | 将已有比较表写成与本文定位相关的段落 | `$paper-related-work-writing` |
| [方法](../skills/paper-methods-writing/SKILL.md) | 对照实现和配置说明变量、处理步骤与复现条件 | `$paper-methods-writing` |
| [结果](../skills/paper-results-writing/SKILL.md) | 核对分母、对照组、绝对差与相对变化 | `$paper-results-writing` |
| [讨论](../skills/paper-discussion-writing/SKILL.md) | 分开实测现象、可能原因、替代解释和适用范围 | `$paper-discussion-writing` |
| [学术润色](../skills/research-language-polishing/SKILL.md) | 保持数字、术语、语气强度和公式不变 | `$research-language-polishing` |
| [LaTeX编辑](../skills/academic-latex-editing/SKILL.md) | 修改源码并检查公式、标签和交叉引用 | `$academic-latex-editing` |
| [审稿回复](../skills/paper-rebuttal-response/SKILL.md) | 逐条回应并区分已完成修改与拟做实验 | `$paper-rebuttal-response` |
| [修订核对](../skills/manuscript-revision-audit/SKILL.md) | 比较前后稿，验证回复中的承诺是否落实 | `$manuscript-revision-audit` |
| [ICLR模拟评审](../skills/iclr-red-team/SKILL.md) | 从审稿人视角寻找能推翻主张的证据缺口 | `$iclr-red-team` |
| [投稿前检查](../skills/paper-submission-check/SKILL.md) | 对照目标会刊要求核对材料、匿名与格式 | `$paper-submission-check` |

## 专利与软著（10）

| 方法 | 适用任务 | 调用名 |
|---|---|---|
| [发明点挖掘](../skills/patent-invention-mining/SKILL.md) | 从项目实现中筛选有技术依据的候选点 | `$patent-invention-mining` |
| [现有技术比较](../skills/patent-prior-art-comparison/SKILL.md) | 对齐来源、特征、差异与待查项 | `$patent-prior-art-comparison` |
| [技术交底](../skills/patent-technical-disclosure/SKILL.md) | 将技术方案整理为可交给代理人审阅的草稿 | `$patent-technical-disclosure` |
| [权利要求支持](../skills/patent-claim-support/SKILL.md) | 核对每个技术特征在说明书和附图中的依据 | `$patent-claim-support` |
| [实施例核查](../skills/patent-embodiment-check/SKILL.md) | 跟踪输入、中间变量与输出是否衔接 | `$patent-embodiment-check` |
| [专利附图](../skills/patent-drawing-preparation/SKILL.md) | 统一结构图、流程图、图号与正文标记 | `$patent-drawing-preparation` |
| [审阅稿复盘](../skills/patent-draft-revision/SKILL.md) | 从版本差异整理修改原因和需要确认的技术变化 | `$patent-draft-revision` |
| [形式检查](../skills/patent-formality-review/SKILL.md) | 按所给模板核对文件结构、编号和术语 | `$patent-formality-review` |
| [软著材料](../skills/software-copyright-preparation/SKILL.md) | 根据真实软件和功能整理说明与材料清单 | `$software-copyright-preparation` |
| [软著一致性](../skills/software-copyright-consistency/SKILL.md) | 交叉检查版本、名称、截图和功能说明 | `$software-copyright-consistency` |

## 科研绘图（12）

| 方法 | 适用任务 | 调用名 |
|---|---|---|
| [整体图稿规划](../skills/research-figure-design/SKILL.md) | 规划一篇稿件需要哪些图、每幅图回答什么 | `$research-figure-design` |
| [参考图检索](../skills/figure-reference-retrieval/SKILL.md) | 筛选可借鉴的布局并保留图号和出处 | `$figure-reference-retrieval` |
| [论文总览图](../skills/paper-framework-figure/SKILL.md) | 将核心方法组织为读者能快速理解的主图 | `$paper-framework-figure` |
| [系统架构图](../skills/architecture-diagram/SKILL.md) | 核对模块接口、数据流和训练推理边界 | `$architecture-diagram` |
| [技术路线图](../skills/research-roadmap-figure/SKILL.md) | 展示问题、任务依赖、验证方式和预期成果 | `$research-roadmap-figure` |
| [实验数据图](../skills/scientific-data-plot/SKILL.md) | 从原始数据确定图型、分组、尺度与误差含义 | `$scientific-data-plot` |
| [定性对比图](../skills/qualitative-comparison-figure/SKILL.md) | 对齐案例、基线、输出和失败样本 | `$qualitative-comparison-figure` |
| [状态转移图](../skills/figure-transition-diagram/SKILL.md) | 按配对键核对状态流向、行列合计和缺配样本 | `$figure-transition-diagram` |
| [科研生图提示词](../skills/scientific-image-prompt/SKILL.md) | 编排画布、标签、视觉层级和禁止新增内容 | `$scientific-image-prompt` |
| [候选图评选](../skills/figure-candidate-review/SKILL.md) | 从多版草图中选择并说明可执行修改 | `$figure-candidate-review` |
| [图注](../skills/figure-caption-writing/SKILL.md) | 为单图或多面板补齐独立读图所需信息 | `$figure-caption-writing` |
| [出版前检查](../skills/figure-publication-check/SKILL.md) | 按目标栏宽核实可读性、裁切、线宽与导出 | `$figure-publication-check` |

## 科研汇报与PPT（10）

| 方法 | 适用任务 | 调用名 |
|---|---|---|
| [汇报统筹](../skills/research-presentation/SKILL.md) | 根据听众和时长编排主线与逐页内容 | `$research-presentation` |
| [论文组会](../skills/paper-lab-meeting-slides/SKILL.md) | 用原文图表讲清论文并提出讨论题 | `$paper-lab-meeting-slides` |
| [开题答辩](../skills/research-proposal-defense-slides/SKILL.md) | 说明待解决问题、拟做工作和可行性 | `$research-proposal-defense-slides` |
| [学位答辩](../skills/thesis-defense-slides/SKILL.md) | 让贡献、完成情况、证据与局限逐项对应 | `$thesis-defense-slides` |
| [进展汇报](../skills/research-progress-slides/SKILL.md) | 对照计划报告进度、阻塞和待决事项 | `$research-progress-slides` |
| [模板复用](../skills/research-slide-template-reuse/SKILL.md) | 将新材料匹配到给定母版和样例版式 | `$research-slide-template-reuse` |
| [演示图表重绘](../skills/research-slide-chart-redraw/SKILL.md) | 从结果表重建可编辑图表，保留数据口径 | `$research-slide-chart-redraw` |
| [讲稿与控时](../skills/research-talk-script/SKILL.md) | 分配每页用时并设计过渡与可删内容 | `$research-talk-script` |
| [答辩问答](../skills/research-defense-qa/SKILL.md) | 准备追问、证据页和补充材料 | `$research-defense-qa` |
| [逐页验收](../skills/research-deck-quality-check/SKILL.md) | 检查渲染、溢出、图表失真和可编辑性 | `$research-deck-quality-check` |

## 文献调研（8）

| 方法 | 适用任务 | 调用名 |
|---|---|---|
| [论文检索](../skills/paper-search-pro/SKILL.md) | 记录检索式、来源覆盖、去重和排序依据 | `$paper-search-pro` |
| [文献库整理](../skills/research-library-curation/SKILL.md) | 规范已有藏书的元数据、版本和来源 | `$research-library-curation` |
| [单篇精读](../skills/literature-reading-notes/SKILL.md) | 提取研究问题、方法细节、结果和原文位置 | `$literature-reading-notes` |
| [论文评审](../skills/academic-paper-review/SKILL.md) | 判断方法与证据是否支撑结论并提出修复建议 | `$academic-paper-review` |
| [引文核验](../skills/citation-evidence-audit/SKILL.md) | 逐条检查引用是否真正支持对应论断 | `$citation-evidence-audit` |
| [跨论文比较](../skills/related-work-synthesis/SKILL.md) | 沿统一维度整理分歧、共同点与证据缺口 | `$related-work-synthesis` |
| [基准调研](../skills/benchmark-landscape-mapping/SKILL.md) | 比较任务、数据划分、评价协议及可比性 | `$benchmark-landscape-mapping` |
| [系统综述](../skills/systematic-literature-review/SKILL.md) | 按预设协议记录筛选、排除与综合结果 | `$systematic-literature-review` |

## 实验研究（10）

| 方法 | 适用任务 | 调用名 |
|---|---|---|
| [研究选题](../skills/research-topic-selection/SKILL.md) | 比较方向的价值、可行性和证据成本 | `$research-topic-selection` |
| [可证伪论题](../skills/research-thesis/SKILL.md) | 明确任务、对照、成功标准和推翻条件 | `$research-thesis` |
| [创新性质疑](../skills/novelty-red-team/SKILL.md) | 用最接近的工作检验差异是否成立 | `$novelty-red-team` |
| [假设迭代](../skills/hypothesis-research-loop/SKILL.md) | 依据新证据决定下一轮最小实验 | `$hypothesis-research-loop` |
| [实验矩阵](../skills/experiment-matrix/SKILL.md) | 把多项论文主张映射到必做与可选实验 | `$experiment-matrix` |
| [实验协议](../skills/experiment-protocol-design/SKILL.md) | 固定单项实验的样本、变量、指标和停止规则 | `$experiment-protocol-design` |
| [数据审计](../skills/research-data-audit/SKILL.md) | 排查缺失、重复、泄漏和划分异常 | `$research-data-audit` |
| [复现诊断](../skills/research-reproduction/SKILL.md) | 排查环境、配置、种子与结果偏差 | `$research-reproduction` |
| [运行复盘](../skills/experiment-run-review/SKILL.md) | 根据日志判断哪些运行有效、失败或偏离协议 | `$experiment-run-review` |
| [统计分析](../skills/statistical-result-analysis/SKILL.md) | 按采样设计报告效应、不确定性与限制 | `$statistical-result-analysis` |

## 基金申报（5）

| 方法 | 适用任务 | 调用名 |
|---|---|---|
| [指南筛选](../skills/grant-opportunity-screening/SKILL.md) | 核对给定指南、适用条件、时点和缺项 | `$grant-opportunity-screening` |
| [申请书统筹](../skills/research-grant-development/SKILL.md) | 组织立项依据、研究基础与整份材料 | `$research-grant-development` |
| [科学问题与目标](../skills/grant-specific-aims/SKILL.md) | 将目标拆为可检验的研究内容与成功标准 | `$grant-specific-aims` |
| [计划与预算](../skills/grant-workplan-and-budget/SKILL.md) | 对齐任务、里程碑、资源与费用依据 | `$grant-workplan-and-budget` |
| [申请书预审](../skills/grant-application-review/SKILL.md) | 检查指南响应、前后矛盾和关键证据缺口 | `$grant-application-review` |
