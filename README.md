# DSH Research Skills

面向科研工作流的可组合 Agent Skills。它们不是泛泛的“科研建议”，而是带输入契约、固定产物、证据追溯、失败路径与质量门的可执行 SOP。

本仓库只定义工作流；论文搜索、PDF 解析、引用核验、Artifact 存储、统计计算与实验执行由配套的 `dsh-research-plugins` 提供。Skill 永远以插件的当前 tool schema 为准，不复制或臆造实现。

## 包含什么

| Skill | 用于 | 核心交付物 |
|---|---|---|
| [`paper-search-pro`](skills/paper-search-pro/SKILL.md) | 选题摸底、找论文、建立阅读库 | 去重文献库、检索日志、排序简报、可选 HTML/BibTeX |
| [`systematic-literature-review`](skills/systematic-literature-review/SKILL.md) | SLR、scoping review、注释书目、方法比较 | protocol、筛选日志、研究表、主题化综述 |
| [`academic-paper-review`](skills/academic-paper-review/SKILL.md) | 论文精读、内部审稿、投稿前诊断 | 带证据定位的审稿报告、问题分级、修订建议 |
| [`hypothesis-research-loop`](skills/hypothesis-research-loop/SKILL.md) | 探索研究方向、决定下一步实验 | 假设树、最小判别实验、不可篡改研究日志 |
| [`statistical-result-analysis`](skills/statistical-result-analysis/SKILL.md) | 分析 CSV/JSON/实验日志、比较方法 | 数据审计、统计方案、效应量/区间、结果报告 |
| [`research-writing-and-rebuttal`](skills/research-writing-and-rebuttal/SKILL.md) | 中英文学术写作、修稿、审稿回复 | 证据图谱、草稿/改动日志、response matrix |
| [`research-thesis`](skills/research-thesis/SKILL.md) | 将研究点子变成可证伪的主张 | 研究论题、claim register、go/no-go 决策 |
| [`novelty-red-team`](skills/novelty-red-team/SKILL.md) | 主动攻击创新性与近邻重叠 | novelty memo、claim delta、pivot 建议 |
| [`experiment-matrix`](skills/experiment-matrix/SKILL.md) | 将论文主张变成最小判别实验 | claim-to-evidence 实验矩阵、预算和审批请求 |
| [`iclr-red-team`](skills/iclr-red-team/SKILL.md) | ICLR 类投稿前的模拟审稿与合规检查 | 严重度分级问题、修复计划、投稿就绪状态 |

## 快速开始

将 `skills/` 下需要的目录安装或复制到你的 Agent Skills 目录，然后直接用自然语言触发。例如：

```text
使用 paper-search-pro：找 2022–2026 年小语言模型校准相关论文，
中英文学献都要，给我一份适合硕士论文背景章节的排序简报。
```

```text
使用 hypothesis-research-loop：探索一种降低检索增强模型幻觉的方法。
先给出可证伪的竞争假设和最小实验；任何下载或 GPU 执行前必须等我批准。
```

## 设计原则

- **证据优先**：不虚构论文、DOI、页码、统计量、实验结果或期刊政策。
- **产物可追溯**：重要文件由 `artifact_save` 保存，并使用统一的 [Artifact front matter](templates/artifact.md)。
- **先计划，后执行**：安装依赖、下载、私有数据、GPU/付费资源、长任务、删除或覆盖均需明确批准。
- **失败也要记录**：无结果、解析失败、未复现、空结果、超时或负结果都应成为结构化产物。
- **统计看设计**：根据配对、重复测量、样本单位和假设选择方法，不按“指标名称”机械套检验。

## 目录

```text
skills/        # 十个可单独安装的 Skill
templates/     # Artifact 和 Skill 共享模板
fixtures/      # 成功与边界回归场景
evaluations/   # 行为评测矩阵
docs/          # 治理与分阶段设计材料
```

## 开发与验收

新增 Skill 时，从 [Skill 模板](templates/SKILL.md) 开始，并提供至少一个成功 fixture 和一个拒绝/降级 fixture；再登记到 [评测矩阵](evaluations/matrix.md)。

本地最低检查项：

1. `SKILL.md` 具有合法的 `name` 与 `description` front matter。
2. 所有内部链接可解析，`agents/openai.yaml` 与 skill 名称一致。
3. 每个关键事实可指向 source/artifact ID 与 locator。
4. 所有有副作用的执行路径都在用户批准之后。

详见 [治理说明](docs/governance.md) 和 [评测矩阵](evaluations/matrix.md)。

## 状态

当前版本聚焦 AI/ML、工程与一般实证研究的通用科研步骤。领域专用的报告规范、数据访问政策和期刊投稿要求必须作为项目上下文或外部可验证来源提供。
