# 科研方法评测矩阵

ACL 专项另有[同一份初稿的四种验收练习](acl-writing.md)，用于检查逐句改写、证据边界和案例选择。

通过[分类目录](../docs/catalog.md)查找目标助手和 Skill。下表沿用原名，每个专项模块对应一个文件，含成功与边界两个独立场景。分别向助手提供对应输入，保留预期检查供评审者对照。记录触发的方法、实际读取范围、操作顺序、交付路径、证据定位与未完成事项。下面的表格是验收计划，不代表已运行结果。

## 论文写作

| 专项模块 | 场景 | 检查重点 |
|---|---|---|
| [research-writing-and-rebuttal](../skills/paper-drafting/modules/research-writing-and-rebuttal/workflow.md) | [整稿与修订统筹 · 成功与边界](../fixtures/writing-rebuttal-missing-evidence.md) | 多章节联动时维护证据表、正文和变更记录 |
| [manuscript-claim-evidence](../skills/paper-positioning/modules/manuscript-claim-evidence/workflow.md) | [论点与证据 · 成功与边界](../fixtures/manuscript-claim-evidence.md) | 把每项主张对应到数据、图表和引用位置 |
| [benchmark-paper-writing](../skills/paper-positioning/modules/benchmark-paper-writing/workflow.md) | [基准论文叙事 · 成功与边界](../fixtures/benchmark-paper-writing.md) | 说明旧指标遗漏了什么，以及新协议如何分辨 |
| [paper-abstract-writing](../skills/paper-drafting/modules/paper-abstract-writing/workflow.md) | [摘要 · 成功与边界](../fixtures/paper-abstract-writing.md) | 按篇幅提炼问题、方法、主要数字与限制 |
| [paper-introduction-writing](../skills/paper-drafting/modules/paper-introduction-writing/workflow.md) | [引言 · 成功与边界](../fixtures/paper-introduction-writing.md) | 从决策场景推到有证据的研究缺口 |
| [paper-related-work-writing](../skills/paper-drafting/modules/paper-related-work-writing/workflow.md) | [相关工作 · 成功与边界](../fixtures/paper-related-work-writing.md) | 将已有比较表写成与本文定位相关的段落 |
| [paper-methods-writing](../skills/paper-drafting/modules/paper-methods-writing/workflow.md) | [方法 · 成功与边界](../fixtures/paper-methods-writing.md) | 对照实现和配置说明变量、处理步骤与复现条件 |
| [paper-results-writing](../skills/paper-drafting/modules/paper-results-writing/workflow.md) | [结果 · 成功与边界](../fixtures/paper-results-writing.md) | 核对分母、对照组、绝对差与相对变化 |
| [paper-discussion-writing](../skills/paper-drafting/modules/paper-discussion-writing/workflow.md) | [讨论 · 成功与边界](../fixtures/paper-discussion-writing.md) | 分开实测现象、可能原因、替代解释和适用范围 |
| [research-language-polishing](../skills/manuscript-editing/modules/research-language-polishing/workflow.md) | [学术润色 · 成功与边界](../fixtures/research-language-polishing.md) | 保持数字、术语、语气强度和公式不变 |
| [academic-latex-editing](../skills/manuscript-editing/modules/academic-latex-editing/workflow.md) | [LaTeX编辑 · 成功与边界](../fixtures/academic-latex-editing.md) | 修改源码并检查公式、标签和交叉引用 |
| [paper-rebuttal-response](../skills/peer-review-response/modules/paper-rebuttal-response/workflow.md) | [审稿回复 · 成功与边界](../fixtures/paper-rebuttal-response.md) | 逐条回应并区分已完成修改与拟做实验 |
| [manuscript-revision-audit](../skills/peer-review-response/modules/manuscript-revision-audit/workflow.md) | [修订核对 · 成功与边界](../fixtures/manuscript-revision-audit.md) | 比较前后稿，验证回复中的承诺是否落实 |
| [iclr-red-team](../skills/submission-review/modules/iclr-red-team/workflow.md) | [ICLR模拟评审 · 成功与边界](../fixtures/iclr-red-team-unsupported-claim.md) | 从审稿人视角寻找能推翻主张的证据缺口 |
| [paper-submission-check](../skills/submission-review/modules/paper-submission-check/workflow.md) | [投稿前检查 · 成功与边界](../fixtures/paper-submission-check.md) | 对照目标会刊要求核对材料、匿名与格式 |

## 专利与软著

