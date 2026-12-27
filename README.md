# AI 韧性能力图谱（AI-Resilient Skills）

> **面向中文白领的 AI 韧性能力图谱与可验证作品集：不列安全职业，只教高暴露岗位里人该守住并证明的能力。**

## 一句话说清这个项目

AI agent 正在覆盖大量标准化白领任务。这个项目不预测哪些职业「安全」，也不输出「AI-proof 分数」；它把**高暴露岗位**拆解成具体任务，教你识别并刻意练习其中**在当前技术与责任约束下难以被低成本替代的能力**，并产出**雇主可验证的作品集证据**。

## 设计原则：不押注 harness 可修补的缺口

提示词、skill 与 harness 会持续补上「agent 漏了什么」这类工程缺口。本项目**不把这类可修补漏洞当作能力护城河**，只押注结构性约束：法律问责与签字、物理在场与即时责任确认、不可逆行动边界的批准权。校验可以自动化，但「批准多少残余风险、谁承担后果、何时叫停/回滚」仍需要可担责的主体。凡被 harness 补上的条目按[复核节奏](docs/review-cadence.md)降级或退役。

## 三条韧性约束（图谱主轴）

| 轴 | 结构性约束 | 典型能力表现 |
|---|---|---|
| ① 可委托性与问责 | 法律、执照、签字、承担商业后果与可审计授权链 | 冲突需求取舍、风险签字、对 agent 输出承担最终责任 |
| ② 具身性 | 物理在场、操作、安全与线下协作 | 线下用户访谈、现场交付与客户在场沟通（本 MVP 中作次级体现） |
| ③ 校验与可逆性经济学 | 长时程可靠性衰减、错误代价、审核/回滚成本 | 问题定义、指标口径校验、灰度与止损边界、识别 agent 遗漏了什么 |

「情境判断、新问题定义、人际信任与协调」是人在这些约束下发展的能力表现，挂在轴上，不作为独立的「人类独有天赋」；「跨领域综合」「审美品味」因证据弱/矛盾，不设独立主轴；**「识别 agent 遗漏」不设为主轴能力**，因其可由 harness 补上。

## 首批岗位（面向资深从业者，0–5 年初级岗位同样受 AI 影响）

- [产品经理 / 产品决策](roles/产品经理.md)
- [数据分析 / 商业分析](roles/数据分析与商业分析.md)
- [项目管理 / 交付负责人](roles/项目管理与交付负责人.md)

岗位页只做「能力组合映射 + 岗位特定任务实例 + 作品集要求 + 对应证据」，不做薪资数据、招聘趋势、岗位排名或简历模板。

## 收录门槛与拒收规则

每条能力词条必须同时具备三要素，并按[八段模板](docs/templates/capability-entry.md)填写，**缺一不收录**：

1. **具体工作任务**（可观察的白领场景）
2. **韧性约束与来源**（三轴之一 + [证据分级](docs/evidence-grading.md) + 原文可核查）
3. **雇主可验证的作品集产出物**（含[验收标准](portfolio/README.md)）

**拒收**：「AI-proof 职业清单」「单一替代概率分数」「鸡汤式软技能口号」。证据不足或仅凭实践直觉的条目进入[候选/观察区](capabilities/candidate/README.md)，标 `UNKNOWN` / 低置信度，不进正式图谱。

## 证据分级与复核节奏

- [证据分级](docs/evidence-grading.md)：来源 S1（法条/一手权威/强实证）→ S4（低透明/宣传）；每条标 `Direct evidence | Interpretation | Inference`、GRADE 式置信度、约束类型标签与来源日期。**硬门槛：任何数字必须能追溯到原文；未经原文复核的数字不进正式词条。**
- [复核节奏](docs/review-cadence.md)：技术季度、劳动力统计与实证研究半年、法规与责任年度、前沿模型/重大判决事件驱动 ≤2–4 周；变更写入 append-only [复核日志](review-log.md)。
- 基调：**自曝反证**（如人工监督未必能纠错）与**隔离未复核数字**。

## 与 AI-proof 测评 / 职业排名站的区别

现有项目多输出一个 0–100 的「抗 AI 分数」或「安全职业排行榜」。但多个权威指数之间的相关性极低（见研究分支），且 OECD、ILO、McKinsey 均明确声明 **暴露度 ≠ 采纳 ≠ 失业**。我们不做分数，只做可核查的证据、可练习的能力与可被雇主验证的作品集。

## 如何参与

见 [CONTRIBUTING.md](CONTRIBUTING.md)：Issue 提议候选条目 → PR 提交词条 → maintainer 按模板与三要素逐条人工复核 → 合并进正式图谱或退到候选区。PR 需声明利益冲突。

## 许可

- 内容（Markdown/文档）：[CC BY-SA 4.0](LICENSE-CONTENT.md)
- 代码/脚本：[MIT](LICENSE-CODE.md)

CC BY-SA 4.0 允许商用，本项目不附加禁止商用的许可限制；仅以社区规范倡导「不将整套内容原样包装成付费课」。

## English summary

An evidence-driven, open-source capability map and verifiable portfolio guide for Chinese-speaking white-collar professionals. Instead of scoring jobs as "AI-proof" or listing "safe careers", it decomposes **high-AI-exposure roles** into tasks and teaches the capabilities that remain hard to cheaply replace under today's **accountability/delegability**, **embodiment**, and **verification/reversibility economics** constraints — with source-graded evidence and employer-verifiable work samples. Content: CC BY-SA 4.0; code: MIT.
