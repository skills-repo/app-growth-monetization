# AGENTS.md — app-growth-monetization 使用指引

## 加载顺序

1. 先读 [SKILL.md](SKILL.md) 的路由表判断任务类型，不要一次性加载全部子技能与 playbook。
2. 漏斗诊断、定价或接入决策 → 按需读 [references/](references/) 对应篇目。
3. 具体执行动作 → 调用 [skills/](skills/) 下的单个子技能。
4. 元数据与订阅目录门禁 → 用 [scripts/](scripts/) 两个脚本；输入模板从 [assets/](assets/) 复制。

## 工作纪律

- 先分清「曝光 → 点击 → 安装 → 激活 → 订阅 → D30 留存」哪段是主瓶颈，再选杠杆。
- 字符数、折合月价、节省比例、状态开窗必须可复算，禁止手填与输入表不一致的数字。
- 无平台官方数据时标注「待采集」，不编造搜索量、排名、转化率或收入预测。
- 商店/付费墙实验单变量 + 安装后质量护栏，不提前停实验、不把低质流量当增长。
- 合规红线：不刷量刷评、不做暗黑模式、不隐藏取消与续费披露、不做审核规避或反检测对抗、不引导绕过商店计费。
- 发布前跑 `scripts/store_metadata_gate.py --strict --json` 与（涉及订阅时）`scripts/subscription_catalog_gate.py --strict --json`。

## 子技能回链

在 `skills/<name>/SKILL.md` 中引用 L2 playbook 必须用相对深度 `../../references/x.md`，
禁止写 `references/x.md`（会从子技能目录解析到不存在的路径）。

## 协作与边界

- 应用开发、签名打包、上架 CI 与真机 QA → `skills-repo/mobile-developer`。
- Web SEO / 着陆页 CRO / 广告投放 → `skills-repo/marketing-master`；支付网关与电商运营 → `skills-repo/ecommerce-master`。
- 产品需求与用户研究 → `skills-repo/product-manager`；隐私合规与安全审计 → `skills-repo/security-guardian`。
- 本库只做商店分发、订阅变现方法论与确定性门禁，不替代应用打包与服务端实现。