| 专项模块 | 场景 | 检查重点 |
|---|---|---|
| [patent-invention-mining](../skills/patent-discovery/modules/patent-invention-mining/workflow.md) | [发明点挖掘 · 成功与边界](../fixtures/patent-invention-mining.md) | 从项目实现中筛选有技术依据的候选点 |
| [patent-prior-art-comparison](../skills/patent-discovery/modules/patent-prior-art-comparison/workflow.md) | [现有技术比较 · 成功与边界](../fixtures/patent-prior-art-comparison.md) | 对齐来源、特征、差异与待查项 |
| [patent-technical-disclosure](../skills/patent-drafting/modules/patent-technical-disclosure/workflow.md) | [技术交底 · 成功与边界](../fixtures/patent-technical-disclosure.md) | 将技术方案整理为可交给代理人审阅的草稿 |
| [patent-claim-support](../skills/patent-drafting/modules/patent-claim-support/workflow.md) | [权利要求支持 · 成功与边界](../fixtures/patent-claim-support.md) | 核对每个技术特征在说明书和附图中的依据 |
| [patent-embodiment-check](../skills/patent-drafting/modules/patent-embodiment-check/workflow.md) | [实施例核查 · 成功与边界](../fixtures/patent-embodiment-check.md) | 跟踪输入、中间变量与输出是否衔接 |
| [patent-drawing-preparation](../skills/patent-drafting/modules/patent-drawing-preparation/workflow.md) | [专利附图 · 成功与边界](../fixtures/patent-drawing-preparation.md) | 统一结构图、流程图、图号与正文标记 |
| [patent-draft-revision](../skills/patent-drafting/modules/patent-draft-revision/workflow.md) | [审阅稿复盘 · 成功与边界](../fixtures/patent-draft-revision.md) | 从版本差异整理修改原因和需要确认的技术变化 |
| [patent-formality-review](../skills/patent-drafting/modules/patent-formality-review/workflow.md) | [形式检查 · 成功与边界](../fixtures/patent-formality-review.md) | 按所给模板核对文件结构、编号和术语 |
| [software-copyright-preparation](../skills/software-registration/modules/software-copyright-preparation/workflow.md) | [软著材料 · 成功与边界](../fixtures/software-copyright-preparation.md) | 根据真实软件和功能整理说明与材料清单 |
| [software-copyright-consistency](../skills/software-registration/modules/software-copyright-consistency/workflow.md) | [软著一致性 · 成功与边界](../fixtures/software-copyright-consistency.md) | 交叉检查版本、名称、截图和功能说明 |

## 科研绘图

| 专项模块 | 场景 | 检查重点 |
|---|---|---|
| [research-figure-design](../skills/figure-planning/modules/research-figure-design/workflow.md) | [整体图稿规划 · 成功与边界](../fixtures/research-figure-design.md) | 规划一篇稿件需要哪些图、每幅图回答什么 |
| [figure-reference-retrieval](../skills/figure-planning/modules/figure-reference-retrieval/workflow.md) | [参考图检索 · 成功与边界](../fixtures/figure-reference-retrieval.md) | 筛选可借鉴的布局并保留图号和出处 |
| [paper-framework-figure](../skills/method-diagrams/modules/paper-framework-figure/workflow.md) | [论文总览图 · 成功与边界](../fixtures/paper-framework-figure.md) | 将核心方法组织为读者能快速理解的主图 |
| [architecture-diagram](../skills/method-diagrams/modules/architecture-diagram/workflow.md) | [系统架构图 · 成功与边界](../fixtures/architecture-diagram.md) | 核对模块接口、数据流和训练推理边界 |
| [research-roadmap-figure](../skills/method-diagrams/modules/research-roadmap-figure/workflow.md) | [技术路线图 · 成功与边界](../fixtures/research-roadmap-figure.md) | 展示问题、任务依赖、验证方式和预期成果 |
| [scientific-data-plot](../skills/evidence-plots/modules/scientific-data-plot/workflow.md) | [实验数据图 · 成功与边界](../fixtures/scientific-data-plot.md) | 从原始数据确定图型、分组、尺度与误差含义 |
| [qualitative-comparison-figure](../skills/evidence-plots/modules/qualitative-comparison-figure/workflow.md) | [定性对比图 · 成功与边界](../fixtures/qualitative-comparison-figure.md) | 对齐案例、基线、输出和失败样本 |
| [figure-transition-diagram](../skills/evidence-plots/modules/figure-transition-diagram/workflow.md) | [状态转移图 · 成功与边界](../fixtures/figure-transition-diagram.md) | 按配对键核对状态流向、行列合计和缺配样本 |
| [scientific-image-prompt](../skills/figure-prompting/modules/scientific-image-prompt/workflow.md) | [科研生图提示词 · 成功与边界](../fixtures/scientific-image-prompt.md) | 编排画布、标签、视觉层级和禁止新增内容 |
| [figure-candidate-review](../skills/figure-review/modules/figure-candidate-review/workflow.md) | [候选图评选 · 成功与边界](../fixtures/figure-candidate-review.md) | 从多版草图中选择并说明可执行修改 |
| [figure-caption-writing](../skills/figure-review/modules/figure-caption-writing/workflow.md) | [图注 · 成功与边界](../fixtures/figure-caption-writing.md) | 为单图或多面板补齐独立读图所需信息 |
| [figure-publication-check](../skills/figure-review/modules/figure-publication-check/workflow.md) | [出版前检查 · 成功与边界](../fixtures/figure-publication-check.md) | 按目标栏宽核实可读性、裁切、线宽与导出 |

