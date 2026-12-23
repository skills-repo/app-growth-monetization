---
name: store-launch-experiments
description: >-
  商店提审、版本发布与增长实验闭环：App Store Connect / Play Console 提审健康检查、
  拒审归因与申诉、版本节奏与灰度、评分评论运营、商店实验与留存/UA 归因复盘。
  触发词："App Store 提审"、"审核被拒"、"asc release"、"版本发布"、"商店实验"、"评分评论"、"上架检查"。
source:
  type: derived
  repo: rorkai/app-store-connect-cli-skills
  path: skills/asc-release-flow/SKILL.md
  version: 1.0.0
  updated: 2026-12-18
  url: https://github.com/rorkai/app-store-connect-cli-skills/blob/main/skills/asc-release-flow/SKILL.md
  upstream: https://skills.sh/rorkai/app-store-connect-cli-skills/asc-release-flow
  derives_from: "改编自 rorkai/app-store-connect-cli-skills（asc-release-flow 9437 / asc-submission-health 9184 installs，⭐1202，2026-12-18 活跃）、appeeky/aso-skills（ab-test-store-listing 3865 installs / review-management）与 dpearson2699/swift-ios-skills（app-store-review 5380 / app-store-optimization 3537 installs，2026-12-14 活跃）；本地化为发布前检查与发布后实验闭环。"
metadata:
  author: skills-repo
  category: 应用增长变现
  difficulty: 进阶
  version: 1.0.0
---

# 商店发布与增长实验闭环（Store Launch & Experiments）

> 把 AI 变成上架与迭代的发布搭档：提审前用清单消掉高频拒因，发布后用商店实验与留存数据判断增长动作是否真的有效。

## 何时使用

- 准备提交新版本到 App Store Connect / Google Play Console，需要做提审健康检查
- 收到商店拒审（Guideline 违规、隐私披露不一致、崩溃、支付绕过等），需要归因与整改
- 组织分阶段发布 / TestFlight / 内部测试轨道与回滚预案
- 需要规划商店列表实验、评分评论运营与版本发布后的漏斗复盘

不用于代码构建、签名与 CI 流水线（归 `skills-repo/mobile-developer`），也不用于付费墙定价本身（见 [skills/paywall-subscription-design/SKILL.md](../paywall-subscription-design/SKILL.md)）。发布与复盘 playbook 见 [references/launch-review-and-growth-loop.md](../../references/launch-review-and-growth-loop.md)。

## 工作流程

1. **提审健康检查**：核对版本号单调递增、隐私政策 URL 可达、权限用途文案与 Info.plist/Manifest 一致、隐私营养标签与 SDK 数据采集一致、内购/订阅披露齐全、账号审核凭据有效。把检查项落到 [assets/launch-readiness-checklist.md](../../assets/launch-readiness-checklist.md)，并用 [scripts/store_metadata_gate.py](../../scripts/store_metadata_gate.py) 校验商店元数据。
2. **真机冒烟**：在目标系统版本与真实设备完成冷启动、首购/恢复购买、断网降级、权限拒绝路径；模拟器通过不构成提审证据。
3. **拒审归因**：把拒审理由映射到「元数据/隐私/功能完整性/支付与合规/稳定性」五类，逐条给出证据与整改项；属平台政策争议的走正式申诉，不做绕过审核或反检测对抗。
4. **分阶段发布**：先内部测试或低比例灰度，监控崩溃率、ANR、付费失败率与差评关键词；设定明确的暂停/回滚阈值后再放量。
5. **商店实验**：每次只改一个变量（首图 / 标题 / 预览视频 / 价格锚点），固定地区与渠道，跑满实验周期，同时看安装转化与 D1/D7 留存，防止用低质流量换高 CVR。
6. **评论与版本复盘**：按主题聚类差评并回链到下个版本 backlog；用「曝光 → 点击 → 安装 → 激活 → 订阅 → D30 留存」漏斗复盘，把结论写回下一轮 ASO 与定价假设（见 [skills/aso-metadata-optimization/SKILL.md](../aso-metadata-optimization/SKILL.md)）。

## 输出结构

| 段落 | 内容 | 篇幅 |
|------|------|------|
| 提审结论 | READY / BLOCKED + 阻断项清单 | 5–8 行 |
| 拒审归因（如有） | 拒因分类 × 证据 × 整改 × 复核方式 | 1 张表 |
| 灰度与回滚 | 阶段比例、监控指标、暂停阈值 | 1 张表 |
| 发布后漏斗 | 六段漏斗 × 基线 × 当前 × 下一动作 | 1 张表 |

## 质量红线

- **不做审核规避**：不隐藏受限功能、不做反检测、不诱导评分、不刷下载或评论。
- **不虚构商店数据**：没有 App Store Connect / Play Console 官方数据时标注「待采集」，不编造排名与转化率。
- **不手工改版本号绕过单调性**：版本号与构建号按发布流水线递增。
- **发布与变现分离**：付费失败率异常先查接入状态机（见 [skills/iap-entitlement-integration/SKILL.md](../iap-entitlement-integration/SKILL.md)），不先归咎于商店流量。

## 自检清单

- [ ] 提审健康检查与真机冒烟逐项留痕
- [ ] 隐私政策、营养标签、权限用途与采集行为一致
- [ ] 灰度比例、监控指标与回滚阈值已预先写明
- [ ] 商店实验为单一变量且包含安装后质量护栏
- [ ] `store_metadata_gate.py --strict` 通过
