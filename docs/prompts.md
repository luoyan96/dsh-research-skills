# 24 条科研任务提示词

每条指令中的 `$` 选择独立 Skill，`【】` 内的名称指定专项。复制时从 `$` 开始，保留专项名。把方括号替换成材料或目标。建议在每条前加上“只依据所给材料。为数字、引用和技术事实标出原文位置。缺失信息写待确认，不自行补齐。”

## 专利

1. [发明点筛选](../skills/patent-discovery/modules/patent-invention-mining/workflow.md)　`$patent-discovery` 【发明点挖掘】读[设计说明和代码]，列出三个以内候选发明点。逐项给出技术问题、具体实现、可观察效果和证据位置，指出哪些只是参数调整。

2. [技术交底](../skills/patent-drafting/modules/patent-technical-disclosure/workflow.md)　`$patent-drafting` 【技术交底】按[交底模板]重排[论文方法]，保留输入、处理顺序、触发条件、异常分支和输出。把作者未提供的实现细节列为问题。

3. [支持关系](../skills/patent-drafting/modules/patent-claim-support/workflow.md)　`$patent-drafting` 【权利要求支持】将[权利要求草案]拆成最小技术特征，逐项对应说明书段落和图号。单列只有功能描述、缺少实现依据的句子。

4. [实施例核查](../skills/patent-drafting/modules/patent-embodiment-check/workflow.md)　`$patent-drafting` 【实施例核查】沿[实施例]跟踪一个输入直到最终输出，检查每一步的变量、单位、范围和前置条件，列出无法复现的断点。

5. [附图整理](../skills/patent-drafting/modules/patent-drawing-preparation/workflow.md)　`$patent-drafting` 【专利附图】将[方案]拆成系统结构图和方法流程图，给出黑白线稿布局、统一标号表和每条连线的含义。核对正文引用。

6. [版本复盘](../skills/patent-drafting/modules/patent-draft-revision/workflow.md)　`$patent-drafting` 【审阅稿复盘】逐条比对[初稿]和[代理审阅稿]，区分形式改动、术语统一、技术修正和需要发明人确认的变化，提炼可复用检查表。

## 论文

7. [贡献定位](../skills/paper-positioning/modules/manuscript-claim-evidence/workflow.md)　`$paper-positioning` 【论点与证据】根据[结果表和相关工作]写出最强可支持主张、最近工作、关键差异和不可声称的结论。每条主张附实验编号。

8. [摘要](../skills/paper-drafting/modules/paper-abstract-writing/workflow.md)　`$paper-drafting` 【摘要】从[全文]提取问题、现有缺口、方法、主要结果与限制，拟两版[字数]摘要。逐项回查数字、比较对象和测试条件。

9. [引言](../skills/paper-drafting/modules/paper-introduction-writing/workflow.md)　`$paper-drafting` 【引言】为[研究问题]写四段引言提纲，每段给出中心句、证据和过渡句。标记需要文献支持的缺口，避免把未检索写成无人研究。

10. [方法](../skills/paper-drafting/modules/paper-methods-writing/workflow.md)　`$paper-drafting` 【方法】把[代码和实验配置]整理成方法段。先列输入输出与符号表，再写处理步骤，把实现与文稿冲突处单列。

11. [结果](../skills/paper-drafting/modules/paper-results-writing/workflow.md)　`$paper-drafting` 【结果】读[实验表]，分别写观察、可能解释和替代解释。核算绝对变化与相对变化，没有统计依据时不用显著一词。

12. [审稿回复](../skills/peer-review-response/modules/paper-rebuttal-response/workflow.md)　`$peer-review-response` 【审稿回复】把[审稿意见]拆成可回答的问题，逐条列回应、证据、修改位置和待做实验。将已完成与计划中的修改分开。

## 科研绘图

13. [总览图](../skills/method-diagrams/modules/paper-framework-figure/workflow.md)　`$method-diagrams` 【论文总览图】根据[摘要和方法]给出问题驱动与数据流驱动两版 Figure 1。写清读图顺序、视觉焦点、模块标签和可删细节。

14. [架构图](../skills/method-diagrams/modules/architecture-diagram/workflow.md)　`$method-diagrams` 【系统架构图】将[模型说明]变成节点与连线表。区分训练和推理，标明每条边传递的对象，检查是否出现正文没有的模块。

15. [数据图](../skills/evidence-plots/modules/scientific-data-plot/workflow.md)　`$evidence-plots` 【实验数据图】根据[CSV 和研究问题]选图，说明横纵轴、单位、分组、重复次数和误差定义。给出可复现绘图脚本及对应数据列。

16. [案例图](../skills/evidence-plots/modules/qualitative-comparison-figure/workflow.md)　`$evidence-plots` 【定性对比图】从[案例集]选典型成功与失败样本，按输入、基线、本文方法、参考答案并列，说明选择依据和可能的选择偏差。

17. [生图描述](../skills/figure-prompting/modules/scientific-image-prompt/workflow.md)　`$figure-prompting` 【科研生图提示词】以[参考图]的布局、线宽和配色为参考，按[方法]重新设计。输出画布比例、区域位置、精确标签和禁止新增元素，文字单独列出便于编辑。

18. [缩印检查](../skills/figure-review/modules/figure-publication-check/workflow.md)　`$figure-review` 【出版前检查】按[目标栏宽]审阅[图稿]，标出难辨文字、交叉连线、颜色依赖和图注缺失，逐项给出修改位置与操作。

## PPT

19. [论文组会](../skills/research-slides/modules/paper-lab-meeting-slides/workflow.md)　`$research-slides` 【论文组会】将[论文]组织成[分钟数]分钟的组会报告，为每页给出结论式标题、原图编号、讲解要点和时间，留出讨论时间。

20. [开题答辩](../skills/research-slides/modules/research-proposal-defense-slides/workflow.md)　`$research-slides` 【开题答辩】将[开题书]拆成待解决问题、已有基础、研究路线、验证方式和风险预案。明确标注已完成与拟开展内容。

21. [模板复用](../skills/slide-production/modules/research-slide-template-reuse/workflow.md)　`$slide-production` 【模板复用】先分析[模板和样例]的母版、边距、标题层级和图表风格，再将[新论文]逐页匹配到版式。列出需补素材。

22. [图表重绘](../skills/slide-production/modules/research-slide-chart-redraw/workflow.md)　`$slide-production` 【演示图表重绘】根据[结果表]制作可编辑演示图表，保留源数值与单位。每页突出一个比较，标明无法还原的数据。

23. [讲稿压缩](../skills/talk-rehearsal/modules/research-talk-script/workflow.md)　`$talk-rehearsal` 【讲稿与控时】把[逐页讲稿]压到[时长]，给出逐页时间、口头过渡句和可移入备份页的细节。保留关键反例和限制。

24. [答辩预演](../skills/talk-rehearsal/modules/research-defense-qa/workflow.md)　`$talk-rehearsal` 【答辩问答】从[幻灯片]提出八个可能的追问，覆盖贡献、基线、公平性和局限。给出简答、证据页码及需补充的备份页。


## 其他方向

文献、实验和基金的入口见[分类目录](catalog.md)。每个独立 Skill 的 `agents/openai.yaml` 还提供了一条独立的默认提示词。
