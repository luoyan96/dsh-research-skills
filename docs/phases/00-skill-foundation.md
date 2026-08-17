# 阶段 0：Skill 基线与治理

## 目标

建立所有科研 Skill 共用的目录约定、输出格式、证据规则与离线评测骨架；本阶段不实现真实科研功能。

## 任务

1. 建立 `skills/<skill-name>/SKILL.md` 目录约定，以及每个 Skill 的 `examples/`、`fixtures/` 可选目录。
2. 编写 Skill 模板：名称、触发条件、适用/不适用范围、必需输入、允许工具、步骤、产物、失败处理、质量门。
3. 定义统一产物 front matter：`artifact_id`、`project_id`、`type`、`created_at`、`sources`、`status`、`schema_version`。
4. 定义证据规则：事实性结论必须附来源 ID；没有足够证据时必须标注“不确定”，不能补造文献、数据、页码或实验结果。
5. 建立每个 Skill 至少一个成功样例和一个拒绝/降级样例，并增加人工可读的检查清单。

## 不做

- 不实现搜索、PDF 解析、引用验证或文件写入工具。
- 不把 API key、网络访问逻辑或业务代码写进 `SKILL.md`。

## 验收

- 任意新 Skill 能复制模板后完成定义，无需另行猜测格式。
- 样例能验证触发边界、产物路径与来源字段。
- 所有模板明确要求使用 `artifact_save` 保存重要产物。

## 给代码 AI 的 Prompt

```text
你正在 D:\deepseek-agent\dsh-research-skills 实现阶段 0。只创建 Skill 治理与评测骨架，不实现任何联网或 Harness 插件代码。

请完成：
1. 创建 docs、skills、templates、fixtures 目录；
2. 写一个可复用的 SKILL.md 模板，包含触发条件、边界、输入、允许工具、步骤、产物、失败处理和质量门；
3. 定义 Markdown Artifact front matter 规范和证据引用规范；
4. 为一个占位示例 Skill 提供成功和拒绝样例；
5. 写 README，说明本仓库只管理科研 SOP，不实现确定性工具。

约束：不杜撰 DeepSeek Harness API；工具名称只引用已有契约中的 paper_search、paper_fetch、paper_parse、citation_verify、artifact_save。提交前检查所有 Markdown 链接和路径。输出变更摘要、文件树及验收方式。
```
