# 从 7 个科研助手查找 27 个 Skill 和 70 个专项

先按目标选助手，再选一个 Skill。每行最后一列保留了原来的专项名。直接安装时用分组标题中的 `$Skill名` 加任务描述，使用[仓库路由器](../README.md)时也可以直接输入旧名。选择不确定时，先看“适用任务”，无需通读所有模块。

## [论文写作助手](../assistants/writing.md)

### [论文起草](../skills/paper-drafting/SKILL.md) · `$paper-drafting`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [整稿与修订统筹](../skills/paper-drafting/modules/research-writing-and-rebuttal/workflow.md) | 多章节联动时维护证据表、正文和变更记录 | `research-writing-and-rebuttal` |
| [摘要](../skills/paper-drafting/modules/paper-abstract-writing/workflow.md) | 按篇幅提炼问题、方法、主要数字与限制 | `paper-abstract-writing` |
| [引言](../skills/paper-drafting/modules/paper-introduction-writing/workflow.md) | 从决策场景推到有证据的研究缺口 | `paper-introduction-writing` |
| [相关工作](../skills/paper-drafting/modules/paper-related-work-writing/workflow.md) | 将已有比较表写成与本文定位相关的段落 | `paper-related-work-writing` |
| [方法](../skills/paper-drafting/modules/paper-methods-writing/workflow.md) | 对照实现和配置说明变量、处理步骤与复现条件 | `paper-methods-writing` |
| [结果](../skills/paper-drafting/modules/paper-results-writing/workflow.md) | 核对分母、对照组、绝对差与相对变化 | `paper-results-writing` |
| [讨论](../skills/paper-drafting/modules/paper-discussion-writing/workflow.md) | 分开实测现象、可能原因、替代解释和适用范围 | `paper-discussion-writing` |

### [论文定位与主张](../skills/paper-positioning/SKILL.md) · `$paper-positioning`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [论点与证据](../skills/paper-positioning/modules/manuscript-claim-evidence/workflow.md) | 把每项主张对应到数据、图表和引用位置 | `manuscript-claim-evidence` |
| [基准论文叙事](../skills/paper-positioning/modules/benchmark-paper-writing/workflow.md) | 说明旧指标遗漏了什么，以及新协议如何分辨 | `benchmark-paper-writing` |

### [稿件编辑](../skills/manuscript-editing/SKILL.md) · `$manuscript-editing`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [学术润色](../skills/manuscript-editing/modules/research-language-polishing/workflow.md) | 保持数字、术语、语气强度和公式不变 | `research-language-polishing` |
| [LaTeX编辑](../skills/manuscript-editing/modules/academic-latex-editing/workflow.md) | 修改源码并检查公式、标签和交叉引用 | `academic-latex-editing` |

### [审稿回复与修订](../skills/peer-review-response/SKILL.md) · `$peer-review-response`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [审稿回复](../skills/peer-review-response/modules/paper-rebuttal-response/workflow.md) | 逐条回应并区分已完成修改与拟做实验 | `paper-rebuttal-response` |
| [修订核对](../skills/peer-review-response/modules/manuscript-revision-audit/workflow.md) | 比较前后稿，验证回复中的承诺是否落实 | `manuscript-revision-audit` |

### [投稿前审查](../skills/submission-review/SKILL.md) · `$submission-review`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [ICLR模拟评审](../skills/submission-review/modules/iclr-red-team/workflow.md) | 从审稿人视角寻找能推翻主张的证据缺口 | `iclr-red-team` |
| [投稿前检查](../skills/submission-review/modules/paper-submission-check/workflow.md) | 对照目标会刊要求核对材料、匿名与格式 | `paper-submission-check` |

## [专利与软著助手](../assistants/ip.md)

### [发明挖掘与现有技术对比](../skills/patent-discovery/SKILL.md) · `$patent-discovery`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [发明点挖掘](../skills/patent-discovery/modules/patent-invention-mining/workflow.md) | 从项目实现中筛选有技术依据的候选点 | `patent-invention-mining` |
| [现有技术比较](../skills/patent-discovery/modules/patent-prior-art-comparison/workflow.md) | 对齐来源、特征、差异与待查项 | `patent-prior-art-comparison` |

