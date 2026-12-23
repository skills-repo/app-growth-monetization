---
name: app-growth-monetization
description: >-
  应用商店增长与订阅变现技能库：ASO 关键词与元数据优化、付费墙与订阅定价设计、
  应用内购买与权益门控接入、商店提审发布与增长实验闭环。面向独立开发者与小团队，
  用字符预算、价格复算与幂等状态机守住「获客→付费→留存」链路。
  触发词："ASO"、"应用商店优化"、"付费墙"、"paywall"、"订阅定价"、"应用内购买"、
  "IAP"、"RevenueCat"、"权益门控"、"App Store 提审"、"商店实验"、"恢复购买"。
agent_created: true
metadata:
  version: 1.0.0
  category: 应用增长变现
  difficulty: 进阶
  architecture: superpower
---

# 应用增长与订阅变现（App Growth & Monetization）

> 把 AI 变成应用商店侧的获客与变现搭档：先分清曝光、转化、付费与留存瓶颈，再用可复算的元数据与订阅配置交付，不凭感觉改标题或拍脑袋定价。

本技能采用 **superpower 架构**：`SKILL.md` 只做路由，深层 playbook 放在 `references/` 中**按需加载**，细粒度能力放在 `skills/` 子技能，确定性任务交给 `scripts/`，可复用模板放在 `assets/`。

## 何时使用

- 需要**应用商店优化**：标题/副标题/关键词字符预算、截图顺序、本地化与商店列表实验
- 需要**订阅变现设计**：免费/试用/年付/月付权益分层、价格锚点、地区 PPP 定价与付费墙时机
- 需要**应用内购买接入**：StoreKit / Play Billing / RevenueCat 目录建模、权益门控、订阅状态机与恢复购买
- 需要**提审与发布**：App Store Connect / Play Console 提审健康检查、拒审归因、灰度与回滚阈值
- 需要**发布后复盘**：曝光→安装→激活→订阅→D30 漏斗诊断与评论聚类
- 需要用**确定性门禁**校验商店元数据字符预算或订阅目录价格/状态机完整性

## 能力索引（超级技能路由）

本技能采用渐进式加载（progressive disclosure）。`SKILL.md` 仅作路由，**按需**读取下列 `references/` 与 `skills/`：

| 任务 | 读取 / 调用 | 关键词（grep 线索） |
|------|------------|---------------------|
| 商店曝光 vs 转化诊断、关键词四层、字符预算、本地化、商店实验 | [references/store-discovery-and-aso-playbook.md](references/store-discovery-and-aso-playbook.md) | ASO, 关键词分层, 字符预算, 副标题, 本地化, 商店实验 |
| 单位经济、权益分层、价格阶梯、地区 PPP、付费墙时机与实验护栏 | [references/paywall-and-pricing-playbook.md](references/paywall-and-pricing-playbook.md) | 付费墙, paywall, 订阅定价, 年付锚点, PPP, LTV, 试用 |
| 目录与 entitlement 解耦、七态状态机、webhook 幂等、双端门控、沙箱八路径 | [references/subscription-integration-playbook.md](references/subscription-integration-playbook.md) | IAP, RevenueCat, entitlement, 状态机, 幂等, 恢复购买, 沙箱 |
| 提审健康检查、拒审五分类、灰度回滚、评论运营、六段漏斗复盘 | [references/launch-review-and-growth-loop.md](references/launch-review-and-growth-loop.md) | 提审, 拒审, Guideline, 灰度, 回滚阈值, 评论聚类, 漏斗 |
| 落地：商店元数据审计与列表改版 | [skills/aso-metadata-optimization/SKILL.md](skills/aso-metadata-optimization/SKILL.md) | ASO, 商店元数据, 截图, 关键词字段, CVR |
| 落地：付费墙与订阅定价方案 | [skills/paywall-subscription-design/SKILL.md](skills/paywall-subscription-design/SKILL.md) | 付费墙, 订阅层级, 价格锚点, 试用期, 地区定价 |
| 落地：内购与权益门控接入验收 | [skills/iap-entitlement-integration/SKILL.md](skills/iap-entitlement-integration/SKILL.md) | 应用内购买, IAP, RevenueCat, 权益门控, 恢复购买 |
| 落地：商店提审、发布与增长实验闭环 | [skills/store-launch-experiments/SKILL.md](skills/store-launch-experiments/SKILL.md) | App Store Connect, 审核被拒, 分阶段发布, 商店实验 |

> 路由规则：先按任务判断属于「商店分发 / 变现定价 / 接入一致性 / 发布复盘」哪一类方法论 → 读对应 `references/`；要执行具体动作 → 调对应 `skills/` 子技能。

## 内置脚本（确定性、可重复执行）

- `scripts/store_metadata_gate.py --input <json> --strict --json` — 校验标题/副标题/关键词字符预算、重复词、隐私政策 URL、截图尺寸与实验单变量/护栏
- `scripts/subscription_catalog_gate.py --input <json> --strict --json` — 复算年付折合月价与节省比例、校验 entitlement 映射、七态状态机、幂等键与沙箱八路径

两脚本均支持 `--help` 与 `--selfcheck`（内置好/坏样本验证门禁未静默失效），不联网、不连商店后台。

```bash
python3 scripts/store_metadata_gate.py --input assets/store-metadata.example.json --strict --json
python3 scripts/store_metadata_gate.py --selfcheck --json
python3 scripts/subscription_catalog_gate.py --input assets/subscription-catalog.example.json --strict --json
python3 scripts/subscription_catalog_gate.py --selfcheck --json
```

## 模板资源

- [assets/store-metadata.example.json](assets/store-metadata.example.json) — 商店元数据门禁输入样例
- [assets/subscription-catalog.example.json](assets/subscription-catalog.example.json) — 订阅目录与付费墙配置样例
- [assets/paywall-experiment-template.md](assets/paywall-experiment-template.md) — 商店/付费墙实验预登记与复盘模板
- [assets/launch-readiness-checklist.md](assets/launch-readiness-checklist.md) — 商店提审与发布就绪清单

## 核心原则（始终遵循）

1. **先诊断漏斗再动手**：曝光、点击、安装、激活、订阅、留存各对应不同杠杆，禁止「下载不好就改标题」。
2. **数字必须可复算**：字符数、折合月价、节省比例、状态开窗均由脚本或公式复算，禁止手填不一致结果。
3. **实验单变量 + 质量护栏**：一次只改一个变量，同时看安装后留存/退款，防止低质流量换高 CVR。
4. **合规先于增长**：不刷量刷评、不做暗黑模式、不隐藏取消与续费披露、不做审核规避或反检测对抗。
5. **渐进式加载**：先读路由与对应 `references/`，再调子技能；不凭记忆猜平台字符上限或价格档。
6. **明确边界**：只出商店增长与变现方案及门禁报告，不替用户拍板定价，不替代代码打包与服务端实现。

## 与其他技能协作

- 应用开发、签名打包、上架 CI 与真机 QA → `skills-repo/mobile-developer`
- Web SEO / 着陆页 CRO / 广告投放 → `skills-repo/marketing-master`
- 商店收款之外的支付网关与电商运营 → `skills-repo/ecommerce-master`
- 产品需求与用户研究 → `skills-repo/product-manager`
- 隐私合规与安全审计 → `skills-repo/security-guardian`
