#!/usr/bin/env python3
"""查一个词在 eBay 最近卖出的商品（一次最多 60 件），按标题分成单件、套装、坏机、配件，算各组成交中位价，存成 CSV。

    python3 ebay_sold.py "canon eos m50"                  # 只报价，不调用
    python3 ebay_sold.py "canon eos m50" --must m50 --yes # 真跑
    python3 ebay_sold.py "canon eos m50" --must m50 --kit kit,bundle,lot,lens,mm --yes

--must 标题里必须有的词；--skip 不要的词，比如下一代型号；--kit、--faulty 换成你这类商品的说法。分组规则在 group_of 里。
English output: add --english.
出错不收费。只用 Python 标准库，3.9 以上，和 dataxapi.py 放在同一个目录。
"""

from __future__ import annotations

import argparse
import csv
import re
import statistics
import sys
from decimal import Decimal
from pathlib import Path

from dataxapi import Api, ApiError, need_key, say

SOURCE = say("gh-ebay-sold", "gh-ebay-sold-en")
SIGN_UP = f"https://dataxapi.com/zh/signin/?button={SOURCE}"
PRICE = "0.006"  # 一次多少钱（美元，2026-12-24），也是单次限价：涨价了会拒绝执行、不扣费。现价见 https://dataxapi.com/prices.json
SINGLE, KIT, FAULTY, ACCESSORY, OTHER = GROUPS = (
    say("单件", "single item"), say("套装", "kit or bundle"), say("坏机", "faulty"), say("配件", "accessory"), say("别的商品", "something else"))


def has(text: str, words: list[str]) -> bool:
    """整词匹配：lot 不算进 slot，mm 能匹配 15-45mm。"""
    return any(re.search(rf"(?<![a-z]){re.escape(w)}(?![a-z])", text) for w in words)


def group_of(title: str, condition: str, must: list[str], skip: list[str], kit: list[str], faulty: list[str]) -> str:
    title, condition = title.lower(), condition.lower()
    if not all(w in title for w in must) or has(title, skip):
        return OTHER
    # “battery for Canon M50”是配件；“Canon M50 for parts”不是，for 在型号后面。
    if has(title, ["box only", "manual only", "empty box"]) or (must and has(title.split(must[0])[0], ["for", "fits"])):
        return ACCESSORY
    if "parts" in condition or has(title, faulty):
        return FAULTY
    # “Interchangeable Lens Camera”是机身的叫法，不是带了镜头。
    return KIT if has(re.sub(r"interchangeable[- ]lens", "", title), kit) else SINGLE


def main() -> None:
    parser = argparse.ArgumentParser(description=say("按成交记录算一件商品在 eBay 卖多少钱", "Work out what an item sells for on eBay from its sold listings"))
    parser.add_argument("query", help=say("搜索词，型号写全", "what to search for; give the full model name"))
    parser.add_argument("--must", action="append", default=[], help=say("标题里必须有的词，可以写多次，先写型号", "keep only titles with this word; may be repeated, the model first"))
    parser.add_argument("--skip", default="", help=say("标题里有就不算的词，逗号分隔，比如 mark ii", "leave out titles with these words, comma-separated, such as mark ii"))
    parser.add_argument("--kit", default="kit,bundle,lot,lens", help=say("算套装的词，逗号分隔", "words that mean a kit or bundle, comma-separated"))
    parser.add_argument("--faulty", default="for parts,parts only,broken,not working,faulty,as is,as-is,untested,damaged,cracked,repair",
                        help=say("算坏机的词，逗号分隔", "words that mean it is faulty, comma-separated"))
    parser.add_argument("--out", default="sold.csv")
    parser.add_argument("--yes", action="store_true", help=say("确认调用（不加只报价）", "make the call (without it, only the price is shown)"))
    parser.add_argument("--english", action="store_true", help="English output and CSV headers")
    args = parser.parse_args()

    print(say(f"调用 1 次，最多 ${PRICE}，出错不收费。", f"1 call, at most ${PRICE}. Errors are not charged."))
    if not args.yes:
        print(say("加 --yes 真跑。", "Add --yes to run it."))
        return
    need_key(SIGN_UP)

    api = Api(SOURCE)
    try:
        items = api.call("ebay.sold.list", query=args.query, view="full", max_price=PRICE)["data"]["items"]
    except ApiError as error:
        sys.exit(say(f"没取到：{error}", f"Not fetched: {error}"))
    must, skip, kit, faulty = ([w.strip().lower() for w in words if w.strip()] for words in (args.must, args.skip.split(","), args.kit.split(","), args.faulty.split(",")))
    rows = []
    for item in items:
        ext, title = item.get("ext") or {}, str(item.get("title") or "")
        if item.get("price") is not None:
            rows.append([group_of(title, str(ext.get("condition") or ""), must, skip, kit, faulty), Decimal(str(item["price"])), item.get("currency") or "",
                         (ext.get("sold_at") or "")[:10], ext.get("condition") or "", say("是", "yes") if ext.get("best_offer_accepted") else "",
                         "'" + title if title.startswith(("=", "+", "-", "@")) else title, item.get("url") or "", item.get("id") or ""])
    if not rows:
        sys.exit(say(f"没有带价格的成交记录，换个词试试。实际花费 ${api.charged}。", f"No sale with a price; try other words. Charged ${api.charged}."))
    rows.sort(key=lambda r: (GROUPS.index(r[0]), r[1]))

    days = sorted(r[3] for r in rows if r[3])
    if days:
        print(say(f"{len(rows)} 件成交，{days[0]} 到 {days[-1]}。\n", f"{len(rows)} sold, {days[0]} to {days[-1]}.\n"))
    print(say("| 分组 | 件数 | 最低 | 中位 | 最高 |", "| Group | Sold | Lowest | Median | Highest |") + "\n|---|---:|---:|---:|---:|")
    for group, currency in dict.fromkeys((r[0], r[2]) for r in rows):
        prices = [r[1] for r in rows if (r[0], r[2]) == (group, currency)]
        print(f"| {group} | {len(prices)} | {prices[0]} {currency} | {statistics.median(prices):.2f} {currency} | {prices[-1]} {currency} |")
    # 议价成交的，页面上的价可能比实付高，分开看。
    firm = [r[1] for r in rows if r[0] == SINGLE and not r[5]]
    if firm:
        print(say(f"\n单件里去掉议价成交的，{len(firm)} 件，中位 {statistics.median(firm):.2f}。",
                  f"\nSingle items without accepted offers: {len(firm)} sold, median {statistics.median(firm):.2f}."))

    with Path(args.out).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(say("分组 成交价 货币 成交日期 成色 议价成交 标题 链接 编号", "group price currency sold_on condition offer_accepted title link id").split())
        writer.writerows(rows)
    print(say(f"写了 {len(rows)} 行到 {args.out}，实际花费 ${api.charged}。", f"{len(rows)} rows written to {args.out}. Charged ${api.charged}."))


if __name__ == "__main__":
    main()
