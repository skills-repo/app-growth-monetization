# 应用增长与订阅变现（app-growth-monetization）

> 应用商店 ASO 与元数据优化、付费墙与订阅定价、应用内购买与权益门控、商店提审发布与增长实验闭环技能库（superpower Level A）。

把 AI 助手变成应用商店侧的获客与变现搭档：先分清曝光、转化、付费与留存瓶颈，再用可复算的元数据与订阅配置交付。
四个子技能均改编自公开社区/官方 agent skills，全部 `derived`。仅做方法论与确定性门禁，不替代应用打包与服务端实现。

## 安装

```bash
# 整库安装（推荐）：拿到路由层 + 全部 references/scripts/assets
npx skills add skills-repo/app-growth-monetization

# 单技能安装：只要某一个细粒度能力
npx skills add skills-repo/app-growth-monetization@aso-metadata-optimization
npx skills add skills-repo/app-growth-monetization@paywall-subscription-design
npx skills add skills-repo/app-growth-monetization@iap-entitlement-integration
npx skills add skills-repo/app-growth-monetization@store-launch-experiments
```

## 技能清单

| 子技能 | 覆盖 | 来源 |
|--------|------|------|
| `aso-metadata-optimization` | 关键词四层、标题/副标题/关键词字符预算、截图与预览视频、商店列表 A/B 实验 | derived ← `appeeky/aso-skills`（aso-audit 5398 installs，⭐2453，2026-12-01 活跃）+ `coreyhaines31/marketingskills@aso`（108522）+ `rorkai/app-store-connect-cli-skills@asc-aso-audit`（7227） |
| `paywall-subscription-design` | 权益分层、价格阶梯与年付锚点、地区 PPP、付费墙时机、试用与挽回、实验护栏 | derived ← `coreyhaines31/marketingskills@paywalls`（103032 installs，⭐68085，2026-12-22 活跃）+ `appeeky/aso-skills`（paywall-optimization 2564 / subscription-lifecycle 3074） |
| `iap-entitlement-integration` | product_id→entitlement 映射、七态订阅状态机、webhook 幂等、双端门控、恢复购买与沙箱八路径 | derived ← `revenuecat/ai-toolkit`（revenuecat-entitlements-gate 1094 / integrate-revenuecat 1747 installs，2026-12-23 活跃）+ `capawesome-team/skills@capacitor-in-app-purchases`（1779） |
| `store-launch-experiments` | App Store Connect / Play Console 提审检查、拒审五分类、分阶段发布与回滚、评论聚类、六段漏斗复盘 | derived ← `rorkai/app-store-connect-cli-skills`（asc-release-flow 9437 / asc-submission-health 9184 installs，2026-12-18 活跃）+ `appeeky/aso-skills@ab-test-store-listing`（3865）+ `dpearson2699/swift-ios-skills@app-store-review`（5380） |

## 架构（superpower Level A）

```
SKILL.md          L1 路由层（唯一入口）
references/       L2 深层 playbook（4 篇，按需加载）
skills/           L3 细粒度子技能（4 个，可单独安装）
scripts/          L4 确定性门禁脚本（2 个，带 --selfcheck）
assets/           L5 可复用模板（4 个）
```

四篇 references 主题：商店分发与 ASO 决策、付费墙与订阅定价、订阅接入与权益一致性、商店提审发布与增长闭环。

## 确定性脚本

```bash
python3 scripts/store_metadata_gate.py --help
python3 scripts/store_metadata_gate.py --input assets/store-metadata.example.json --strict --json
python3 scripts/store_metadata_gate.py --selfcheck --json
python3 scripts/subscription_catalog_gate.py --help
python3 scripts/subscription_catalog_gate.py --input assets/subscription-catalog.example.json --strict --json
python3 scripts/subscription_catalog_gate.py --selfcheck --json
```

脚本只做字符预算、去重、价格复算、状态机覆盖与验收项完整性的确定性门禁，不联网、不连商店后台、不提供排名或收入承诺。

## 边界

- 应用代码开发、签名打包、上架 CI 与设备 QA → `skills-repo/mobile-developer`
- Web SEO / 着陆页 CRO / 广告投放 → `skills-repo/marketing-master`
- 支付网关与电商店铺运营 → `skills-repo/ecommerce-master`
- 产品需求与用户研究 → `skills-repo/product-manager`

## 来源与授权

子技能全部改编自公开 agent skills，来源 URL 与上游路径见各子技能 `source` 字段；
上游路径已用 `gh api repos/<o>/<r>/git/trees/HEAD?recursive=1` 实测。采用 MIT 许可证。
改编遵循上游许可：本地化重写方法论、保留来源标注，未复制大数据文件。

## 合规声明

本技能库不做刷量刷评、暗黑模式、审核规避、反检测或绕过商店计费；所有平台字符上限、价格档位与政策以 App Store / Google Play 当期官方文档为准。
