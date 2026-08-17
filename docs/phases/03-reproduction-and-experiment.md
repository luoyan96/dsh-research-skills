# 阶段 3：论文复现与实验

## 目标

定义 `reproduce-paper`、`experiment` 两个受审批约束的流程，使实验成为可复现 Artifact 而不是聊天文本。

## 任务

1. 复现流程：论文/官方代码识别、仓库分析、环境与数据检查、最小运行、正式复现、结果对照与报告。
2. 实验流程：假设、变量、baseline、数据集、指标、预算、命令、审批、执行、分析、结论。
3. 明确高风险操作必须等待用户批准：安装依赖、下载大文件、访问私密数据、GPU/付费资源、删除或覆盖数据。
4. 固定实验产物：`experiment.json`、`hypothesis.md`、`environment.json`、日志、`metrics.json`、`result.md`。
5. 将失败、超时、未复现和不可比结果记录为有效结果，禁止捏造指标。

## 验收

在没有用户审批时流程止于计划；执行后报告包含代码版本、命令、参数、环境、数据集、日志和原论文对比依据。

## 给代码 AI 的 Prompt

```text
在 dsh-research-skills 实现阶段 3 的 reproduce-paper 和 experiment Skills。不要实现容器、Shell 或下载逻辑；只定义与插件工具协作的 SOP。

请为每个 Skill 写清审批边界、输入、工具调用意图、Artifact 清单、失败处理和验收标准。实验必须先产出可供用户确认的计划，获得批准后才允许调用 experiment_run。严格记录 code revision、command、parameters、environment、dataset、stdout、stderr 和 metrics 的来源。未复现不是失败的文本生成场景，必须写成结构化结论。加入一份“未获批准不可执行”的样例。
```