### [专利技术材料](../skills/patent-drafting/SKILL.md) · `$patent-drafting`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [技术交底](../skills/patent-drafting/modules/patent-technical-disclosure/workflow.md) | 将技术方案整理为可交给代理人审阅的草稿 | `patent-technical-disclosure` |
| [权利要求支持](../skills/patent-drafting/modules/patent-claim-support/workflow.md) | 核对每个技术特征在说明书和附图中的依据 | `patent-claim-support` |
| [实施例核查](../skills/patent-drafting/modules/patent-embodiment-check/workflow.md) | 跟踪输入、中间变量与输出是否衔接 | `patent-embodiment-check` |
| [专利附图](../skills/patent-drafting/modules/patent-drawing-preparation/workflow.md) | 统一结构图、流程图、图号与正文标记 | `patent-drawing-preparation` |
| [审阅稿复盘](../skills/patent-drafting/modules/patent-draft-revision/workflow.md) | 从版本差异整理修改原因和需要确认的技术变化 | `patent-draft-revision` |
| [形式检查](../skills/patent-drafting/modules/patent-formality-review/workflow.md) | 按所给模板核对文件结构、编号和术语 | `patent-formality-review` |

### [软件著作权材料](../skills/software-registration/SKILL.md) · `$software-registration`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [软著材料](../skills/software-registration/modules/software-copyright-preparation/workflow.md) | 根据真实软件和功能整理说明与材料清单 | `software-copyright-preparation` |
| [软著一致性](../skills/software-registration/modules/software-copyright-consistency/workflow.md) | 交叉检查版本、名称、截图和功能说明 | `software-copyright-consistency` |

## [科研绘图助手](../assistants/figures.md)

### [科研图稿规划](../skills/figure-planning/SKILL.md) · `$figure-planning`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [整体图稿规划](../skills/figure-planning/modules/research-figure-design/workflow.md) | 规划一篇稿件需要哪些图、每幅图回答什么 | `research-figure-design` |
| [参考图检索](../skills/figure-planning/modules/figure-reference-retrieval/workflow.md) | 筛选可借鉴的布局并保留图号和出处 | `figure-reference-retrieval` |

### [方法、架构与路线图](../skills/method-diagrams/SKILL.md) · `$method-diagrams`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [论文总览图](../skills/method-diagrams/modules/paper-framework-figure/workflow.md) | 将核心方法组织为读者能快速理解的主图 | `paper-framework-figure` |
| [系统架构图](../skills/method-diagrams/modules/architecture-diagram/workflow.md) | 核对模块接口、数据流和训练推理边界 | `architecture-diagram` |
| [技术路线图](../skills/method-diagrams/modules/research-roadmap-figure/workflow.md) | 展示问题、任务依赖、验证方式和预期成果 | `research-roadmap-figure` |

### [实验与证据图](../skills/evidence-plots/SKILL.md) · `$evidence-plots`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [实验数据图](../skills/evidence-plots/modules/scientific-data-plot/workflow.md) | 从原始数据确定图型、分组、尺度与误差含义 | `scientific-data-plot` |
| [定性对比图](../skills/evidence-plots/modules/qualitative-comparison-figure/workflow.md) | 对齐案例、基线、输出和失败样本 | `qualitative-comparison-figure` |
| [状态转移图](../skills/evidence-plots/modules/figure-transition-diagram/workflow.md) | 按配对键核对状态流向、行列合计和缺配样本 | `figure-transition-diagram` |

### [科研图像生成提示词](../skills/figure-prompting/SKILL.md) · `$figure-prompting`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [科研生图提示词](../skills/figure-prompting/modules/scientific-image-prompt/workflow.md) | 编排画布、标签、视觉层级和禁止新增内容 | `scientific-image-prompt` |

