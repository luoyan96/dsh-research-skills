# 24 条科研任务提示词

把方括号替换成材料或目标。建议在每条前加上“只依据所给材料。为数字、引用和技术事实标出原文位置。缺失信息写待确认，不自行补齐。”

## 专利

1. [发明点筛选](../skills/patent-invention-mining/SKILL.md)　`$patent-invention-mining` 读[设计说明和代码]，列出三个以内候选发明点。逐项给出技术问题、具体实现、可观察效果和证据位置，指出哪些只是参数调整。

2. [技术交底](../skills/patent-technical-disclosure/SKILL.md)　`$patent-technical-disclosure` 按[交底模板]重排[论文方法]，保留输入、处理顺序、触发条件、异常分支和输出。把作者未提供的实现细节列为问题。

3. [支持关系](../skills/patent-claim-support/SKILL.md)　`$patent-claim-support` 将[权利要求草案]拆成最小技术特征，逐项对应说明书段落和图号。单列只有功能描述、缺少实现依据的句子。

4. [实施例核查](../skills/patent-embodiment-check/SKILL.md)　`$patent-embodiment-check` 沿[实施例]跟踪一个输入直到最终输出，检查每一步的变量、单位、范围和前置条件，列出无法复现的断点。

5. [附图整理](../skills/patent-drawing-preparation/SKILL.md)　`$patent-drawing-preparation` 将[方案]拆成系统结构图和方法流程图，给出黑白线稿布局、统一标号表和每条连线的含义。核对正文引用。

6. [版本复盘](../skills/patent-draft-revision/SKILL.md)　`$patent-draft-revision` 逐条比对[初稿]和[代理审阅稿]，区分形式改动、术语统一、技术修正和需要发明人确认的变化，提炼可复用检查表。

## 论文

7. [贡献定位](../skills/manuscript-claim-evidence/SKILL.md)　`$manuscript-claim-evidence` 根据[结果表和相关工作]写出最强可支持主张、最近工作、关键差异和不可声称的结论。每条主张附实验编号。

8. [摘要](../skills/paper-abstract-writing/SKILL.md)　`$paper-abstract-writing` 从[全文]提取问题、现有缺口、方法、主要结果与限制，拟两版[字数]摘要。逐项回查数字、比较对象和测试条件。

9. [引言](../skills/paper-introduction-writing/SKILL.md)　`$paper-introduction-writing` 为[研究问题]写四段引言提纲，每段给出中心句、证据和过渡句。标记需要文献支持的缺口，避免把未检索写成无人研究。

10. [方法](../skills/paper-methods-writing/SKILL.md)　`$paper-methods-writing` 把[代码和实验配置]整理成方法段。先列输入输出与符号表，再写处理步骤，把实现与文稿冲突处单列。

11. [结果](../skills/paper-results-writing/SKILL.md)　`$paper-results-writing` 读[实验表]，分别写观察、可能解释和替代解释。核算绝对变化与相对变化，没有统计依据时不用显著一词。

12. [审稿回复](../skills/paper-rebuttal-response/SKILL.md)　`$paper-rebuttal-response` 把[审稿意见]拆成可回答的问题，逐条列回应、证据、修改位置和待做实验。将已完成与计划中的修改分开。

## 科研绘图

13. [总览图](../skills/paper-framework-figure/SKILL.md)　`$paper-framework-figure` 根据[摘要和方法]给出问题驱动与数据流驱动两版 Figure 1。写清读图顺序、视觉焦点、模块标签和可删细节。

14. [架构图](../skills/architecture-diagram/SKILL.md)　`$architecture-diagram` 将[模型说明]变成节点与连线表。区分训练和推理，标明每条边传递的对象，检查是否出现正文没有的模块。

15. [数据图](../skills/scientific-data-plot/SKILL.md)　`$scientific-data-plot` 根据[CSV 和研究问题]选图，说明横纵轴、单位、分组、重复次数和误差定义。给出可复现绘图脚本及对应数据列。

16. [案例图](../skills/qualitative-comparison-figure/SKILL.md)　`$qualitative-comparison-figure` 从[案例集]选典型成功与失败样本，按输入、基线、本文方法、参考答案并列，说明选择依据和可能的选择偏差。

17. [生图描述](../skills/scientific-image-prompt/SKILL.md)　`$scientific-image-prompt` 以[参考图]的布局、线宽和配色为参考，按[方法]重新设计。输出画布比例、区域位置、精确标签和禁止新增元素，文字单独列出便于编辑。

18. [缩印检查](../skills/figure-publication-check/SKILL.md)　`$figure-publication-check` 按[目标栏宽]审阅[图稿]，标出难辨文字、交叉连线、颜色依赖和图注缺失，逐项给出修改位置与操作。

## PPT

19. [论文组会](../skills/paper-lab-meeting-slides/SKILL.md)　`$paper-lab-meeting-slides` 将[论文]组织成[分钟数]分钟的组会报告，为每页给出结论式标题、原图编号、讲解要点和时间，留出讨论时间。

20. [开题答辩](../skills/research-proposal-defense-slides/SKILL.md)　`$research-proposal-defense-slides` 将[开题书]拆成待解决问题、已有基础、研究路线、验证方式和风险预案。明确标注已完成与拟开展内容。

21. [模板复用](../skills/research-slide-template-reuse/SKILL.md)　`$research-slide-template-reuse` 先分析[模板和样例]的母版、边距、标题层级和图表风格，再将[新论文]逐页匹配到版式。列出需补素材。

22. [图表重绘](../skills/research-slide-chart-redraw/SKILL.md)　`$research-slide-chart-redraw` 根据[结果表]制作可编辑演示图表，保留源数值与单位。每页突出一个比较，标明无法还原的数据。

23. [讲稿压缩](../skills/research-talk-script/SKILL.md)　`$research-talk-script` 把[逐页讲稿]压到[时长]，给出逐页时间、口头过渡句和可移入备份页的细节。保留关键反例和限制。

24. [答辩预演](../skills/research-defense-qa/SKILL.md)　`$research-defense-qa` 从[幻灯片]提出八个可能的追问，覆盖贡献、基线、公平性和局限。给出简答、证据页码及需补充的备份页。


## 其他方向

文献、实验和基金的入口见[分类目录](catalog.md)。每个方法的 `agents/openai.yaml` 还提供了一条独立的默认提示词。
