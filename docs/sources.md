# 收录范围与来源

## ACL 写作方法与范例

[逐段指南](../skills/paper-drafting/acl/guide.md)优先采用个人 `acl-benchmark-writing` 的 `writing.md`、`casebook.md`、`figure-design.md` 和 `review.md`。沿用最小反例、受控比较、独立发现、双语限定词核对、配对转移和图文互检。练习另造数据，未将私人论文或图稿作为公共教材。

| 写作问题 | 会议定稿 | 奖项出处与细读 |
|---|---|---|
| 抽象能力怎样拆成可评价的任务？ | [Do Androids Laugh at Electric Sheep?](https://aclanthology.org/2023.acl-long.41/) | [ACL 2023 Best Paper](https://2023.aclweb.org/program/best_papers/) · [评测论文细读](../skills/paper-drafting/acl/examples/humor.md) |
| 怎样从架构约束推导验证实验？ | [Backpack Language Models](https://aclanthology.org/2023.acl-long.506/) | [ACL 2023 Outstanding Paper](https://2023.aclweb.org/program/best_papers/) · [方法论文细读](../skills/paper-drafting/acl/examples/backpack.md) |
| 上一个实验的局限如何引出下一个实验？ | [Mission: Impossible Language Models](https://aclanthology.org/2024.acl-long.787/) | [ACL 2024 Best Paper](https://2024.aclweb.org/program/best_papers/) · [实证论文细读](../skills/paper-drafting/acl/examples/impossible.md) |

三篇论文用于比较叙事方式。章序、段落数和取舍建议是对定稿的编辑分析，不能代替当轮官方投稿要求。

## 版本迁移

以 `675a04a` 的 70 个 Skill 为来源。原 `SKILL.md` 在相应模块中改名为 `workflow.md`，同级模板和原有调用元数据一并保留。见[新入口和原名对照](catalog.md)。历史提示词里出现的旧调用名可交给路由器解析。

## 本地材料优先

| 来源 | 整理方式 |
|---|---|
| dsh-research-skills 的 `5cd8a6a` | 保留原有 10 个方法、引用文件及评测场景。同名方法只保留一个入口。 |
| [personal-agent](https://github.com/luoyan96/personal-agent) 的 `146619d1`，目录 `agents/skills` | 19 个方法中有 10 个与本仓库同名。其余按下表归类。 |
| 同版本 `agents/roles` | [18 份角色工作说明](roles.md)保留原职责、方法和限制，不将角色重复注册为 Skill。 |
| acl-benchmark-writing | 重点保留旧指标的盲点、受控比较、独立发现、引言组织、案例图和双栏缩印检查。 |
| iclr-figure-designer | 区分参考图检索、视觉结构归纳、生图提示词与候选图评审。具体语料库由使用者提供。 |
| paper-framework-figure-studio-pro v3.2.15f | 作为框架图候选、比较及人工定稿的参考。没有打包第三方压缩包或图片。 |
| 专利模板与培训、原稿与代理审阅稿、论文汇报样例 | 保留核对方法与任务场景。未收录未公开技术、他人专利全文、演示原件或个人目录。 |
| 科研 Skill 与提示词索引 | [24 条任务指令](prompts.md)分别指向具体方法。下方记录外部资源。 |

### 原有方法的去向

| personal-agent 方法 | 仓库入口 |
|---|---|
| `patent-technical-disclosure` | [技术交底](../skills/patent-drafting/modules/patent-technical-disclosure/workflow.md) |
| `software-copyright-preparation` | [软著材料](../skills/software-registration/modules/software-copyright-preparation/workflow.md) |
| `research-figure-design` | [整体图稿规划](../skills/figure-planning/modules/research-figure-design/workflow.md) |
| `research-presentation` | [汇报统筹](../skills/research-slides/modules/research-presentation/workflow.md) |
| `research-language-polishing` | [学术润色](../skills/manuscript-editing/modules/research-language-polishing/workflow.md) |
| `research-library-curation` | [文献库整理](../skills/literature-search/modules/research-library-curation/workflow.md) |
| `research-topic-selection` | [研究选题](../skills/research-framing/modules/research-topic-selection/workflow.md) |
| `research-grant-development` | [申请书统筹](../skills/grant-planning/modules/research-grant-development/workflow.md) |
| `task-decomposition` | 下面的通用拆解方法，未计入 70 个专项 |

### 如何拆解跨领域任务

先区分要交付文件还是要作出判断。从最终产物倒推中间成果，能独立使用或验收的部分才分开。多个动作只产生一件成果时合并处理。标明每项所依赖的输入，缺失材料时保留可完成部分和待定项，不代替用户指派任务。

例如把一篇论文改成组会汇报，先用[单篇精读](../skills/paper-reading/modules/literature-reading-notes/workflow.md)定位原文图表，再按[论文组会](../skills/research-slides/modules/paper-lab-meeting-slides/workflow.md)组织讲解。已有模板时才需要[模板复用](../skills/slide-production/modules/research-slide-template-reuse/workflow.md)。最后通过[逐页验收](../skills/slide-production/modules/research-deck-quality-check/workflow.md)记录实际检查过的页面。

### 论文写作收藏

原收藏中的微信和小红书分别围绕论文主线、引言过渡，抖音关注方法复现细节，B 站关注研究方法与创新定位。仅保留公开入口和原题，不携带个人访问参数。

- [小琳的读博笔记 · 从今天开始，系统学会写一篇科研论文](https://mp.weixin.qq.com/s/D0WogqDvpQA2eIyQgM_kgg)
- [智深博士 · 分享一个很值得学习的 Introduction](https://www.xiaohongshu.com/explore/6b040c19000000002b00171d)（站内可能需要按标题搜索）
- [爱玩鱼龟的真叫兽 · 研究生毕业论文写作系列指导第七集](https://www.douyin.com/video/7719456477333294819)
- [半途不而废的程序猿 · 李沐教你写论文](https://www.bilibili.com/video/BV1PKxM6aEnc/)

## 外部候选

按公开仓库说明筛选，未安装或执行。复用前检查许可证、外部服务和上传范围。专利材料仅用于技术草稿与核对，提交前请专业人员审阅。

### 专利

- [ZhangkaiChen/chinese-patent-disclosure](https://github.com/ZhangkaiChen/chinese-patent-disclosure/blob/main/SKILL.md)　技术交底、公式检查及黑白附图
- [bettermen/patent-writer](https://github.com/bettermen/patent-writer/blob/main/SKILL.md)　分阶段撰写与质量审查
- [djs5635/chinese-invention-patent-drafting](https://github.com/djs5635/chinese-invention-patent-drafting/blob/main/SKILL.md)　发明点提炼及一致性审查
- [HuangXinzhe/cn-patent-drafting](https://github.com/HuangXinzhe/cn-patent-drafting/blob/main/SKILL.md)　从技术资料组织申请材料
- [fnjialun/cnipa-patent-writer](https://github.com/fnjialun/cnipa-patent-writer/blob/main/SKILL.md)　Word 模板与版式
- [He-Charlie/patent-disclosure-skill-codex](https://github.com/He-Charlie/patent-disclosure-skill-codex/blob/main/SKILL.md)　专利点挖掘、检索与交底自检

### 论文

- [Norman-bury/research-writing-skill](https://github.com/Norman-bury/research-writing-skill/blob/main/modules/prompts-collection.md)　直接查阅写作提示词合集
- [Yu-Yang-Li/StarWhisper](https://github.com/Yu-Yang-Li/StarWhisper/blob/main/skills/academic-writing/SKILL.md)　按章节和目标场合重写
- [xstongxue/best-skills](https://github.com/xstongxue/best-skills)　参考范文组织理工论文
- [YooSir/write-as-your-mentor](https://github.com/YooSir/write-as-your-mentor)　中文期刊行文风格

### 绘图

- [google-research/papervizagent](https://github.com/google-research/papervizagent)　方法图自动化研究项目
- [JunMA98/Computer-science-claude-skills](https://github.com/JunMA98/Computer-science-claude-skills/blob/main/skills/scientific-visualization/SKILL.md)　科研数据可视化
- [wu-yc/LabClaw](https://github.com/wu-yc/LabClaw/blob/main/skills/general/scientific-visualization/SKILL.md)　期刊多面板排版
- [happystander/codex-PaperFactory](https://github.com/happystander/codex-PaperFactory/blob/master/skills/scientific-figure/SKILL.md)　图稿创建、修订和审查
- [databricks-industry-solutions/vital-skills](https://github.com/databricks-industry-solutions/vital-skills/blob/main/skills/scientific-figures/SKILL.md)　静态与交互数据图

### PPT

- [K-Dense-AI/claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer/blob/main/scientific_writer/.claude/skills/scientific-slides/SKILL.md)　学术报告叙事与节奏
- [anthropics/skills](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md)　制作、编辑与检查 PPTX
- [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master/blob/main/skills/ppt-master/SKILL.md)　生成可编辑演示稿
- [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills/blob/main/README.md)　查找 baoyu-slide-deck，适合逐页生成图像，需另核实可编辑性
