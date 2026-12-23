#!/usr/bin/env python3
"""应用商店元数据确定性门禁：字符预算、去重、隐私披露、截图与实验护栏。

用法：
  python3 store_metadata_gate.py --input assets/store-metadata.example.json --strict --json
  python3 store_metadata_gate.py --selfcheck --json
"""
import argparse
import json
import sys

TITLE_LIMIT = 30
SUBTITLE_LIMIT = 30
KEYWORDS_LIMIT = 100
SHORT_LIMIT = 80
LONG_LIMIT = 4000

ERROR_CODES = {
    "E001_TITLE_EMPTY",
    "E002_TITLE_OVER_LIMIT",
    "E003_SUBTITLE_OVER_LIMIT",
    "E004_KEYWORDS_OVER_LIMIT",
    "E005_KEYWORD_DUPLICATE",
    "E006_PRIVACY_URL_MISSING",
    "E007_SCREENSHOT_INSUFFICIENT",
    "E008_IPHONE_65_MISSING",
    "E009_EMPTY_KEYWORDS",
}
WARNING_CODES = {
    "W001_SHORT_DESCRIPTION_OVER_LIMIT",
    "W002_LONG_DESCRIPTION_OVER_LIMIT",
    "W003_AGE_RATING_INCOMPLETE",
    "W004_PERMISSION_PURPOSE_INCONSISTENT",
    "W005_EXPERIMENT_NOT_SINGLE_VARIABLE",
    "W006_EXPERIMENT_GUARDRAILS_MISSING",
}


def audit(data):
    findings = []

    def add(code, level, detail):
        findings.append({"code": code, "level": level, "detail": detail})

    title = str(data.get("title") or "").strip()
    subtitle = str(data.get("subtitle") or "").strip()
    app_name = str(data.get("app_name") or title).strip()
    platform = str(data.get("platform") or "both").lower()
    keywords = data.get("keywords") or []
    if not isinstance(keywords, list):
        keywords = []
    keywords = [str(k).strip() for k in keywords if str(k).strip()]
    kw_field = ",".join(keywords)

    if not title:
        add("E001_TITLE_EMPTY", "error", "商店标题为空")
    elif len(title) > TITLE_LIMIT:
        add("E002_TITLE_OVER_LIMIT", "error", f"标题 {len(title)} 字符 > {TITLE_LIMIT}")

    if platform in ("ios", "both") and len(subtitle) > SUBTITLE_LIMIT:
        add("E003_SUBTITLE_OVER_LIMIT", "error", f"副标题 {len(subtitle)} 字符 > {SUBTITLE_LIMIT}")

    if len(kw_field) > KEYWORDS_LIMIT:
        add("E004_KEYWORDS_OVER_LIMIT", "error", f"关键词字段 {len(kw_field)} 字符 > {KEYWORDS_LIMIT}")
    if not keywords:
        add("E009_EMPTY_KEYWORDS", "error", "关键词列表为空")

    existing = set()
    for token in (app_name, title, subtitle):
        for part in str(token).lower().replace(",", " ").split():
            existing.add(part)
    for kw in keywords:
        if kw.lower() in existing:
            add("E005_KEYWORD_DUPLICATE", "error", f"关键词与标题/副标题/应用名重复: {kw}")
        existing.add(kw.lower())

    url = str(data.get("privacy_policy_url") or "").strip()
    if not url.startswith("https://"):
        add("E006_PRIVACY_URL_MISSING", "error", "隐私政策 URL 缺失或非 https://")

    shots = data.get("screenshots") or []
    if not isinstance(shots, list):
        shots = []
    if len(shots) < 3:
        add("E007_SCREENSHOT_INSUFFICIENT", "error", f"截图 {len(shots)} 张 < 3")
    if platform in ("ios", "both"):
        sizes = [str(s.get("device", "")) for s in shots if isinstance(s, dict)]
        if not any("6.5" in s for s in sizes):
            add("E008_IPHONE_65_MISSING", "error", "缺少 6.5 英寸截图尺寸覆盖")

    if platform in ("android", "both"):
        short = str(data.get("short_description") or "")
        long_d = str(data.get("long_description") or "")
        if len(short) > SHORT_LIMIT:
            add("W001_SHORT_DESCRIPTION_OVER_LIMIT", "warning", f"短描述 {len(short)} > {SHORT_LIMIT}")
        if len(long_d) > LONG_LIMIT:
            add("W002_LONG_DESCRIPTION_OVER_LIMIT", "warning", f"长描述 {len(long_d)} > {LONG_LIMIT}")

    if data.get("age_rating_completed") is False:
        add("W003_AGE_RATING_INCOMPLETE", "warning", "年龄分级问卷未完成")
    if data.get("permission_purpose_consistent") is False:
        add("W004_PERMISSION_PURPOSE_INCONSISTENT", "warning", "权限用途文案与声明不一致")

    exp = data.get("experiment") or {}
    if isinstance(exp, dict) and exp:
        variables = exp.get("variables") or []
        if not isinstance(variables, list):
            variables = []
        if len(variables) != 1 or exp.get("single_variable") is not True:
            add("W005_EXPERIMENT_NOT_SINGLE_VARIABLE", "warning", "商店实验未限定单一变量")
        if not (exp.get("guardrails") or []):
            add("W006_EXPERIMENT_GUARDRAILS_MISSING", "warning", "商店实验缺少安装后质量护栏指标")

    errors = [f for f in findings if f["level"] == "error"]
    warnings = [f for f in findings if f["level"] == "warning"]
    return {"errors": errors, "warnings": warnings, "error_count": len(errors), "warning_count": len(warnings)}


