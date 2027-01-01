#!/usr/bin/env python3
"""无参数只打印人工样例。搜索统计只描述一页商品的分布，不代表同款差价。

    python3 price_compare.py 蓝牙耳机 --site jd,alibaba_1688,xianyu          # 只报价，不调用
    python3 price_compare.py 蓝牙耳机 --site jd,alibaba_1688,xianyu --yes    # 真跑
    python3 price_compare.py "logitech m185" --site amazon,ebay --must m185 --yes

--must 只留标题里含这个词的商品，用来去掉配件和不相干的型号。出错不收费。
English output: add --english, e.g. python3 price_compare.py "logitech m185" --site amazon,ebay --must m185 --english
只用 Python 标准库，3.9 以上。
"""

from __future__ import annotations

import argparse
import csv
import re
import statistics
from datetime import datetime, timezone
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

# In the distributed examples the client is next to this script.
if not Path(__file__).with_name("dataxapi.py").exists():
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "_shared"))
from dataxapi import Api, ApiError, need_key, say

SOURCE = say("gh-ecommerce-data-api", "gh-ecommerce-data-api-en")
SIGN_UP = f"https://dataxapi.com/zh/signin/?button={SOURCE}"
# 平台：名字、接口、一页多少钱（美元，2026-12-23）。这个数也是单次限价：涨价了会拒绝执行、不扣费，
# 照 https://dataxapi.com/prices.json 改这里就行。
SITES = {
    "taobao": (say("淘宝", "Taobao"), "taobao.products.search", "0.03"),
    "jd": (say("京东", "JD.com"), "jd.products.search", "0.02"),
    "alibaba_1688": ("1688", "alibaba_1688.products.search", "0.002"),
    "xianyu": (say("闲鱼", "Xianyu"), "xianyu.products.search", "0.02"),
    "amazon": (say("亚马逊美国站", "Amazon US"), "amazon.enhanced.products.search", "0.00594"),
    "ebay": ("eBay", "ebay.products.search", "0.0003"),
    "walmart": ("Walmart", "walmart.products.search", "0.003"),
    "etsy": ("Etsy", "etsy.products.search", "0.002"),
    "aliexpress": (say("速卖通", "AliExpress"), "aliexpress.products.search", "0.002"),
    "temu": ("Temu", "temu.products.search", "0.003"),
    "shopee": ("Shopee", "shopee.products.search", "0.015"),
}


def number(value) -> Decimal | None:
    try:
        value = Decimal(str(value))
        return value if value.is_finite() and value >= 0 else None
    except InvalidOperation:
        return None


def text(value):
    return "" if value is None else str(value)


def cell(value, identifier=False):
    """One reversible text prefix. Escape original apostrophes too."""
    raw = text(value)
    if raw and (identifier or raw.startswith("'") or re.match(r"\s*[\t\r\n=+@＝＋－＠-]", raw)):
        return "'" + raw
    return raw


def uncell(raw):
    return raw[1:] if raw.startswith("'") else raw


KEY = ("site", "shop", "id", "variant", "currency")
FIELDS = (*KEY, "minimum", "unit", "price", "observed", "title", "url", "note")
HEAD = say("站点 商家 商品编号 规格编号 币种 起订量 单位 价格 采集时间 标题 链接 备注", "site shop id variant currency minimum unit price observed title url note").split()


def records(site, product, item, observed, note=""):
    ext = item.get("ext") or {}
    shop = item.get("shop") or {}
    # A missing variant price must never inherit the listing's lowest price.
    variants = ext.get("variants") or [item]
    for variant in variants:
        sku = variant.get("id") if variant is not item else item.get("sku_id")
        values = (site, shop.get("id") or item.get("shop_id"), product, sku,
                  variant.get("currency", item.get("currency")),
                  variant.get("minimum_order", ext.get("minimum_order", item.get("minimum_order"))),
                  ext.get("order_unit", item.get("order_unit")), variant.get("price"),
                  observed, item.get("title"), item.get("url"), note)
        yield dict(zip(FIELDS, map(text, values)))


def cells(row):
    return [cell(row[k], k in ("shop", "id", "variant")) for k in FIELDS]


def price_writer(stream, *, header=True):
    """Use the same CSV layout and reversible cell escaping for snapshots and history."""
    writer = csv.writer(stream)
    if header:
        writer.writerow(HEAD)

    def write(row):
        writer.writerow(cells(row))

    return write


def sample(day):
    """Two hand-built snapshots, no account or network."""
    item = {"id": "00012345678901234567890", "shop": {"id": "001"}, "currency": "CNY",
            "title": "示例露营车", "ext": {"minimum_order": 5, "order_unit": "件",
            "variants": [{"id": "007", "price": ("49.90", "46.90")[day - 1]}]}}
    return next(records("alibaba_1688", item["id"], item, f"2026-12-{28+day}T18:00:00+08:00"))


