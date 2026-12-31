# DSH Research Skills

70 个可单独使用的科研 Skill，按交付物分为七类。每个目录包含工作步骤、配套参考文件和默认调用提示词。

**[浏览 70 个专项方法](docs/catalog.md)** · [24 条可复制提示词](docs/prompts.md) · [18 份角色工作说明](docs/roles.md) · [材料来源与外部项目](docs/sources.md)

| 方向 | 数量 | 常用入口 |
|---|---:|---|
| 论文写作 | 15 | [基准论文叙事](skills/benchmark-paper-writing/SKILL.md) · [摘要](skills/paper-abstract-writing/SKILL.md) · [审稿回复](skills/paper-rebuttal-response/SKILL.md) |
| 专利与软著 | 10 | [发明点挖掘](skills/patent-invention-mining/SKILL.md) · [技术交底](skills/patent-technical-disclosure/SKILL.md) · [软著材料](skills/software-copyright-preparation/SKILL.md) |
| 科研绘图 | 12 | [论文总览图](skills/paper-framework-figure/SKILL.md) · [实验数据图](skills/scientific-data-plot/SKILL.md) · [科研生图提示词](skills/scientific-image-prompt/SKILL.md) |
| 科研汇报与PPT | 10 | [论文组会](skills/paper-lab-meeting-slides/SKILL.md) · [模板复用](skills/research-slide-template-reuse/SKILL.md) · [逐页验收](skills/research-deck-quality-check/SKILL.md) |
| 文献调研 | 8 | [论文检索](skills/paper-search-pro/SKILL.md) · [引文核验](skills/citation-evidence-audit/SKILL.md) · [系统综述](skills/systematic-literature-review/SKILL.md) |
| 实验研究 | 10 | [可证伪论题](skills/research-thesis/SKILL.md) · [实验矩阵](skills/experiment-matrix/SKILL.md) · [统计分析](skills/statistical-result-analysis/SKILL.md) |
| 基金申报 | 5 | [指南筛选](skills/grant-opportunity-screening/SKILL.md) · [科学问题与目标](skills/grant-specific-aims/SKILL.md) · [申请书预审](skills/grant-application-review/SKILL.md) |

## 快速开始

第一次使用可先看[同一份材料的四种交付样稿](docs/example.md)，对照论文结果、方法图、组会页面和专利支持关系的写法。

把所需的 `skills/<名称>/` 整个目录复制到 Agent 的技能目录，保留 `references/` 和 `agents/`。也可直接阅读 SKILL.md，复制相应提示词使用。下面四种调用方式都指定了材料和期望的结果。

```text
$patent-claim-support 对照这份说明书和权利要求草稿，逐项列出技术特征、
段落号与附图标号。找不到依据的项单列，不补写未提供的实施例。
```

```text
$benchmark-paper-writing 根据表 2 和附录 B 重组引言。先解释旧指标
无法区分的两种行为，再说明新增对照能回答什么问题。
```

```text
$paper-framework-figure 依据方法第 3 节，分别按数据流和核心干预设计两版总览图。
标明每个模块的输入输出，给我可编辑的结构稿。
```

```text
$paper-lab-meeting-slides 把这篇论文整理成 12 分钟组会报告。
每页写一个结论、原文图号、讲解要点和时间，最后留两分钟讨论。
```

### 如何避免重复工作

- 只写摘要时用 [摘要写作](skills/paper-abstract-writing/SKILL.md)。同时改正文、回复审稿人并追踪修改位置时用[整稿统筹](skills/research-writing-and-rebuttal/SKILL.md)。
- 对比原始论文用[跨论文比较](skills/related-work-synthesis/SKILL.md)，把比较表写成段落用[相关工作](skills/paper-related-work-writing/SKILL.md)。
- 画论文数据图用[实验数据图](skills/scientific-data-plot/SKILL.md)，复用已有数值做可编辑演示图用[演示图表重绘](skills/research-slide-chart-redraw/SKILL.md)。
- 角色说明可作为合作背景。根据交付目标选一个入口，只有需要独立产物时才串联多个方法。

## 证据与工具

本仓库提供工作方法。检索、解析、核验、计算、绘图和导出能力取决于当前环境。使用 [dsh-research-plugins](https://github.com/luoyan96/dsh-research-plugins) 时以实际可用的工具契约为准。缺少工具时说明哪些步骤未执行，交付可核对的草稿、计划或代码。不要把未完成的操作写成成功记录。

- **证据优先**：不虚构论文、DOI、页码、统计量、实验结果或期刊政策。
- **产物可追溯**：工具可用时，重要文件由 `artifact_save` 保存，并使用统一的 [Artifact front matter](templates/artifact.md)。
- **先计划，后执行**：安装依赖、下载、私有数据、GPU/付费资源、长任务、删除或覆盖均需明确批准。
- **失败也要记录**：无结果、解析失败、未复现、空结果、超时或负结果都应成为结构化产物。
- **统计看设计**：根据配对、重复测量、样本单位和假设选择方法，不按“指标名称”机械套检验。

## 目录

```text
skills/        # 70 个可单独安装的 Skill
templates/     # Artifact 和 Skill 共享模板
fixtures/      # 成功与边界回归场景
evaluations/   # 行为评测矩阵
docs/          # 治理与分阶段设计材料
scripts/       # 离线检查目录、元数据、链接与评测覆盖
```

## 开发与验收

新增 Skill 时，从 [Skill 模板](templates/SKILL.md) 开始，在同一个样例文件中提供成功与边界场景，再登记到[分类目录](docs/catalog.md)和[评测矩阵](evaluations/matrix.md)。分类或数量变化时同步更新校验脚本的 `CATEGORIES`。

本地最低检查项：

1. `SKILL.md` 具有合法的 `name` 与 `description` front matter。
2. 所有内部链接可解析，`agents/openai.yaml` 与 skill 名称一致。
3. 每个关键事实可指向 source/artifact ID 与 locator。
4. 所有有副作用的执行路径都在用户批准之后。

在装有 PyYAML 的 Python 3 环境中，从仓库根目录运行 `python scripts/validate_skills.py`。结构检查通过后，按矩阵分别测试成功和边界场景。静态检查不能衡量回答质量。

详见 [治理说明](docs/governance.md) 和 [评测矩阵](evaluations/matrix.md)。

## 状态

当前版本聚焦 AI/ML、工程与一般实证研究的通用科研步骤。领域专用的报告规范、数据访问政策和期刊投稿要求必须作为项目上下文或外部可验证来源提供。
