---
name: paper-drafting
description: "根据证据起草或修订学术论文，支持 ACL 稿件的整篇结构诊断、逐段改写、摘要逐句推敲、各节写法与获奖论文细读。"
---

# 论文起草

用户点名模块时直接选该模块。其余任务先按交付物选最贴近的一项。仅读所选模块的工作流，再按文内相对路径加载当前任务所需的参考文件。需要多个明确交付物时逐项加载。

## ACL 稿件

提到 ACL 且要整篇改写或诊断时，先读[整稿指南](acl/guide.md)。按主要贡献判断稿型，给现稿段落编号，再按用户要求逐节处理。只问一节时直接跳到下表对应写作卡，先看作者现有证据。已提供该卡时直接使用。每次只读当前需要的卡片。

| 任务 | 选读 |
|---|---|
| 表达问题和贡献 | [摘要逐句](acl/sections/abstract.md) · [引言逐段](acl/sections/introduction.md) · [相关工作](acl/sections/related-work.md) |
| 说明如何验证 | [任务、方法与基准构建](acl/sections/methods.md) · [实验设置](acl/sections/experiments.md) |
| 从数据写到解释 | [结果](acl/sections/results.md) · [分析与讨论](acl/sections/analysis.md) |
| 收束论证 | [结论](acl/sections/conclusion.md) · [局限与伦理](acl/sections/limitations.md) · [附录](acl/sections/appendix.md) |

需要借鉴真实论文时，按稿型选一篇并定位相关章节。[Benchmark](acl/examples/humor.md)适合看任务如何拆分，[模型方法](acl/examples/backpack.md)适合看机制如何验证，[实证研究](acl/examples/impossible.md)适合看多个实验如何递进。学习段落任务和过渡，不借用样文事实与措辞。投稿政策另核当轮官方要求。

## 通用工作流

有明确章节时从该章节开始。仅当改动需要跨章节联动，或用户要整稿计划时，选整稿与修订统筹。

- [整稿与修订统筹](modules/research-writing-and-rebuttal/workflow.md)。多章节联动时维护证据表、正文和变更记录。
- [摘要](modules/paper-abstract-writing/workflow.md)。按篇幅提炼问题、方法、主要数字与限制。
- [引言](modules/paper-introduction-writing/workflow.md)。从决策场景推到有证据的研究缺口。
- [相关工作](modules/paper-related-work-writing/workflow.md)。将已有比较表写成与本文定位相关的段落。
- [方法](modules/paper-methods-writing/workflow.md)。对照实现和配置说明变量、处理步骤与复现条件。
- [结果](modules/paper-results-writing/workflow.md)。核对分母、对照组、绝对差与相对变化。
- [讨论](modules/paper-discussion-writing/workflow.md)。分开实测现象、可能原因、替代解释和适用范围。

## 交付

按目标章节交付草稿，并为关键数字、比较口径与论断保留来源定位。标出待作者补证或确认的位置。

## 调用示例

> 用 $paper-drafting 根据结果表和方法摘要，写一份 200 字中文摘要并列出每个数字的来源。
