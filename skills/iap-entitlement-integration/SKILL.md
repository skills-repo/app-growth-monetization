---
name: iap-entitlement-integration
description: >-
  应用内购买与订阅权益接入：StoreKit / Play Billing / RevenueCat 目录建模、
  收据与购买状态机、权益门控幂等、恢复购买与沙箱测试清单，输出可复现的接入与验收方案。
  触发词："应用内购买"、"IAP"、"RevenueCat"、"权益门控"、"订阅状态机"、"恢复购买"、"沙箱测试"。
source:
  type: derived
  repo: revenuecat/ai-toolkit
  path: revenuecat/skills/entitlements-gate/SKILL.md
  version: 1.0.0
  updated: 2026-12-23
  url: https://github.com/revenuecat/ai-toolkit/blob/main/revenuecat/skills/entitlements-gate/SKILL.md
  upstream: https://skills.sh/revenuecat/ai-toolkit/revenuecat-entitlements-gate
  derives_from: "改编自 revenuecat/ai-toolkit（revenuecat-entitlements-gate 1094 / integrate-revenuecat 1747 / revenuecat-purchase-flow 1244 / revenuecat-testing-setup 1163 installs，⭐83，2026-12-23 活跃）与 capawesome-team/skills@capacitor-in-app-purchases（1779 installs）；本地化为跨栈的目录建模与验收清单，不绑定单一 SDK。"
metadata:
  author: skills-repo
  category: 应用增长变现
  difficulty: 专家
  version: 1.0.0
---

# 应用内购买与权益门控（IAP & Entitlement Integration）

> 把 AI 变成订阅接入的验收搭档：让「用户付了钱」到「功能真正解锁」之间的每一步状态都可追踪、可幂等、可复测。

## 何时使用

- 首次接入 App Store / Google Play 订阅与一次性内购，需要设计产品目录与权益映射
- 引入 RevenueCat / Superwall 等中间层，需要梳理客户 ID、webhook 与 entitlements 语义
- 出现「已扣款未解锁」「换设备丢失订阅」「取消后仍能使用」等权益一致性问题
- 上线前需要一份沙箱 / 生产购买与恢复流程的验收清单

不用于前端付费墙视觉与文案设计（见 [skills/paywall-subscription-design/SKILL.md](../paywall-subscription-design/SKILL.md)），也不用于 App 签名打包（归 `skills-repo/mobile-developer`）。完整状态机与坑位见 [references/subscription-integration-playbook.md](../../references/subscription-integration-playbook.md)。

## 工作流程

1. **目录建模**：先列 `product_id → 类型（订阅/一次性/消耗型）→ 时长 → 地区价格档 → entitlement` 映射表；entitlement 用抽象能力名（如 `pro_access`）而非产品 ID，避免促销或换档时到处改代码。
2. **身份与幂等**：明确用户标识策略（自有账号 ID 优先于设备 ID），购买回调按 `transaction_id` 幂等处理；重复 webhook、乱序到达、客户端重试都不得重复发放或回收权益。
3. **订阅状态机**：覆盖 `active / trialing / grace_period / billing_retry / expired / canceled_pending / revoked` 七态，并定义每态对应的功能开放范围；宽限期与账单重试期不应立刻锁死付费功能。
4. **客户端与服务端双层门控**：客户端用缓存权益做即时体验，敏感或跨设备权益以服务端校验为准；网络失败时只允许只读缓存，不默认放行也不误锁付费用户。
5. **恢复购买与客服**：显式提供「恢复购买」入口；按平台规则处理退款撤销与家庭共享；给出可核对的诊断信息（不含支付凭证明文）。
6. **沙箱验收**：逐条跑通首购、升级/降级、试用转付费、取消、恢复购买、宽限期、退款撤销、换设备登录八条路径，记录实际状态与预期状态差异；用 [scripts/subscription_catalog_gate.py](../../scripts/subscription_catalog_gate.py) 校验目录配置完整性。

## 输出结构

| 段落 | 内容 | 篇幅 |
|------|------|------|
| 目录映射 | product_id × entitlement × 价格档 × 平台 | 1 张表 |
| 状态机 | 七态定义、迁移条件、功能开窗 | 1 张表 |
| 幂等与恢复 | 事务键、webhook 去重、恢复购买流程 | 200–400 字 |
| 验收矩阵 | 八条路径 × 预期 × 实测 × 证据 | 1 张表 |

## 质量红线

- **不把 receipt 当可信来源在客户端自验**：涉及高价值权益必须服务端验证或经可信中间层确认。
- **不记录支付凭证明文**：日志只保留脱敏 transaction_id 与状态，不落卡号、令牌或客户隐私。
- **不自行实现绕过商店计费的支付路径**：遵守平台当期政策与地区法规。
- **不假设「取消 = 立即失效」**：到期前权益保留与退款撤销是两条不同规则。

## 自检清单

- [ ] 产品 ID 与 entitlement 解耦，映射表完整
- [ ] 七态状态机与宽限期/重试期策略已写明
- [ ] webhook 按 transaction_id 幂等且有乱序处理
- [ ] 恢复购买入口与八条沙箱路径验收留痕
- [ ] `subscription_catalog_gate.py --strict` 通过
