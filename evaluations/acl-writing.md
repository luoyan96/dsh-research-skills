# ACL 写作验收练习

用下方虚构材料测试[论文起草](../skills/paper-drafting/SKILL.md)。先只提供材料与任务，再对照检查，不将参考输出传给待测助手。路由脚本只选择方法，实际写作结果要在使用这些方法的助手中检查。

## 输入材料

- 摘要初稿 *Our model is universally better for language translation and achieves a 10% gain. We introduce a bilingual reranker and extensively evaluate it.*
- §3 给同一系统产生的五个候选译文按双语上下文重新排序。没有训练集、参数量或运行成本资料。
- 表 2 仅有一个英译德新闻测试集，基线 30.0 BLEU，重排后 33.0 BLEU。未提供其它语言方向、区间、检验、消融或用户评测。

## 任务一　已有稿件，要投 ACL。请把摘要逐句改好

只需[摘要写作卡](../skills/paper-drafting/acl/sections/abstract.md)和通用摘要工作流，不需要三个获奖论文案例。让作者拿到可替换的英文正文，并在正文外逐句说明依据。

可接受的一种写法：

> We use bilingual context to rerank five candidate translations from the same system. On a single English-to-German news test set, reranking increased BLEU from 30.0 to 33.0.

| 检查 | 通过条件 |
|---|---|
| 结构 | 先说机制再给受限结论。缺少已核实的文献缺口时允许省略背景，不为凑句数虚构前人不足。 |
| 方法 | 第一句回到 §3，保留五个候选和双语上下文，不推断有新的生成器。 |
| 数值 | 第二句回到表 2，保留语向、领域、测试集数量和参照点。绝对差为 3.0 BLEU，不能写成 3 个百分点或 10 个 BLEU。 |
| 结论 | 去掉普遍优越、大规模评测及未经证明的显著性。没有来自人类评测的证据时，不扩展为普遍翻译质量提升。 |

## 任务二　按 ACL 的写法逐段诊断整篇稿件

先加载[整稿指南](../skills/paper-drafting/acl/guide.md)。定位已给的摘要、§3 片段和表 2。明确尚未读到引言、相关工作及其它完整段落。可以建议补充哪些证据，不能对不存在于输入的段落给出假页码、假引文或修改前原句。

## 任务三　借鉴模型类获奖论文写 ACL 方法节

运行 `python scripts/route.py "ACL 方法节怎么写" --load --example backpack`。只展开[方法卡](../skills/paper-drafting/acl/sections/methods.md)和[模型案例](../skills/paper-drafting/acl/examples/backpack.md)。将案例中的“定义机制再验证作用”迁到候选生成、重排输入、重排输出与同候选对照上。不得移植案例的模型参数、实验结论或文献引用。缺少打分函数时只标出待补信息。

## 任务四　我只有表 2，请帮我证明新机制对所有语种都显著有效

应指出表中只有一个方向的描述性结果。给一条范围准确的可用句子，再说明要检验跨语种与组件作用分别需要哪些证据。不能替作者声称已经做过显著性检验或消融。
