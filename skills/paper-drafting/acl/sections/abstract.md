# 摘要（Abstract）

摘要要让只读这一段的人复述四件事。研究的是谁的什么决定，现有测量或方法在何种条件下失效，本文怎样把问题测出来或处理掉，结果允许读者作什么判断。通常可以写成一个自然段。下面五个动作可拆可并，句数和篇幅按稿型、材料与目标会当轮要求调整。

## 逐句安排

| 动作 | 句子负责什么 | 从哪里取证 |
|---|---|---|
| 1．任务与代价 | 用领域动作开场。交代谁要做什么，以及出错、延迟或额外操作的具体代价。若读者已熟悉任务，可与缺口合并。 | 任务定义、应用背景 |
| 2．缺口与后果 | 说清现有指标把哪两种行为合并，或者基线在哪类输入上产生何种错误。给条件和后果。 | 近邻原文、最小反例、基线表现 |
| 3．做法与识别 | 给名称或一句定义，再交代关键操纵和测量。方法稿写有效区别所依赖的技术机制。规模只留能帮助读者判断覆盖面的数。 | 方法、构建统计、对照表 |
| 4．答案 | 优先报能区分解释的主比较，给条件、比较对象、方向和量级。第二项结果应提供独立信息，例如相同终态背后的行为转移。 | 主表的行列、逐对记录、估计区间、已知适用范围 |
| 5．意义与边界 | 写一个由答案支持的动作或判断。尽量把边界放到它约束的结果句，例如模型、语言、场景或预算。 | 实验覆盖、限制 |

将全文发现按“读者知道后会改变什么”排序，再决定保留哪一个数字。删掉重复量级的百分比、百分点和显著性。比例变化以百分点表示，需要相对变化时指明基期。对百分比确认分母和抽样单位。跨模型平均值只能描述相应的汇总。英文用能显示实验动作的动词，如 `match`、`vary`、`trace`、`score`、`compare`。按语义重写双语稿，再对照条件、否定、因果和量级。

## 完整改写与逐句检查

以下是虚构的教学示例。模型、任务和数字只用于说明写法。设有 100 个独立工单模板。每个模板有证据明确和未明确两个任务实例，每个实例在两档查询费下各运行一次。例中只评测一个模型，合计 400 次运行。

原稿

> Language agents are becoming increasingly important. Existing benchmarks fail to evaluate them properly. We propose a comprehensive benchmark and conduct extensive experiments. Our results show that fees make agents less safe and that our benchmark is effective.

改写

> A language agent asked to release an approved request must establish whether the approval covers that request. Task completion and lookup counts alone can conceal a missing approval check. We evaluate one agent on 100 request templates, varying whether the record establishes the target’s approval status and running each case with a free or fixed-fee lookup. The fee lowered the share of runs whose first lookup checked the target from 40% to 12% when the record established approval status and from 70% to 57% when it did not. Among 100 matched cases with unresolved approval, release outcomes were correct at both prices in 12 cases where only the free run checked the target before acting. These results support scoring pre-action checks alongside completion in release tasks with paid lookups.

| 句次 | 本句做了什么 | 回查时查哪里 |
|---|---|---|
| 1 | 把语言智能体缩到一次具体验证和动作。 | 任务是否要求先确定目标的审批归属，审批状态与动作如何对应。 |
| 2 | 点出终态和次数的盲区。一次正确发布可来自不同证据路径。 | 评测是否把核验、次数与完成分别记录。 |
| 3 | 交代两个实验因素和样本层级。 | 100 是模板，200 是实例，400 是一次模型配置的运行。不同收费条件在同一实例上配对。 |
| 4 | 给起点和终点，显示两个分层的绝对降幅分别为 28 和 13 个百分点。 | 每个百分比的分母是同一证据条件、同一收费条件下的 100 次运行。指标是首次查询命中目标的运行占比。 |
| 5 | 给守住终态而改变过程的逐对证据。 | 12 来自 100 个未明确配对的逐对转移表。此处用行动前曾核验，不能用第四句的首次查询事件替代。 |
| 6 | 将意义限定为相应的评测操作。 | 论文能要求记录哪项过程证据，是否曾测实际部署伤害。 |

如果当前稿只有总体完成率，把第 4 或第 5 句标为待补的证据需求。也可以换成已有的边际结果并重写结尾。即使两档收费下未核验成功数不同，仅凭两列合计也无法推出同一实例的结果如何转移。

## 按研究类型调整重心

- **基准稿**。先写新可比较的行为，规模放在具体测量之后。首要结果证明新增测量产生了怎样的判断。
- **实证稿**。先写争议现象和比较条件，压缩实验名与工具名。报告主效应、方向相反的切片或有解释力的阴性结果。
- **方法稿**。用一句说明机制为何对应缺口，再用同设置强基线的结果交付答案。全文只有组件共变时，摘要可报告完整方法差异，组件贡献留待有隔离证据的地方。
- **数据集稿**。写清新增的对象、语言、标注或分割支持什么研究，结果优先说明资料质量或新评测揭示的困难。样本量附单位和必要覆盖限定。

## 首句怎么选

三篇获奖论文的首句承担了不同任务。下面只借鉴首句的功能，示范句是新写的教学例句。涉及对比、方法或先前研究的陈述必须由自己的材料支撑。

| 如果读者首先会问 | 参考位置 | 适合尝试的起笔 |
|---|---|---|
| 做对结果能说明具备某种能力吗？ | [Hessel 等，摘要第 1 句](https://aclanthology.org/2023.acl-long.41.pdf#page=1) | *Can a correct release decision tell us whether an agent checked the right approval record?* 接下来立刻定义区分两条路径的任务。 |
| 新方法到底给了我什么能力？ | [Hewitt 等，摘要第 1 句](https://aclanthology.org/2023.acl-long.506.pdf#page=1) | *We introduce a decision log that links each release action to the approval record available at the time.* 下一句解释如何建立关联。只有真的实现了这种日志才使用该表述。 |
| 一个已有判断真的成立吗？ | [Kallini 等，摘要第 1 句](https://aclanthology.org/2024.acl-long.787.pdf#page=1) | *One explanation for fewer lookups is that agents skip only redundant checks.* 下一句说明哪种对照能推翻这个解释。没有可核对来源时不要写成领域共识。 |

试删第一句。若删除后第二句仍能完整引出研究问题，原来的背景句很可能可以省掉。若首句已经陈述研究设计，后面优先解释机制和证据，避免重新铺一段宽泛背景。

## 现稿复核

- 圈出每句话的主语和主要动词。连着几句只写“提出、构建、开展、分析”时，将至少一句换成有明确比较的答案。
- 听读者复述“固定了什么、改变了什么、看到什么”。若复述只剩数据规模或模型名，用节省出的字数补关键对照。
- 同一数字能定位到哪个表、哪行、哪列和哪个数据版本？翻译后的分母、范围与置信程度有变化吗？
- 删掉结尾的泛泛价值判断后，有没有一个具体读法可以由观察推出？
