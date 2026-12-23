#!/usr/bin/env python3
"""订阅目录与付费墙配置确定性门禁：价格复算、权益映射、状态机与幂等验收。

用法：
  python3 subscription_catalog_gate.py --input assets/subscription-catalog.example.json --strict --json
  python3 subscription_catalog_gate.py --selfcheck --json
"""
import argparse
import json
import sys

REQUIRED_STATES = {
    "active", "trialing", "grace_period", "billing_retry",
    "canceled_pending", "expired", "revoked",
}
REQUIRED_SANDBOX = {
    "first_purchase", "trial_to_paid", "cancel_before_expiry", "upgrade_downgrade",
    "grace_period", "restore_purchase", "refund_revoke", "offline_degraded",
}


def audit(data):
    findings = []

    def add(code, level, detail):
        findings.append({"code": code, "level": level, "detail": detail})

    products = data.get("products") or []
    if not isinstance(products, list):
        products = []
    entitlements = set(data.get("entitlements") or [])
    ids = set()
    monthly_price = None
    annual_price = None

    for prod in products:
        if not isinstance(prod, dict):
            add("E001_PRODUCT_SCHEMA", "error", "产品条目必须是对象")
            continue
        pid = str(prod.get("id") or "").strip()
        if not pid:
            add("E002_PRODUCT_ID_EMPTY", "error", "存在空 product_id")
        elif pid in ids:
            add("E003_DUPLICATE_PRODUCT_ID", "error", f"product_id 重复: {pid}")
        ids.add(pid)

        ent = str(prod.get("entitlement") or "").strip()
        if ent not in entitlements:
            add("E004_UNKNOWN_ENTITLEMENT", "error", f"{pid} 的 entitlement 未在目录声明: {ent}")

        price = prod.get("price")
        if not isinstance(price, (int, float)) or price <= 0:
            add("E005_INVALID_PRICE", "error", f"{pid} 价格必须 > 0: {price}")
        if prod.get("price_tier_valid") is False:
            add("E006_PRICE_TIER_INVALID", "error", f"{pid} 不在平台允许的价格档位内")

        dur = str(prod.get("duration") or "").lower()
        if dur == "monthly" and isinstance(price, (int, float)):
            monthly_price = price
        elif dur == "annual" and isinstance(price, (int, float)):
            annual_price = price

    paywall = data.get("paywall") or {}
    if not isinstance(paywall, dict):
        paywall = {}
    trial_days = paywall.get("trial_days") or 0
    if trial_days > 0:
        if paywall.get("auto_renew_disclosed") is not True:
            add("E007_AUTO_RENEW_UNDISCLOSED", "error", "试用期未披露到期自动续费金额与日期")
        if paywall.get("cancel_path_disclosed") is not True:
            add("E008_CANCEL_UNDISCLOSED", "error", "试用期未清晰披露取消入口")
    if paywall.get("restore_purchase_available") is not True:
        add("E009_RESTORE_MISSING", "error", "缺少恢复购买入口")

    if isinstance(monthly_price, (int, float)) and isinstance(annual_price, (int, float)):
        equivalent = annual_price / 12.0
        declared_eq = paywall.get("monthly_equivalent")
        if isinstance(declared_eq, (int, float)) and abs(declared_eq - equivalent) > 0.05:
            add("E010_MONTHLY_EQUIVALENT_MISMATCH", "error",
                f"年付折合月价声明 {declared_eq} 与复算 {equivalent:.2f} 不符")
        declared_save = paywall.get("annual_savings_percent")
        if monthly_price > 0:
            expected_save = (1 - annual_price / (monthly_price * 12)) * 100
            if isinstance(declared_save, (int, float)) and abs(declared_save - expected_save) > 1.0:
                add("E011_SAVINGS_MISMATCH", "error",
                    f"年付节省比例声明 {declared_save}% 与复算 {expected_save:.1f}% 不符")
        if monthly_price < equivalent * 0.95:
            add("E012_ANNUAL_NOT_CHEAPER", "error",
                f"年付折合月价 {equivalent:.2f} 不低于月付 {monthly_price}，年付锚点失效")

    states = set(data.get("states_covered") or [])
    missing_states = REQUIRED_STATES - states
    if missing_states:
        add("E013_STATES_MISSING", "error", "订阅状态机未覆盖: " + ",".join(sorted(missing_states)))

    webhook = data.get("webhook") or {}
    if not isinstance(webhook, dict):
        webhook = {}
    if not str(webhook.get("idempotency_key") or "").strip():
        add("E014_IDEMPOTENCY_MISSING", "error", "webhook 缺少幂等事务键")
    if webhook.get("out_of_order_handled") is not True:
        add("E015_OUT_OF_ORDER_UNHANDLED", "error", "webhook 未声明乱序事件处理")

    paths = set(data.get("sandbox_paths") or [])
    missing_paths = REQUIRED_SANDBOX - paths
    if missing_paths:
        add("E016_SANDBOX_PATHS_MISSING", "error", "沙箱验收路径缺失: " + ",".join(sorted(missing_paths)))

    fee = data.get("platform_fee_rate")
    if not isinstance(fee, (int, float)) or not (0 <= fee <= 0.4):
        add("W001_FEE_RATE_UNUSUAL", "warning", f"平台抽成率不在 0–0.4 合理区间: {fee}")
    if not str(data.get("currency") or "").strip():
        add("W002_CURRENCY_MISSING", "warning", "币种未声明")

    errors = [f for f in findings if f["level"] == "error"]
    warnings = [f for f in findings if f["level"] == "warning"]
    return {"errors": errors, "warnings": warnings, "error_count": len(errors), "warning_count": len(warnings)}