### [科研图稿审查](../skills/figure-review/SKILL.md) · `$figure-review`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [候选图评选](../skills/figure-review/modules/figure-candidate-review/workflow.md) | 从多版草图中选择并说明可执行修改 | `figure-candidate-review` |
| [图注](../skills/figure-review/modules/figure-caption-writing/workflow.md) | 为单图或多面板补齐独立读图所需信息 | `figure-caption-writing` |
| [出版前检查](../skills/figure-review/modules/figure-publication-check/workflow.md) | 按目标栏宽核实可读性、裁切、线宽与导出 | `figure-publication-check` |

## [科研汇报与PPT助手](../assistants/slides.md)

### [科研汇报与幻灯片策划](../skills/research-slides/SKILL.md) · `$research-slides`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [汇报统筹](../skills/research-slides/modules/research-presentation/workflow.md) | 根据听众和时长编排主线与逐页内容 | `research-presentation` |
| [论文组会](../skills/research-slides/modules/paper-lab-meeting-slides/workflow.md) | 用原文图表讲清论文并提出讨论题 | `paper-lab-meeting-slides` |
| [开题答辩](../skills/research-slides/modules/research-proposal-defense-slides/workflow.md) | 说明待解决问题、拟做工作和可行性 | `research-proposal-defense-slides` |
| [学位答辩](../skills/research-slides/modules/thesis-defense-slides/workflow.md) | 让贡献、完成情况、证据与局限逐项对应 | `thesis-defense-slides` |
| [进展汇报](../skills/research-slides/modules/research-progress-slides/workflow.md) | 对照计划报告进度、阻塞和待决事项 | `research-progress-slides` |

### [幻灯片制作与验收](../skills/slide-production/SKILL.md) · `$slide-production`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [模板复用](../skills/slide-production/modules/research-slide-template-reuse/workflow.md) | 将新材料匹配到给定母版和样例版式 | `research-slide-template-reuse` |
| [演示图表重绘](../skills/slide-production/modules/research-slide-chart-redraw/workflow.md) | 从结果表重建可编辑图表，保留数据口径 | `research-slide-chart-redraw` |
| [逐页验收](../skills/slide-production/modules/research-deck-quality-check/workflow.md) | 检查渲染、溢出、图表失真和可编辑性 | `research-deck-quality-check` |

### [科研演讲与答辩演练](../skills/talk-rehearsal/SKILL.md) · `$talk-rehearsal`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [讲稿与控时](../skills/talk-rehearsal/modules/research-talk-script/workflow.md) | 分配每页用时并设计过渡与可删内容 | `research-talk-script` |
| [答辩问答](../skills/talk-rehearsal/modules/research-defense-qa/workflow.md) | 准备追问、证据页和补充材料 | `research-defense-qa` |

## [文献调研助手](../assistants/literature.md)

### [论文检索与文献库](../skills/literature-search/SKILL.md) · `$literature-search`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [论文检索](../skills/literature-search/modules/paper-search-pro/workflow.md) | 记录检索式、来源覆盖、去重和排序依据 | `paper-search-pro` |
| [文献库整理](../skills/literature-search/modules/research-library-curation/workflow.md) | 规范已有藏书的元数据、版本和来源 | `research-library-curation` |

### [论文精读与评审](../skills/paper-reading/SKILL.md) · `$paper-reading`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [单篇精读](../skills/paper-reading/modules/literature-reading-notes/workflow.md) | 提取研究问题、方法细节、结果和原文位置 | `literature-reading-notes` |
| [论文评审](../skills/paper-reading/modules/academic-paper-review/workflow.md) | 判断方法与证据是否支撑结论并提出修复建议 | `academic-paper-review` |

### [引文证据核验](../skills/citation-audit/SKILL.md) · `$citation-audit`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [引文核验](../skills/citation-audit/modules/citation-evidence-audit/workflow.md) | 逐条检查引用是否真正支持对应论断 | `citation-evidence-audit` |

