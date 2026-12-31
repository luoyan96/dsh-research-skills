# DSH Research Skills

**7 个科研助手 · 27 个可独立安装的 Skill · 70 个按需读取的专项模块**

按你要交付的成果选择助手。助手负责选方法，Skill 负责选具体步骤。只写摘要时，只需要论文起草里的摘要模块。

[查找全部专项和旧调用名](docs/catalog.md) · [24 条任务提示词](docs/prompts.md) · [同一份材料的四种交付样稿](docs/example.md) · [经验来源](docs/sources.md)

## 已有稿件，准备投 ACL

先看[整稿诊断与章节安排](skills/paper-drafting/acl/guide.md)。只改一节可以直接用[摘要逐句改写](skills/paper-drafting/acl/sections/abstract.md)、[引言逐段写法](skills/paper-drafting/acl/sections/introduction.md)或[结果段核数](skills/paper-drafting/acl/sections/results.md)。指导范围还包括相关工作、方法、实验设置、分析、结论、局限与附录。段落数量按具体稿件调整。

可将这条指令和稿件一起交给论文写作助手：

> 这篇稿件准备投 ACL。先根据主结果判断论文类型。给每段标出原位置、当前作用、缺少的证据和保留、移动、拆分或重写建议。先给我一版可以替换的英文摘要，逐句注明依据。把正文没有支持的说法单独列出。

使用本地路由器时，以下命令返回供助手使用的写作指导，稿件通过宿主另行提供。

```sh
python scripts/route.py "已有稿件，准备投 ACL" --load
python scripts/route.py "ACL 摘要逐句改写" --load --json
python scripts/route.py "ACL 引言怎么写" --load --example humor
python scripts/route.py "ACL 实验设置怎么写" --load --example impossible
```

整稿请求先加载总指南，具体章节只加载对应写作卡和适用的通用流程。需要参照原论文时，在 ACL 写作请求中配合 `--load` 指定 **一个** `--example`。可选 [humor · 评测任务](skills/paper-drafting/acl/examples/humor.md)、[backpack · 模型设计](skills/paper-drafting/acl/examples/backpack.md)、[impossible · 实证研究](skills/paper-drafting/acl/examples/impossible.md)。`--references` 仍用于请求通用流程的交付模板。原始论文不打包，分析文件附官方出处与页码。

## 从哪里开始

| 助手 | 独立 Skill | 专项数 |
|---|---|---:|
| [论文写作助手](assistants/writing.md) | [论文起草](skills/paper-drafting/SKILL.md) · [论文定位与主张](skills/paper-positioning/SKILL.md) · [稿件编辑](skills/manuscript-editing/SKILL.md) · [审稿回复与修订](skills/peer-review-response/SKILL.md) · [投稿前审查](skills/submission-review/SKILL.md) | 15 |
| [专利与软著助手](assistants/ip.md) | [发明挖掘与现有技术对比](skills/patent-discovery/SKILL.md) · [专利技术材料](skills/patent-drafting/SKILL.md) · [软件著作权材料](skills/software-registration/SKILL.md) | 10 |
| [科研绘图助手](assistants/figures.md) | [科研图稿规划](skills/figure-planning/SKILL.md) · [方法、架构与路线图](skills/method-diagrams/SKILL.md) · [实验与证据图](skills/evidence-plots/SKILL.md) · [科研图像生成提示词](skills/figure-prompting/SKILL.md) · [科研图稿审查](skills/figure-review/SKILL.md) | 12 |
| [科研汇报与PPT助手](assistants/slides.md) | [科研汇报与幻灯片策划](skills/research-slides/SKILL.md) · [幻灯片制作与验收](skills/slide-production/SKILL.md) · [科研演讲与答辩演练](skills/talk-rehearsal/SKILL.md) | 10 |
| [文献调研助手](assistants/literature.md) | [论文检索与文献库](skills/literature-search/SKILL.md) · [论文精读与评审](skills/paper-reading/SKILL.md) · [引文证据核验](skills/citation-audit/SKILL.md) · [文献综合与比较](skills/literature-synthesis/SKILL.md) | 8 |
| [实验研究助手](assistants/experiments.md) | [研究选题与论题](skills/research-framing/SKILL.md) · [假设迭代与验证](skills/hypothesis-testing/SKILL.md) · [实验矩阵与协议](skills/experiment-design/SKILL.md) · [数据、复现与运行审计](skills/reproduction-audit/SKILL.md) · [实验结果统计分析](skills/statistical-analysis/SKILL.md) | 10 |
| [基金申报助手](assistants/grants.md) | [基金选题与申请规划](skills/grant-planning/SKILL.md) · [基金申请书预审](skills/grant-review/SKILL.md) | 5 |

