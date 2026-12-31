# Skill governance

This repository defines scientific SOPs, evidence rules, artifacts, and evaluations. Deterministic search, parsing, downloading, citation validation, storage, and execution belong to `dsh-research-plugins`; do not duplicate their implementation or invent their schemas here.

All saved Markdown artifacts use [the shared front matter](../templates/artifact.md). A source record includes a stable source/artifact ID and a plugin-provided locator. Claims without adequate evidence are explicitly uncertain. Approval-required actions include installs, downloads, private-data access, paid/GPU resources, long jobs, and deletion or overwrite.

Create a new skill from [the template](../templates/SKILL.md), add a positive and a boundary/blocked fixture, then add its cases to the evaluation matrix.

## 分类与维护

先在[目录](catalog.md)查同一交付物。仅换角色、语气、行业例子或输出语言时，优先给已有方法补一条示例。若任务需要不同的输入证据、操作步骤和验收标准，再拆为专项。保留已有调用名，避免旧项目失去入口。

每个目录都应能单独复制。入口要链接其所需的本地参考文件。提示词中的调用名与目录名保持一致。引用个人经验时写明来源与适用条件，示例使用虚构或脱敏材料。第三方资源先记录来源，确认许可后再决定是否引入文件。

变更后同步[目录](catalog.md)、[评测矩阵](../evaluations/matrix.md)和 README 的统计。评测文件分别以“## 成功”和“## 边界”列出输入与可观察的预期行为。用 `python scripts/validate_skills.py` 检查结构，再选取受影响的样例和最容易混淆的相邻任务，核对实际输出。