### [文献综合与比较](../skills/literature-synthesis/SKILL.md) · `$literature-synthesis`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [跨论文比较](../skills/literature-synthesis/modules/related-work-synthesis/workflow.md) | 沿统一维度整理分歧、共同点与证据缺口 | `related-work-synthesis` |
| [基准调研](../skills/literature-synthesis/modules/benchmark-landscape-mapping/workflow.md) | 比较任务、数据划分、评价协议及可比性 | `benchmark-landscape-mapping` |
| [系统综述](../skills/literature-synthesis/modules/systematic-literature-review/workflow.md) | 按预设协议记录筛选、排除与综合结果 | `systematic-literature-review` |

## [实验研究助手](../assistants/experiments.md)

### [研究选题与论题](../skills/research-framing/SKILL.md) · `$research-framing`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [研究选题](../skills/research-framing/modules/research-topic-selection/workflow.md) | 比较方向的价值、可行性和证据成本 | `research-topic-selection` |
| [可证伪论题](../skills/research-framing/modules/research-thesis/workflow.md) | 明确任务、对照、成功标准和推翻条件 | `research-thesis` |
| [创新性质疑](../skills/research-framing/modules/novelty-red-team/workflow.md) | 用最接近的工作检验差异是否成立 | `novelty-red-team` |

### [假设迭代与验证](../skills/hypothesis-testing/SKILL.md) · `$hypothesis-testing`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [假设迭代](../skills/hypothesis-testing/modules/hypothesis-research-loop/workflow.md) | 依据新证据决定下一轮最小实验 | `hypothesis-research-loop` |

### [实验矩阵与协议](../skills/experiment-design/SKILL.md) · `$experiment-design`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [实验矩阵](../skills/experiment-design/modules/experiment-matrix/workflow.md) | 把多项论文主张映射到必做与可选实验 | `experiment-matrix` |
| [实验协议](../skills/experiment-design/modules/experiment-protocol-design/workflow.md) | 固定单项实验的样本、变量、指标和停止规则 | `experiment-protocol-design` |

### [数据、复现与运行审计](../skills/reproduction-audit/SKILL.md) · `$reproduction-audit`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [数据审计](../skills/reproduction-audit/modules/research-data-audit/workflow.md) | 排查缺失、重复、泄漏和划分异常 | `research-data-audit` |
| [复现诊断](../skills/reproduction-audit/modules/research-reproduction/workflow.md) | 排查环境、配置、种子与结果偏差 | `research-reproduction` |
| [运行复盘](../skills/reproduction-audit/modules/experiment-run-review/workflow.md) | 根据日志判断哪些运行有效、失败或偏离协议 | `experiment-run-review` |

### [实验结果统计分析](../skills/statistical-analysis/SKILL.md) · `$statistical-analysis`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [统计分析](../skills/statistical-analysis/modules/statistical-result-analysis/workflow.md) | 按采样设计报告效应、不确定性与限制 | `statistical-result-analysis` |

## [基金申报助手](../assistants/grants.md)

### [基金选题与申请规划](../skills/grant-planning/SKILL.md) · `$grant-planning`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [指南筛选](../skills/grant-planning/modules/grant-opportunity-screening/workflow.md) | 核对给定指南、适用条件、时点和缺项 | `grant-opportunity-screening` |
| [申请书统筹](../skills/grant-planning/modules/research-grant-development/workflow.md) | 组织立项依据、研究基础与整份材料 | `research-grant-development` |
| [科学问题与目标](../skills/grant-planning/modules/grant-specific-aims/workflow.md) | 将目标拆为可检验的研究内容与成功标准 | `grant-specific-aims` |
| [计划与预算](../skills/grant-planning/modules/grant-workplan-and-budget/workflow.md) | 对齐任务、里程碑、资源与费用依据 | `grant-workplan-and-budget` |

### [基金申请书预审](../skills/grant-review/SKILL.md) · `$grant-review`

| 专项 | 适用任务 | 模块名（兼容旧调用） |
|---|---|---|
| [申请书预审](../skills/grant-review/modules/grant-application-review/workflow.md) | 检查指南响应、前后矛盾和关键证据缺口 | `grant-application-review` |
