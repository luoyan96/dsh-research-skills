# 引言（Introduction）

引言建立实验的必要性。读者读到研究问题时应已经知道实际决策、普通指标为何不够、最近邻做到了什么，以及哪种对照会把两种解释分开。先在草稿旁回答“谁作决定、会混淆哪两种结果、什么变化能区分、此后该多记录什么”。随后按证据出现的顺序写。以下是可展开为五至六段的安排，短稿可合并同一功能的内容。

## 段落工作表

| 段落 | 句子顺序 | 证据与交接 |
|---|---|---|
| 1．场景与决策 | 首句用具体的输入和动作引入任务。第二句指出真实目标或约束，例如必须查证、延迟或只能使用有限访问。末句点出当前如何判定成功。 | 场景与现行做法有来源时就地引用。段末留下一个读者能代入的决定。 |
| 2．最小反例 | 先写共享请求和模型能见到的记录，再只改一个条件。说明两个版本下分别可推出什么、若执行同一动作各有哪些后果。末句解释旧指标在哪里无法区分。 | 真例须回到原输入和状态。教学例标为示意，图中分开可见记录和后台真值。两条路径并排放，变量变化用文字说明。 |
| 3．近邻与缺口 | 给最接近的两三条路线各写一句实际能力。再点出还缺哪种受控比较、轨迹或判定时间。末句落到一个可以回答的科学问题。 | 每项能力回查论文或实现；引言只保留能导出设计的两三处差异，维度表和文献证据留给相关工作。 |
| 4．问题与设计 | 每个主要研究问题用能被一个对照回答的问句。紧接着说明配对单位、固定项、操纵项、何时记录以及评分对象。 | 读者要能用一句话预测方法如何做出对照、实验如何检验。总览图在这里说明构建、运行和独立评分如何相接。 |
| 5．答案与贡献 | 先说主要观察，再列资源新增能力、实证发现或经验证干预中确有证据的几项。每项给比较、量级或范围。可用平行的短标题。 | 每一项都要有一处正文支持。正文能解释的结果细节不必在这里重报。 |

两个研究问题若需要不同对照，可将第四段拆为两段。短稿可把反例放进首段，将证据接近的路线收在同一段。引言里的图例只强调决定如何分岔，总览留给方法如何贯通，两图使用一致的变量和术语。

## 完整引言骨架（英文示意）

以下以虚构的发布工单为例。第三段示范如何对比已有研究，真实稿中须依据核验过的论文说明各自的能力并补上引文。

**第一段，落到发布决定**

> A language agent handling a release request must determine whether the requested item is approved before making a change. An approval lookup can establish that fact, but it adds to the cost of resolving the request. An evaluation that records completion and the number of calls can show whether the work was done and how many calls it took.

首句定义任务，次句写代价，尾句概括评测者已有的量。此时读者能推想为什么有人会想少发起查询。

**第二段，展示一次决定如何分岔**

> Consider a request to release item A and a record that lists A and B beside one approval entry. If the record assigns the approval to A, the agent has evidence to release it. If the record assigns the approval to B, the same request leaves A’s status unresolved. In the latter case, releasing A can yield a correct final state when the registry independently lists A as approved, even if the agent never opened the registry. Completion alone conceals the difference between these two evidence paths.

此段只改变审批归属。第三句交代从可见材料可推出什么，第四句用一个合法的独立后台状态解释结果。展示相反后台状态会导致什么后果时，应把两个状态写成条件情景。

**第三段，定位最近的两类工作**

> Outcome-based task evaluations can check whether a requested change was completed. Trace-based evaluations can record the calls made during execution. The question for release decisions is whether the record establishes approval for the target, and whether the agent obtained that evidence before acting when the record leaves it unresolved.

真实稿应选已核验的近邻，具体说明哪类轨迹能看到对象和时间。现有工作若已覆盖这一指标，把缺口收紧到可配对的证据条件、现有结果未回答的现象或新的应用范围。

**第四段，给研究问题和识别设计**

> We ask whether a lookup fee changes the frequency of target checks differently when approval is established by the record and when it is unresolved. We also ask how often a fee changes the evidence path when the final outcome remains correct. For each request case, we hold the initial state, the agent configuration and the available tools fixed across fees. We record the target and time of completed lookups and score the final state against an independent event log.

第一问的对照在证据条件间比较收费引起的降幅。第二问需要追踪同一实例的两个运行。末句用可记录的事件交代如何连接数据构建与结果。

**第五段，先交答案再落贡献**

> The fee reduced the share of runs whose first lookup targeted the requested item by 28 percentage points when the record established approval status and by 13 points when it left approval unresolved. In 12 of 100 matched cases with unresolved approval, both outcomes were correct, and only the free run verified the target before acting. The benchmark makes these comparisons possible by pairing fees within each case and scoring evidence acquisition and completion separately.

例中的两项发现分别依赖分层对照和转移记录。若证据只够支持一个发现，收束为一项。只有结果已在相同设置下验证的干预才可作为实证方法贡献。

## 从宽泛缺口改到可论证差异

原句

> Prior work overlooks the need for reliable and efficient agents.

改写

> In a release task, a correct final state can follow either an approval check or an unchecked action. The comparisons below test whether the frequency of these paths changes when the approval lookup carries a fee.

改写提出用得上的区分。要直接评价某篇近邻时，另写一句它实际可观察的动作和时间，再说本研究新增的比较。

## 按研究类型调整重心

- **基准稿**。最小例说明旧指标合并什么，新基准给什么观察量，代表性基线揭示何种区别。
- **实证稿**。以可冲突的解释或复现失败开篇，尽早给能区分解释的控制。将探索性发现按其生成次序如实说明。
- **方法稿**。最小例暴露基线失败条件，并解释拟引入的机制为何针对该条件。对应主比较、消融或压力测试。
- **数据集稿**。从目标资料应覆盖的对象、语言或时间点出发，用一个遗漏或划分泄漏的实例点出代价。介绍采样、标注和留出设计怎样补足这一用途。

## 现稿复核

- 依次摘出每段第一句。能否读出“任务 → 盲区 → 缺口 → 对照 → 答案”？必要时把段落重新排序，优先处理断裂处。
- 给最小例画出一栏可见输入、一栏隐藏事实。有没有让模型提前知道答案，或在一次配对中同时改变两个因素？
- 最接近的工作若也放进这个例子，会得到什么记录？本文多出的记录或比较能直接支持哪项主张？
- 贡献表里每条能否指向不同证据？计算同一差值的绝对量、百分比和显著性只回答一次科学问题。
