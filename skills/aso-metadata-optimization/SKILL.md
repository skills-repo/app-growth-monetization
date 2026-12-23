---
name: aso-metadata-optimization
description: >-
  应用商店优化（ASO）与元数据工程：关键词分层研究、标题/副标题/关键词字段字符预算分配、
  截图与预览视频转化设计、商店列表 A/B 实验与本地化，输出可复核的元数据改版清单。
  触发词："ASO"、"应用商店优化"、"App Store 关键词"、"商店元数据"、"商店截图优化"、"商店转化"。
source:
  type: derived
  repo: appeeky/aso-skills
  path: plugin/skills/aso-audit/SKILL.md
  version: 1.0.0
  updated: 2026-12-01
  url: https://github.com/appeeky/aso-skills/blob/main/plugin/skills/aso-audit/SKILL.md
  upstream: https://skills.sh/appeeky/aso-skills/aso-audit
  derives_from: "改编自 appeeky/aso-skills（aso-audit 5398 / ab-test-store-listing 3865 / keyword-research 4510 / android-aso 3528 installs，⭐2453，2026-12-01 活跃），并吸收 coreyhaines31/marketingskills@aso（108522 installs）与 rorkai/app-store-connect-cli-skills@asc-aso-audit（7227 installs）的商店审计视角；本地化为个人/小团队可执行的字符预算与实验清单。"
metadata:
  author: skills-repo
  category: 应用增长变现
  difficulty: 进阶
  version: 1.0.0
---

# 应用商店优化与元数据（ASO）

> 把 AI 变成应用商店的「搜索分发 + 列表转化」搭档：先量化字符预算与关键词覆盖，再设计可归因的商店实验，不靠堆砌热词猜排名。

## 何时使用

- 新应用上架前，需要设计标题、副标题、关键词字段与截图顺序
- 商店自然下载停滞，需要审计元数据并定位「曝光不足」还是「转化不足」
- 准备做商店列表 A/B 测试（Product Page Optimization / 自定义产品页）或季节性改版
- 面向多语言/多地区发布，需要按本地搜索习惯重做关键词与截图文案

不用于应用代码开发或签名打包（归 `skills-repo/mobile-developer`），也不用于 Web SEO（归 `skills-repo/marketing-master`）。完整决策树见 [references/store-discovery-and-aso-playbook.md](../../references/store-discovery-and-aso-playbook.md)。

## 工作流程

1. **分离问题**：先拆「搜索曝光（Impressions）→ 列表转化（CVR）→ 安装后激活」三段漏斗。曝光低做关键词与相关性；点击低做图标/首屏截图/标题；安装低做价值主张与定价预期对齐。
2. **关键词分层**：建立四层词表——品牌词、核心品类词、场景/痛点长尾词、竞品替代词。按「搜索量 × 相关性 ÷ 竞争强度」排序，剔除与应用功能不符的高流量词（D128 式语义假阳性同样适用于 ASO）。
3. **字符预算分配**：iOS 标题 30 字符、副标题 30 字符、关键词字段 100 字符（逗号后不加空格、不重复标题与副标题已覆盖词、不做无意义复数）；Google Play 标题 30 字符、短描述 80 字符、长描述 4000 字符。把高相关核心词放标题，长尾与同义词放关键词字段。
4. **视觉资产对齐**：首 1–3 张截图决定 70% 以上的第一屏判断；每张截图只讲一个价值点，配可读的大字标题；预览视频前 3 秒展示核心交互。截图文案与标题关键词保持一致，避免「商店承诺与打开后体验不符」。
5. **实验化改版**：一次只改一个主变量（标题 / 首图 / 预览视频 / 价格锚点），固定地区与流量来源，跑满平台建议周期并同时监控安装转化率与安装后 D1 留存——只用「下载变多」判胜会引入低质流量。
6. **门禁复核**：把元数据写入 [assets/store-metadata.example.json](../../assets/store-metadata.example.json) 的结构，运行 [scripts/store_metadata_gate.py](../../scripts/store_metadata_gate.py) 校验字符预算、必填隐私政策 URL 与截图覆盖，再提交商店后台。

## 输出结构

| 段落 | 内容 | 篇幅 |
|------|------|------|
| 漏斗诊断 | 曝光 / CVR / 激活三段定位主瓶颈 | 5–8 行 |
| 关键词矩阵 | 四层词表 + 优先级 + 落地字段 | 1 张表 |
| 元数据改版 | 标题 / 副标题 / 关键词 / 描述前后对比 | 1 张表 |
| 实验计划 | 单一变量、地区、周期、护栏指标 | 1 张表 |

## 质量红线

- **不堆无关热词**：关键词与应用核心功能不符会拉低相关性并触发审核风险。
- **不虚构排名或搜索量**：拿不到平台官方搜索量（Apple Search Ads / Play Console）时标注「无权威数据」，只做相对优先级排序。
- **不承诺平台无法保证的排名**：输出改版建议与实验假设，不写「必上榜」。
- **不绕过平台规则**：不做关键词隐藏、诱导评分、刷量或反检测对抗。

## 自检清单

- [ ] 已区分曝光问题与转化问题，而非直接重写标题
- [ ] 关键词字段与标题/副标题无重复且未超字符预算
- [ ] 隐私政策 URL、年龄分级与权限用途文案齐备
- [ ] 每个改版都对应单一变量实验与安装后质量护栏
- [ ] `store_metadata_gate.py --strict` 通过
