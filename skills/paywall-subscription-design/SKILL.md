---
name: paywall-subscription-design
description: >-
  付费墙与订阅定价设计：免费/试用/订阅层级划分、价格锚点与地区 PPP 定价、
  付费墙时机与文案结构、试用转付费与流失挽回策略，输出带指标护栏的定价与实验方案。
  触发词："付费墙"、"paywall"、"订阅定价"、"会员分层"、"试用期"、"定价实验"、"LTV"。
source:
  type: derived
  repo: coreyhaines31/marketingskills
  path: skills/paywalls/SKILL.md
  version: 1.0.0
  updated: 2026-12-22
  url: https://github.com/coreyhaines31/marketingskills/blob/main/skills/paywalls/SKILL.md
  upstream: https://skills.sh/coreyhaines31/marketingskills/paywalls
  derives_from: "改编自 coreyhaines31/marketingskills（paywalls 103032 / pricing 118877 / paywall-upgrade-cro 51443 installs，⭐68085，2026-12-22 活跃）、appeeky/aso-skills（paywall-optimization 2564 / subscription-lifecycle 3074 / monetization-strategy 4415 installs）与 revenuecat/ai-toolkit（revenuecat-paywall 1459 installs）；本地化为小团队可复算的分层与实验流程。"
metadata:
  author: skills-repo
  category: 应用增长变现
  difficulty: 专家
  version: 1.0.0
---

# 付费墙与订阅定价（Paywall & Subscription Design）

> 把 AI 变成订阅变现的定价搭档：先定价值层级与价格锚点，再用受控实验验证付费墙时机，避免「转化率涨了、退款和流失也涨了」。

## 何时使用

- 设计免费版 / 试用期 / 月度 / 年度 / 终身的权益边界与价格梯度
- 需要重做付费墙文案、展示时机（onboarding / 核心动作后 / 用量触顶）与锚点
- 面向多地区发布，需要制定基于购买力平价（PPP）与平台默认价格档的地区定价
- 试用转付费率低、取消率高，需要诊断订阅生命周期与挽回节点

不用于支付网关/收单代码开发（归 `skills-repo/ecommerce-master` 与 `skills-repo/ai-fullstack-engineer`），也不用于 Web 着陆页 CRO（归 `skills-repo/marketing-master`）。定价决策树与护栏见 [references/paywall-and-pricing-playbook.md](../../references/paywall-and-pricing-playbook.md)。

## 工作流程

1. **锁定单位经济**：先写清目标 ARPU、试用转付费率、月流失率、获客成本与回本周期；无基线时先定义需要采集的最小埋点，禁止凭「竞品卖多少」直接定价。
2. **划分权益边界**：用「免费体验核心价值的一部分 → 付费解锁完整能力与持久化/同步/协作」划层。免费版不是阉割到不可用，而是让用户在付费前完成一次价值验证（Aha 时刻）。
3. **设计价格阶梯**：年付作为主推档，用「折合月价 + 节省百分比」形成锚点；月付保留作为低承诺选项；终身档仅在不产生持续边际成本时提供。所有价格必须落在平台允许的价格档位内。
4. **地区与税费**：按平台 PPP 档位表设定地区价格，核验币种、税费展示与本地支付方式；不得用汇率机械换算导致部分地区价格偏离购买力。
5. **付费墙时机与文案**：优先「用户已触发高价值动作后」展示；一屏内只讲一个核心价值、一个主推档、一个明确 CTA；显式写出试用期时长、到期扣费金额、取消入口与恢复购买说明。
6. **实验与护栏**：一次只测时机、锚点或权益包装之一；主指标为试用转付费率与净收入，护栏指标为 D1/D7 留存、退款率、取消率与差评率；样本量与周期按 [assets/paywall-experiment-template.md](../../assets/paywall-experiment-template.md) 预登记，禁止看到显著就提前停实验。
7. **配置校验**：把目录与付费墙参数填入 [assets/subscription-catalog.example.json](../../assets/subscription-catalog.example.json)，跑 [scripts/subscription_catalog_gate.py](../../scripts/subscription_catalog_gate.py) 校验价格档、试用期、恢复购买与权益门控声明。

## 输出结构

| 段落 | 内容 | 篇幅 |
|------|------|------|
| 单位经济基线 | ARPU / 转化 / 流失 / 回本公式与当前值或「待采集」 | 5–8 行 |
| 权益与价格阶梯 | 层级 × 权益 × 价格 × 地区档 | 1 张表 |
| 付费墙方案 | 时机、文案骨架、主推档、合规披露 | 1 张表 |
| 实验与护栏 | 单一变量、样本量、周期、胜负与回滚条件 | 1 张表 |

## 质量红线

- **不做暗黑模式**：取消路径不得比订阅路径难找；不得隐藏续费金额与到期日期。
- **不虚构转化与收入预测**：缺少真实埋点时只给公式与所需字段，标注「估算待校准」。
- **不承诺规避平台抽成**：外部支付引导须遵守 App Store / Google Play 当期政策与地区法规。
- **不诱导或强制评分**：评分引导遵守平台规则，不与权益解锁绑定。

## 自检清单

- [ ] 试用期、到期扣费、取消与恢复购买文案齐备且可见
- [ ] 年付折合月价与节省比例由价格表复算一致
- [ ] 地区价格落在平台 PPP 档位内，币种与税费标注清楚
- [ ] 实验预登记主指标、护栏指标与最小样本量
- [ ] `subscription_catalog_gate.py --strict` 通过
