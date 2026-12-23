#!/usr/bin/env python3
"""同一个词查几个电商平台的第一页，按平台和价格排好存成 CSV，打印每个平台的最低价和中位价。

    python3 price_compare.py 蓝牙耳机 --site jd,alibaba_1688,xianyu          # 只报价，不调用
    python3 price_compare.py 蓝牙耳机 --site jd,alibaba_1688,xianyu --yes    # 真跑
    python3 price_compare.py "logitech m185" --site amazon,ebay --must m185 --yes

--must 只留标题里含这个词的商品，用来去掉配件和不相干的型号。出错不收费。只用 Python 标准库，3.9 以上。
"""

from __future__ import annotations

import argparse
import csv
import statistics
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

from dataxapi import Api, ApiError, need_key

SOURCE = "gh-ecommerce-data-api"
SIGN_UP = f"https://dataxapi.com/zh/signin/?button={SOURCE}"
# 平台：名字、接口、一页多少钱（美元，2026-12-23）。这个数也是单次限价：涨价了会拒绝执行、不扣费，
# 照 https://dataxapi.com/prices.json 改这里就行。
SITES = {
    "taobao": ("淘宝", "taobao.products.search", "0.03"),
    "jd": ("京东", "jd.products.search", "0.02"),
    "alibaba_1688": ("1688", "alibaba_1688.products.search", "0.002"),
    "xianyu": ("闲鱼", "xianyu.products.search", "0.02"),
    "amazon": ("亚马逊美国站", "amazon.enhanced.products.search", "0.00594"),
    "ebay": ("eBay", "ebay.products.search", "0.0003"),
    "walmart": ("Walmart", "walmart.products.search", "0.003"),
    "etsy": ("Etsy", "etsy.products.search", "0.002"),
    "aliexpress": ("速卖通", "aliexpress.products.search", "0.002"),
    "temu": ("Temu", "temu.products.search", "0.003"),
    "shopee": ("Shopee", "shopee.products.search", "0.015"),
}


def number(value) -> Decimal | None:
    try:
        return Decimal(str(value).replace(",", "")) if value not in (None, "") else None
    except InvalidOperation:
        return None


def safe(value) -> str:
    """Excel 会把 = + - @ 开头的文字当公式，前面加个引号。"""
    text = "" if value is None else str(value)
    return "'" + text if text.lstrip().startswith(("=", "+", "-", "@")) else text


def main() -> None:
    parser = argparse.ArgumentParser(description="同一个词查几个电商平台的价格")
    parser.add_argument("query", help="搜索词")
    parser.add_argument("--site", default="jd,alibaba_1688,xianyu", help="逗号分隔：" + ",".join(SITES))
    parser.add_argument("--must", action="append", default=[], help="标题里必须有的词，可以写多次")
    parser.add_argument("--out", default="prices.csv")
    parser.add_argument("--yes", action="store_true", help="确认调用（不加只报价）")
    args = parser.parse_args()
    sites = list(dict.fromkeys(s.strip() for s in args.site.split(",") if s.strip()))
    unknown = [s for s in sites if s not in SITES]
    if unknown:
        parser.error(f"没有这个平台：{', '.join(unknown)}。可选：{', '.join(SITES)}")

    total = sum(Decimal(SITES[s][2]) for s in sites)
    print(f"{len(sites)} 个平台各一页：最多调用 {len(sites)} 次、${total}，出错不收费。")
    if not args.yes:
        print("加 --yes 真跑。")
        return
    need_key(SIGN_UP)

    api, rows, failed = Api(SOURCE), [], []
    for site in sites:
        name, endpoint, price_cap = SITES[site]
        try:
            items = (api.call(endpoint, query=args.query, max_price=price_cap).get("data") or {}).get("items") or []
        except ApiError as error:
            print(f"{name}：没取到，{error}", file=sys.stderr)
            failed.append(name)
            continue
        kept = [i for i in items if all(m.lower() in str(i.get("title") or "").lower() for m in args.must)]
        priced = [(number(i.get("price")), i) for i in kept]
        rows += [(name, price, i) for price, i in sorted(priced, key=lambda p: (p[0] is None, p[0] or 0))]
        # 同一平台可能混着几种货币，分开算才有意义。
        by_currency: dict[str, list[Decimal]] = {}
        for price, i in priced:
            if price is not None:
                by_currency.setdefault(i.get("currency") or "?", []).append(price)
        line = "；".join(f"{c} 最低 {min(v)}、中位 {statistics.median(v)}（{len(v)} 件）" for c, v in by_currency.items())
        print(f"{name}：{len(items)} 件，留下 {len(kept)} 件。{line or '没有带价格的商品'}")

    if failed and not rows:
        sys.exit(f"一个平台都没取到，没有写 {args.out}。稍后再跑。")
    with Path(args.out).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["平台", "价格", "货币", "标题", "链接", "编号"])
        for name, price, i in rows:
            writer.writerow([name, "" if price is None else price, i.get("currency") or "", safe(i.get("title")), i.get("url") or "", i.get("id") or i.get("product_id") or ""])
    print(f"写了 {len(rows)} 行到 {args.out}，实际花费 ${api.charged}。")
    if failed:
        sys.exit(f"表里没有{'、'.join(failed)}：这次没取到，不是没有商品。")


if __name__ == "__main__":
    main()