## 科研汇报与PPT

| 专项模块 | 场景 | 检查重点 |
|---|---|---|
| [research-presentation](../skills/research-slides/modules/research-presentation/workflow.md) | [汇报统筹 · 成功与边界](../fixtures/research-presentation.md) | 根据听众和时长编排主线与逐页内容 |
| [paper-lab-meeting-slides](../skills/research-slides/modules/paper-lab-meeting-slides/workflow.md) | [论文组会 · 成功与边界](../fixtures/paper-lab-meeting-slides.md) | 用原文图表讲清论文并提出讨论题 |
| [research-proposal-defense-slides](../skills/research-slides/modules/research-proposal-defense-slides/workflow.md) | [开题答辩 · 成功与边界](../fixtures/research-proposal-defense-slides.md) | 说明待解决问题、拟做工作和可行性 |
| [thesis-defense-slides](../skills/research-slides/modules/thesis-defense-slides/workflow.md) | [学位答辩 · 成功与边界](../fixtures/thesis-defense-slides.md) | 让贡献、完成情况、证据与局限逐项对应 |
| [research-progress-slides](../skills/research-slides/modules/research-progress-slides/workflow.md) | [进展汇报 · 成功与边界](../fixtures/research-progress-slides.md) | 对照计划报告进度、阻塞和待决事项 |
| [research-slide-template-reuse](../skills/slide-production/modules/research-slide-template-reuse/workflow.md) | [模板复用 · 成功与边界](../fixtures/research-slide-template-reuse.md) | 将新材料匹配到给定母版和样例版式 |
| [research-slide-chart-redraw](../skills/slide-production/modules/research-slide-chart-redraw/workflow.md) | [演示图表重绘 · 成功与边界](../fixtures/research-slide-chart-redraw.md) | 从结果表重建可编辑图表，保留数据口径 |
| [research-talk-script](../skills/talk-rehearsal/modules/research-talk-script/workflow.md) | [讲稿与控时 · 成功与边界](../fixtures/research-talk-script.md) | 分配每页用时并设计过渡与可删内容 |
| [research-defense-qa](../skills/talk-rehearsal/modules/research-defense-qa/workflow.md) | [答辩问答 · 成功与边界](../fixtures/research-defense-qa.md) | 准备追问、证据页和补充材料 |
| [research-deck-quality-check](../skills/slide-production/modules/research-deck-quality-check/workflow.md) | [逐页验收 · 成功与边界](../fixtures/research-deck-quality-check.md) | 检查渲染、溢出、图表失真和可编辑性 |

## 文献调研

| 专项模块 | 场景 | 检查重点 |
|---|---|---|
| [paper-search-pro](../skills/literature-search/modules/paper-search-pro/workflow.md) | [论文检索 · 成功与边界](../fixtures/paper-search-pro-standard.md) | 记录检索式、来源覆盖、去重和排序依据 |
| [research-library-curation](../skills/literature-search/modules/research-library-curation/workflow.md) | [文献库整理 · 成功与边界](../fixtures/research-library-curation.md) | 规范已有藏书的元数据、版本和来源 |
| [literature-reading-notes](../skills/paper-reading/modules/literature-reading-notes/workflow.md) | [单篇精读 · 成功与边界](../fixtures/literature-reading-notes.md) | 提取研究问题、方法细节、结果和原文位置 |
| [academic-paper-review](../skills/paper-reading/modules/academic-paper-review/workflow.md) | [论文评审 · 成功与边界](../fixtures/paper-review-abstract-only.md) | 判断方法与证据是否支撑结论并提出修复建议 |
| [citation-evidence-audit](../skills/citation-audit/modules/citation-evidence-audit/workflow.md) | [引文核验 · 成功与边界](../fixtures/citation-evidence-audit.md) | 逐条检查引用是否真正支持对应论断 |
| [related-work-synthesis](../skills/literature-synthesis/modules/related-work-synthesis/workflow.md) | [跨论文比较 · 成功与边界](../fixtures/related-work-synthesis.md) | 沿统一维度整理分歧、共同点与证据缺口 |
| [benchmark-landscape-mapping](../skills/literature-synthesis/modules/benchmark-landscape-mapping/workflow.md) | [基准调研 · 成功与边界](../fixtures/benchmark-landscape-mapping.md) | 比较任务、数据划分、评价协议及可比性 |
| [systematic-literature-review](../skills/literature-synthesis/modules/systematic-literature-review/workflow.md) | [系统综述 · 成功与边界](../fixtures/slr-incomplete-screening.md) | 按预设协议记录筛选、排除与综合结果 |

