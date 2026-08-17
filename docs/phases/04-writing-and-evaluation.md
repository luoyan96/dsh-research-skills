# 阶段 4：论文写作与工作流评测

## 目标

实现证据优先的 `paper-writing`，并用固定评测集检查所有科研 Skill 是否正确触发、遵循边界、保存产物并如实处理不确定性。

## 任务

1. 编写 `paper-writing`：大纲、章节草稿、引用插入、事实核对、人工审阅点和导出准备。
2. 所有数字、图表、方法和引用只可来自已保存 Artifact；调用 `citation_verify` 后才能进入 `references.bib`。
3. 定义写作产物与章节级 evidence map。
4. 建立 Skill 评测矩阵：触发、边界遵循、工具顺序、来源追溯、Artifact 保存、拒绝幻觉。
5. 对每个 Skill 建立回归样例，记录预期行为而不是仅比较自然语言全文。

## 验收

写作草稿中每个引用可回溯到验证记录；每个实验数字可回溯到实验 Artifact；评测可发现无依据引用或跳过审批的流程。

## 给代码 AI 的 Prompt

```text
在 dsh-research-skills 实现阶段 4。创建 paper-writing Skill 与轻量、可本地运行的 Skill 评测规范/fixture，不实现 LaTex 编译或引用查询服务。

paper-writing 必须只使用已保存的 Artifact 作为事实来源；要求章节级 evidence map，并在 citation_verify 成功前禁止写入正式 references.bib。评测需覆盖触发、边界、来源、Artifact、审批和拒绝幻觉六类行为。为每个现有 Skill 添加至少一个回归场景。不要用“回答是否优美”作为唯一标准。输出如何运行评测和如何添加新 Skill 的说明。
```