def good_sample():
    return {
        "app_name": "FocusLog",
        "platform": "both",
        "title": "FocusLog 专注计时",
        "subtitle": "习惯打卡与每日复盘",
        "keywords": ["习惯追踪", "番茄钟", "daily routine", "专注计时器"],
        "short_description": "用专注计时与习惯打卡建立可坚持的日常节奏。",
        "long_description": "专注计时、习惯追踪与每日复盘，支持离线记录与隐私优先的本地存储。",
        "privacy_policy_url": "https://example.com/privacy",
        "screenshots": [
            {"locale": "zh-Hans", "device": "6.5"},
            {"locale": "zh-Hans", "device": "6.5"},
            {"locale": "zh-Hans", "device": "6.5"},
        ],
        "age_rating_completed": True,
        "permission_purpose_consistent": True,
        "experiment": {"variables": ["first_screenshot"], "single_variable": True, "guardrails": ["d1_retention"]},
    }


def bad_sample():
    d = good_sample()
    d["title"] = "FocusLog 超长标题用于测试字符预算溢出与阻断判定并强制超过三十个字符上限"
    d["subtitle"] = "副标题同样故意写得非常非常长以触发字符上限阻断并且明确超过三十个字符"
    d["keywords"] = ["FocusLog", "番茄钟", "daily routine", "专注计时器"]
    d["privacy_policy_url"] = "http://example.com/privacy"
    d["screenshots"] = [{"locale": "zh-Hans", "device": "5.5"}]
    d["age_rating_completed"] = False
    d["permission_purpose_consistent"] = False
    d["experiment"] = {"variables": ["title", "first_screenshot"], "single_variable": False, "guardrails": []}
    return d


def selfcheck():
    ok = audit(good_sample())
    bad = audit(bad_sample())
    got_bad = {f["code"] for f in bad["errors"]}
    expected_bad = {
        "E002_TITLE_OVER_LIMIT", "E003_SUBTITLE_OVER_LIMIT", "E005_KEYWORD_DUPLICATE",
        "E006_PRIVACY_URL_MISSING", "E007_SCREENSHOT_INSUFFICIENT", "E008_IPHONE_65_MISSING",
    }
    # 故意构造空标题，补齐 E001 覆盖
    empty = good_sample()
    empty["title"] = ""
    got_bad |= {f["code"] for f in audit(empty)["errors"]}
    expected_bad.add("E001_TITLE_EMPTY")
    no_kw = good_sample()
    no_kw["keywords"] = []
    got_bad |= {f["code"] for f in audit(no_kw)["errors"]}
    expected_bad.add("E009_EMPTY_KEYWORDS")
    long_kw = good_sample()
    long_kw["keywords"] = ["关键词" * 40]
    got_bad |= {f["code"] for f in audit(long_kw)["errors"]}
    expected_bad.add("E004_KEYWORDS_OVER_LIMIT")

    bad_warn = {f["code"] for f in bad["warnings"]}
    expected_warn = {"W003_AGE_RATING_INCOMPLETE", "W004_PERMISSION_PURPOSE_INCONSISTENT",
                     "W005_EXPERIMENT_NOT_SINGLE_VARIABLE", "W006_EXPERIMENT_GUARDRAILS_MISSING"}
    passed = (ok["error_count"] == 0 and ok["warning_count"] == 0
              and expected_bad <= got_bad and expected_warn <= bad_warn)
    return {
        "passed": passed,
        "good": {"errors": ok["error_count"], "warnings": ok["warning_count"]},
        "bad_errors_detected": sorted(got_bad & expected_bad),
        "bad_warnings_detected": sorted(bad_warn & expected_warn),
        "missing": sorted((expected_bad - got_bad) | (expected_warn - bad_warn)),
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", help="商店元数据 JSON 文件路径")
    p.add_argument("--strict", action="store_true", help="有 error 时退出 1")
    p.add_argument("--json", action="store_true", help="以 JSON 输出")
    p.add_argument("--selfcheck", action="store_true", help="运行内置好/坏样本自检")
    a = p.parse_args()

    if a.selfcheck:
        r = selfcheck()
        print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else json.dumps(r, ensure_ascii=False))
        return 0 if r["passed"] else 1
    if not a.input:
        p.error("需要 --input 或 --selfcheck")
    with open(a.input, encoding="utf-8") as f:
        data = json.load(f)
    r = audit(data)
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else json.dumps(r, ensure_ascii=False))
    return 1 if (a.strict and r["error_count"] > 0) else 0


if __name__ == "__main__":
    sys.exit(main())
