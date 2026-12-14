# Consultant Agent Playbook

**企业软件顾问怎么真正用 AI 智能体干活**——可安装的技能、可直接抄的模板，以及背后的操作规则，来自 ERP/SAP 售前与交付的日常实战沉淀。

[English](README.md)

## 安装

```bash
npx skills add lucasliu8224-create/ERP-Consultant-
```

也可以克隆仓库，把需要的技能文件夹拷进你的智能体的技能目录。每个技能都是自包含文件夹加一份 `SKILL.md`，不绑任何厂商的智能体。

## 为什么做这个

智能体在咨询级工作（方案、评估、交付计划）上翻车的方式是可预测的。这个 playbook 围绕失败模式组织，不围绕功能清单：

- **拍脑袋给建议。** 智能体没查依据就 improvise 一个计划，人的时间替它买单。解法：[`research-before-advice`](skills/research-before-advice/)——先找专业标准与基准、说清依据，再给建议。
- **约束没查先算价格。** 不看用户已定的判据、硬约束和实际工作量就推荐，等于把弯路包装成优惠。解法：[`constraints-first`](skills/constraints-first/)——先查约束、先量工作量，再谈推荐。
- **读过的邮件被漏掉。** 晨报靠记忆拼、或只看未读，读过但未办的事项就丢了。解法：[`briefing-sweep`](skills/briefing-sweep/)——按到达时间和未办事项主题扫全部邮箱。
- **版式漂亮、内容跑偏。** 重新生成 PPT 会毁掉公司模板；原地改字保版式、只换内容。解法：[`template-deck`](skills/template-deck/)——保版式，只换内容。
- **状态散在各个聊天里。** 每个对话一份"现在到哪了"，等于什么都没在跟。解法：[台账模板](templates/ledger.md)——单源状态，变化当场改。
- **敏感内容漏进公开稿。** 客户名、内部事、密钥混进要分享的草稿。解法：[`scripts/redline-scan.py`](scripts/redline-scan.py)——发布前先扫，配自己的 denylist。

完整叙事见 [docs/failure-modes.md](docs/failure-modes.md)。

## 技能

| 技能 | 做什么 |
|---|---|
| [`research-before-advice`](skills/research-before-advice/) | 给计划、清单或推荐之前，先建立并说明研究依据 |
| [`constraints-first`](skills/constraints-first/) | 推荐订阅、套餐或配置之前，先查已定判据、硬约束与工作量 |
| [`briefing-sweep`](skills/briefing-sweep/) | 按到达时间与未办主题扫邮件做晨报，读过的也不漏 |
| [`template-deck`](skills/template-deck/) | 用自有模板做 PPT：保版式，只换内容 |

## 模板与文档

- [`templates/ledger.md`](templates/ledger.md)——单源工作台账：每条线一行（状态 / 下一步 / 待拍板），硬节点在上，关闭的进存档。
- [`templates/agents-handbook.md`](templates/agents-handbook.md)——与智能体协作的操作规则：查证先行、限制先讲、做完自查、派单与验收。
- [`docs/side-chat-division.md`](docs/side-chat-division.md)——长活进旁聊、主聊只做调度与拍板；同一件事只在一个聊天推进。
- [`docs/failure-modes.md`](docs/failure-modes.md)——这套工作法要防的失败模式，以及每件东西对应修哪一个。
- [`docs/sap-solution-rules.md`](docs/sap-solution-rules.md)——SAP 方案规则精选（脱敏）：架构图先行、每步点名 SAP 机制、证据纪律。
- [`docs/erp-presales/`](docs/erp-presales/README.md)——如何做 ERP 售前项目全流程：调研、方案架构、汇报、报价/标书、交接交付。
- [`scripts/redline-scan.py`](scripts/redline-scan.py)——发布前扫描：令牌/密钥模式、邮箱、自备 denylist。仅用标准库。

## 维护方式

这里的东西都是作者日常在用、验证过才进仓，不为展示而写。节奏约每月一个 release，issue 每周集中处理。欢迎修正与实例，见 [CONTRIBUTING.md](CONTRIBUTING.md)；新技能先开 issue 讨论，保持方法论完整，不堆数量。

## 参与贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。一条硬规矩先说清：不得提交客户名、公司内部材料或密钥——实例要么脱敏、要么合成，并注明是哪种。

## 许可证

[MIT](LICENSE)，覆盖本仓库的原创内容。

本项目与 SAP 及任何软件厂商无隶属、背书或赞助关系。SAP 等产品名为各自权利人的商标，此处引用仅为说明这套工作法的适用工作。