def good_sample():
    return {
        "currency": "CNY",
        "platform_fee_rate": 0.15,
        "entitlements": ["pro_access"],
        "products": [
            {"id": "pro_monthly", "type": "subscription", "duration": "monthly", "price": 12.0,
             "region": "CN", "entitlement": "pro_access", "price_tier_valid": True},
            {"id": "pro_annual", "type": "subscription", "duration": "annual", "price": 72.0,
             "region": "CN", "entitlement": "pro_access", "price_tier_valid": True},
        ],
        "paywall": {
            "trial_days": 7,
            "auto_renew_disclosed": True,
            "cancel_path_disclosed": True,
            "restore_purchase_available": True,
            "monthly_equivalent": 6.0,
            "annual_savings_percent": 50.0,
        },
        "states_covered": sorted(REQUIRED_STATES),
        "webhook": {"idempotency_key": "transaction_id", "out_of_order_handled": True},
        "sandbox_paths": sorted(REQUIRED_SANDBOX),
    }


def bad_sample():
    d = good_sample()
    d["products"][1]["price"] = 180.0
    d["products"][1]["entitlement"] = "unknown_ent"
    d["products"][1]["price_tier_valid"] = False
    d["products"].append(dict(d["products"][0]))
    d["paywall"]["auto_renew_disclosed"] = False
    d["paywall"]["cancel_path_disclosed"] = False
    d["paywall"]["restore_purchase_available"] = False
    d["paywall"]["monthly_equivalent"] = 5.0
    d["paywall"]["annual_savings_percent"] = 10.0
    d["states_covered"] = ["active"]
    d["webhook"] = {"idempotency_key": "", "out_of_order_handled": False}
    d["sandbox_paths"] = ["first_purchase"]
    return d


def selfcheck():
    ok = audit(good_sample())
    bad = audit(bad_sample())
    got = {f["code"] for f in bad["errors"]}
    expected = {
        "E003_DUPLICATE_PRODUCT_ID", "E004_UNKNOWN_ENTITLEMENT", "E006_PRICE_TIER_INVALID",
        "E007_AUTO_RENEW_UNDISCLOSED", "E008_CANCEL_UNDISCLOSED", "E009_RESTORE_MISSING",
        "E010_MONTHLY_EQUIVALENT_MISMATCH", "E011_SAVINGS_MISMATCH", "E012_ANNUAL_NOT_CHEAPER",
        "E013_STATES_MISSING", "E014_IDEMPOTENCY_MISSING", "E015_OUT_OF_ORDER_UNHANDLED",
        "E016_SANDBOX_PATHS_MISSING",
    }
    for code, mutate in [
        ("E001_PRODUCT_SCHEMA", lambda d: d["products"].__setitem__(0, "bad")),
        ("E002_PRODUCT_ID_EMPTY", lambda d: d["products"][0].__setitem__("id", "")),
        ("E005_INVALID_PRICE", lambda d: d["products"][0].__setitem__("price", 0)),
    ]:
        s = good_sample()
        mutate(s)
        got |= {f["code"] for f in audit(s)["errors"]}
    passed = ok["error_count"] == 0 and ok["warning_count"] == 0 and expected <= got
    return {
        "passed": passed,
        "good": {"errors": ok["error_count"], "warnings": ok["warning_count"]},
        "bad_errors_detected": sorted(got & expected),
        "missing": sorted(expected - got),
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", help="订阅目录 JSON 文件路径")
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