## 直接使用一个 Skill

将所需的 `skills/<名称>/` 整个目录复制到支持 Agent Skills 的宿主，保留 `agents/` 和 `modules/`。每个入口都写明该读哪个工作流，单独安装时也可以使用。以下是三种调用示例。

```text
$paper-drafting 【摘要】根据表 2 和方法第 3 节写 180 词的英文摘要，保留测试条件。
$patent-drafting 【权利要求支持】逐项核对权利要求与说明书段落，单列缺少实现依据的特征。
$research-slides 【论文组会】用论文原图安排 12 分钟组会报告，最后留两分钟讨论。
```

如果此前安装了旧版，先按[对照表](docs/catalog.md)确认旧目录及本地修改，再用新入口替换旧配置。不要同时注册新旧两套目录。原来的 70 个 ID 在仓库路由器中仍可定位原工作流，宿主原生的 `$Skill` 命令请改用上表中的 27 个入口。

## 用路由器按需加载

在仓库根目录使用 Python 3 运行 [route.py](scripts/route.py)。路由器使用本地目录和规则，不请求网络，也不会自动运行实验或生成文件。

```sh
# 只看匹配结果，不读取工作流正文
python scripts/route.py "帮我润色论文摘要" --json

# 用 Skill 和专项目标限定范围，单引号保留美元符号
python scripts/route.py '$paper-drafting 【摘要】根据全文写中英文摘要' --load

# 通过旧名精确定位，载入助手、Skill 入口和所选工作流
python scripts/route.py paper-abstract-writing --load

# 需要交付模板时，显式载入该专项引用的文件
python scripts/route.py patent-claim-support --load --references --json
```

以 `paper-abstract-writing` 为例，`--load` 将读取[论文写作助手](assistants/writing.md)、[论文起草入口](skills/paper-drafting/SKILL.md)和[摘要工作流](skills/paper-drafting/modules/paper-abstract-writing/workflow.md)。引言、结果等其它模块不会一起读入。仅指定助手或 Skill 时，先取得对应层级的说明。任务包含多个独立成果时，按依赖顺序分次选择，保留上一步的产物与来源。

### 接入宿主

宿主可以调用 CLI，也可以从 `scripts.route` 导入 `route_request(request, load=False, references=False, example=None)`。先按任务查询，再把所选路径下的正文传给模型。只复制 Skill 目录时，按各自的 `SKILL.md` 选择模块即可。使用脚本需要保留仓库的目录结构。

ACL 写作结果会带上 `selection.acl`。其中 `section` 为 `null` 时表示整稿指南，有值时表示具体章节。即使多个章节共用 `paper-drafting`，宿主仍可据此区分。只有传入示例名并启用加载时才会读入相应案例。可用[模拟稿件](evaluations/acl-writing.md)验证从选择到改稿的全过程。

| JSON 结果 | 宿主处理 |
|---|---|
| `matched` | 检查 `selection` 的 assistant、skill、module。只有助手或 Skill 时，可用它的说明进一步选择专项。 |
| `ambiguous` | 查看 `candidates`，按交付物选择一个 ID。路由器不会同时加载多个候选。 |
| `unmatched` | 核对 `unknown_ids`，或从[目录](docs/catalog.md)指定入口。 |

`metadata_paths` 列出查过的索引，`loaded` 按读取顺序列出正文路径和内容。CLI 匹配成功返回 0，歧义或未命中返回 1，参数或配置错误返回 2。自然语言匹配依赖本地[词表](scripts/routing_terms.json)，复杂请求可指定 `$Skill名 【专项名】` 或直接使用旧 ID。

支持的助手和 Skill 见 [catalog.json](catalog.json)。[18 份历史角色提示词](docs/roles.md)仅供选择协作风格，不额外注册为助手。

## 迁移与检查

从 [675a04a](https://github.com/luoyan96/dsh-research-skills/commit/675a04a) 迁移时，原工作流改名为 `modules/<原名>/workflow.md`，保留原有模板、调用元数据和[评测案例](evaluations/matrix.md)。检索、统计、Office 编辑、绘图和保存依赖宿主实际提供的工具。只把已执行并核验的操作记为完成。

校验脚本和测试需要 PyYAML。以下命令分别检查目录、链接、入口与样例的对应关系，以及加载行为。

```sh
python scripts/validate_skills.py
python -m unittest discover -s tests
```

增加或调整专项时请参照[维护规则](docs/governance.md)。
