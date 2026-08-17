# 阶段 2：研究空白分析

## 目标

将已有文献库和论文笔记转为可审计的候选研究空白，禁止用“语言模型直觉”冒充新颖性结论。

## 任务

1. 创建 `research-gap` Skill，输入仅限 Project、论文库、已保存笔记和已有 Artifact。
2. 为每个候选 Gap 输出：已知工作、缺失点、相反/限制证据、假设、最小验证实验、难度、风险和新颖性置信度。
3. 规定新颖性措辞：只能称“待验证的候选空白”，除非检索范围和证据足够支撑。
4. 保存 `notes/ideas/research-gap.md` 和结构化候选清单。
5. 对证据冲突、覆盖不足、无法比较方法等情况要求降级为“需要更多调研”。

## 验收

每个 Gap 至少关联两项相关证据；能明确列出搜索覆盖的限制；没有论文库时拒绝输出 Gap 而是要求先运行文献工作流。

## 给代码 AI 的 Prompt

```text
在 dsh-research-skills 中实现阶段 2 的 research-gap Skill。它只能消费已保存的 Project、Paper Library、Paper Notes 和 Literature Review，不能自行编造证据。

请使用阶段 0 模板，提供可执行 SOP、产物 schema、来源追踪字段、冲突证据处理和拒绝条件。每个候选必须含 existing work、missing piece、evidence for、evidence against、hypothesis、minimum experiment、novelty confidence 与 limitations。若证据不足，产物必须写“需进一步检索”，而非给出确定创新结论。提供一个正例与一个资料不足的反例。
```