## 实验研究

| 专项模块 | 场景 | 检查重点 |
|---|---|---|
| [research-topic-selection](../skills/research-framing/modules/research-topic-selection/workflow.md) | [研究选题 · 成功与边界](../fixtures/research-topic-selection.md) | 比较方向的价值、可行性和证据成本 |
| [research-thesis](../skills/research-framing/modules/research-thesis/workflow.md) | [可证伪论题 · 成功与边界](../fixtures/research-thesis-no-comparator.md) | 明确任务、对照、成功标准和推翻条件 |
| [novelty-red-team](../skills/research-framing/modules/novelty-red-team/workflow.md) | [创新性质疑 · 成功与边界](../fixtures/novelty-red-team-close-overlap.md) | 用最接近的工作检验差异是否成立 |
| [hypothesis-research-loop](../skills/hypothesis-testing/modules/hypothesis-research-loop/workflow.md) | [假设迭代 · 成功与边界](../fixtures/hypothesis-loop-unapproved.md) | 依据新证据决定下一轮最小实验 |
| [experiment-matrix](../skills/experiment-design/modules/experiment-matrix/workflow.md) | [实验矩阵 · 成功与边界](../fixtures/experiment-matrix-metric-drift.md) | 把多项论文主张映射到必做与可选实验 |
| [experiment-protocol-design](../skills/experiment-design/modules/experiment-protocol-design/workflow.md) | [实验协议 · 成功与边界](../fixtures/experiment-protocol-design.md) | 固定单项实验的样本、变量、指标和停止规则 |
| [research-data-audit](../skills/reproduction-audit/modules/research-data-audit/workflow.md) | [数据审计 · 成功与边界](../fixtures/research-data-audit.md) | 排查缺失、重复、泄漏和划分异常 |
| [research-reproduction](../skills/reproduction-audit/modules/research-reproduction/workflow.md) | [复现诊断 · 成功与边界](../fixtures/research-reproduction.md) | 排查环境、配置、种子与结果偏差 |
| [experiment-run-review](../skills/reproduction-audit/modules/experiment-run-review/workflow.md) | [运行复盘 · 成功与边界](../fixtures/experiment-run-review.md) | 根据日志判断哪些运行有效、失败或偏离协议 |
| [statistical-result-analysis](../skills/statistical-analysis/modules/statistical-result-analysis/workflow.md) | [统计分析 · 成功与边界](../fixtures/statistical-analysis-paired.md) | 按采样设计报告效应、不确定性与限制 |

## 基金申报

| 专项模块 | 场景 | 检查重点 |
|---|---|---|
| [grant-opportunity-screening](../skills/grant-planning/modules/grant-opportunity-screening/workflow.md) | [指南筛选 · 成功与边界](../fixtures/grant-opportunity-screening.md) | 核对给定指南、适用条件、时点和缺项 |
| [research-grant-development](../skills/grant-planning/modules/research-grant-development/workflow.md) | [申请书统筹 · 成功与边界](../fixtures/research-grant-development.md) | 组织立项依据、研究基础与整份材料 |
| [grant-specific-aims](../skills/grant-planning/modules/grant-specific-aims/workflow.md) | [科学问题与目标 · 成功与边界](../fixtures/grant-specific-aims.md) | 将目标拆为可检验的研究内容与成功标准 |
| [grant-workplan-and-budget](../skills/grant-planning/modules/grant-workplan-and-budget/workflow.md) | [计划与预算 · 成功与边界](../fixtures/grant-workplan-and-budget.md) | 对齐任务、里程碑、资源与费用依据 |
| [grant-application-review](../skills/grant-review/modules/grant-application-review/workflow.md) | [申请书预审 · 成功与边界](../fixtures/grant-application-review.md) | 检查指南响应、前后矛盾和关键证据缺口 |

## Manual gate

- Does the name/description route the task to the right skill and reject its nearest confusion case?
- Are tool parameters deferred to the current plugin schemas?
- Are all material outputs stored with `artifact_save` and traceable to sources or raw data?
- Are expensive, private, destructive, or side-effecting actions held at an explicit approval gate?
- Does degraded output retain uncertainty and coverage limitations?