def main() -> None:
    parser = argparse.ArgumentParser(description=say("同一个词查几个电商平台的价格", "Search one keyword on several marketplaces and compare the prices"))
    parser.add_argument("query", nargs="?", help=say("搜索词", "what to search for"))
    parser.add_argument("--site", default="jd,alibaba_1688,xianyu", help=say("逗号分隔：", "comma-separated: ") + ",".join(SITES))
    parser.add_argument("--must", action="append", default=[], help=say("标题里必须有的词，可以写多次", "keep only titles with this word; may be repeated"))
    parser.add_argument("--out")
    parser.add_argument("--yes", action="store_true", help=say("确认调用（不加只报价）", "make the calls (without it, only the price is shown)"))
    parser.add_argument("--english", action="store_true", help="English output and CSV headers")
    args = parser.parse_args()
    if not args.query:
        if args.yes:
            parser.error("query required with --yes")
        print(say("人工离线样例", "Offline fixture"))
        if args.out:
            with Path(args.out).open("x", encoding="utf-8-sig", newline="") as f:
                write = price_writer(f)
                write(sample(1))
        else:
            write = price_writer(sys.stdout)
            write(sample(1))
        return
    args.out = args.out or "prices.csv"
    sites = list(dict.fromkeys(s.strip() for s in args.site.split(",") if s.strip()))
    unknown = [s for s in sites if s not in SITES]
    if unknown:
        parser.error(say(f"没有这个平台：{', '.join(unknown)}。可选：{', '.join(SITES)}", f"unknown site: {', '.join(unknown)}. Choose from: {', '.join(SITES)}"))

    total = sum(Decimal(SITES[s][2]) for s in sites)
    print(say(f"{len(sites)} 个平台各一页：最多调用 {len(sites)} 次、${total}，出错不收费。",
              f"{len(sites)} site(s), one page each: at most {len(sites)} calls, ${total}. Errors are not charged."))
    if not args.yes:
        print(say("加 --yes 真跑。", "Add --yes to run it."))
        return
    need_key(SIGN_UP)

    api, rows, failed = Api(SOURCE), [], []
    for site in sites:
        name, endpoint, price_cap = SITES[site]
        try:
            items = (api.call(endpoint, query=args.query, view="full", max_price=price_cap).get("data") or {}).get("items") or []
        except ApiError as error:
            print(say(f"{name}：没取到，{error}", f"{name}: not fetched, {error}"), file=sys.stderr)
            failed.append(name)
            continue
        kept = [i for i in items if all(m.lower() in str(i.get("title") or "").lower() for m in args.must)]
        priced = [(number(i.get("price")), i) for i in kept]
        rows += [(site, datetime.now(timezone.utc).isoformat(), i) for price, i in sorted(priced, key=lambda p: (p[0] is None, p[0] or 0))]
        # 同一平台可能混着几种货币，分开算才有意义。
        by_currency: dict[str, list[Decimal]] = {}
        for price, i in priced:
            if price is not None and i.get('currency'):
                by_currency.setdefault(i['currency'], []).append(price)
        line = say("；", "; ").join(say(f"{c} 最低 {min(v)}、中位 {statistics.median(v)}（{len(v)} 件）", f"{c} lowest {min(v)}, median {statistics.median(v)} ({len(v)} priced)") for c, v in by_currency.items())
        print(say(f"{name}：{len(items)} 件，留下 {len(kept)} 件。{line or '没有带价格的商品'}", f"{name}: {len(items)} found, {len(kept)} kept. {line or 'None has a price'}"))

    print(say("仅为本页价格分布。跨店、跨币种或规格及起订量未核对时不可比。", "Page distribution only. Different shops, currencies or unverified variants and minimums are not comparable."))
    if failed and not rows:
        sys.exit(say(f"一个平台都没取到，没有写 {args.out}。稍后再跑。", f"No site answered, so {args.out} was not written. Try again later."))
    with Path(args.out).open("w", encoding="utf-8-sig", newline="") as f:
        write = price_writer(f)
        count = 0
        for site, observed, item in rows:
            for row in records(site, item.get("id") or item.get("product_id"), item, observed):
                write(row)
                count += 1
    print(say(f"写了 {count} 行到 {args.out}，实际花费 ${api.charged}。", f"{count} rows written to {args.out}. Charged ${api.charged}."))
    if failed:
        sys.exit(say(f"表里没有{'、'.join(failed)}：这次没取到，不是没有商品。", f"Missing from the table: {', '.join(failed)}. Not fetched this time; it does not mean there are no products."))


if __name__ == "__main__":
    main()
