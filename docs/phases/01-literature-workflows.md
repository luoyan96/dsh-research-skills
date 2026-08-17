# 阶段 1：文献调研与论文精读

## 目标

实现 ResearchOS 0.1 的两个核心 Skill：`literature-review` 和 `paper-reader`。产物必须可追溯到论文元数据、解析片段或页码。

## 任务

1. 编写 `literature-review`：澄清问题 → 搜索策略 → 多轮检索 → 去重/筛选 → 分类 → 选取核心论文 → 综述与证据表。
2. 编写 `paper-reader`：问题、动机、方法、实验、局限、可复现性、与 Project 的关系和待验证问题。
3. 规定调用顺序和输入输出：`paper_search`、`paper_fetch`、`paper_parse`、`artifact_save`。
4. 定义固定产物：`papers/library.json`、`notes/literature/literature-review.md`、`notes/paper-reading/<paper-id>.md`。
5. 加入“证据不足、无法下载、PDF 无法解析、搜索无结果”的降级路径。

## 质量门

- 综述中的关键结论都能指向 Paper ID 和支持证据。
- “核心论文”有明确筛选理由，不能只由模型主观挑选。
- 论文笔记必须区分作者主张、实验观察与 Agent 推断。

## 验收

对给定研究问题，Skill 能生成搜索计划、带来源的论文库、至少三篇结构化笔记和一份含证据表的综述；无数据时只输出检索失败报告，不生成假论文。

## 给代码 AI 的 Prompt

```text
你正在实现 dsh-research-skills 阶段 1。创建 literature-review 与 paper-reader 两个 Skill；它们是 Markdown SOP，不是 TypeScript/Python 工具实现。

请严格以阶段 0 的模板和证据规范为基础。每个 Skill 要写明：何时触发、何时拒绝、所需 Project 上下文、仅可使用哪些研究工具、逐步工作流、产物路径、front matter、失败/降级策略和质量门。为每个 Skill 提供一个最小 fixture 与期望产物摘要。

文献调研必须保存 papers/library.json 和 literature-review.md；论文精读必须保存独立 paper note。任何关键结论要保留 source id、支持位置和可信度。不要实现或假设未定义的工具参数；需要参数时在文档中标注“以插件 schema 为准”。最后运行 Markdown 链接检查并报告结果。
```
