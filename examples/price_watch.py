#!/usr/bin/env python3
"""无参数仅演示人工样例，可在空目录依次运行以下两行，两期按北京时间分日。
    python3 price_watch.py --demo-day 1 --out demo.csv
    python3 price_watch.py --demo-day 2 --out demo.csv
真实清单按商品查询，每个规格写一行。旧格式历史请保留，另指定新的 --out。

    python3 price_watch.py watch.txt          # 只报价，不调用
    python3 price_watch.py watch.txt --yes    # 真跑

watch.txt 每行一件：平台 商品编号 备注。平台写 jd、alibaba_1688、xianyu、amazon、temu、aliexpress 或 etsy，
编号就是商品链接里那串数字，亚马逊的是 10 位的 ASIN：
    jd 100372418110 我们的主推款
    amazon B004YAVF8I 竞品
    alibaba_1688 802770001495 shop=b2b-example 露营车

1688 详情没有店号，从同一家已核对的工厂货盘抄会员号填 shop=，别用店名代替。
也可用 --snapshot prices.csv 读 price_compare.py 的导出，两天同一 --out，纯离线。

同一天再跑，已经查到的商品不会再查。出错不收费。只用 Python 标准库，3.9 以上，和 dataxapi.py 放在同一个目录。
English output: add --english. One product per line in watch.txt: site, product ID, your note.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path

from price_compare import FIELDS, HEAD, KEY, number, price_writer, records, sample, uncell
from dataxapi import Api, ApiError, need_key, say

SOURCE = say("gh-price-watch", "gh-price-watch-en")
SIGN_UP = f"https://dataxapi.com/zh/signin/?button={SOURCE}"
# 平台：名字、接口、查一件多少钱（美元，2026-12-23）。这个数也是单次限价：涨价了会拒绝执行、不扣费。
SITES = {
    "jd": (say("京东", "JD.com"), "jd.products.get", "0.005"),
    "alibaba_1688": ("1688", "alibaba_1688.products.get", "0.005"),
    "xianyu": (say("闲鱼", "Xianyu"), "xianyu.products.get", "0.015"),
    "amazon": (say("亚马逊美国站", "Amazon US"), "amazon.products.get", "0.003"),
    "temu": ("Temu", "temu.products.get", "0.005"),
    "aliexpress": (say("速卖通", "AliExpress"), "aliexpress.products.get", "0.003"),
    "etsy": ("Etsy", "etsy.products.get", "0.0003"),
}
CHINA = timezone(timedelta(hours=8))


def day_of(stamp):
    at = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    if at.tzinfo is None:
        raise ValueError("timezone required")
    return at.astimezone(CHINA).date()


def change(row, history, *, describe=False):
    def key(entry):
        return tuple(entry[k] for k in KEY)

    skip = say("不可比", "not comparable")
    if not all(v.strip() for v in key(row)) or number(row["price"]) is None:
        return skip + say("（商家、商品、规格、币种或价格缺失）", " (missing shop, product, variant, currency or price)")
    prior = [r for r in history if (r["site"], r["id"]) == (row["site"], row["id"])
             and day_of(r["observed"]) < day_of(row["observed"])]
    if not prior:
        return say("首次记录", "first record")
    last = max(day_of(r["observed"]) for r in prior)
    matches = [r for r in prior if day_of(r["observed"]) == last and key(r) == key(row)]
    if len(matches) != 1:
        return skip + say("（上期商家、规格或币种不匹配，或重复）", " (no unique shop, variant and currency match)")
    old = matches[0]
    if (old["minimum"], old["unit"]) != (row["minimum"], row["unit"]):
        return skip + say("（起订量或单位变化）", " (minimum order or unit changed)")
    price = number(old["price"])
    if price is None:
        return skip + say("（上期缺价）", " (missing previous price)")
    delta = number(row["price"]) - price
    if describe:
        if not delta:
            return say("没变", "no change")
        if not price:
            return say(f"上次是 {price}", f"was {price}")
        return say(f"{'涨' if delta > 0 else '降'}了 {abs(delta)}（{delta / price:+.1%}，{last} 是 {price}）",
                   f"{'up' if delta > 0 else 'down'} {abs(delta)} ({delta / price:+.1%}, was {price} on {last})")
    return f"{last} → {day_of(row['observed'])}  {delta:+} {row['currency']}"


def read_rows(path, parser):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        if next(reader, []) != HEAD:
            parser.error(say("表头不同，请核对语言和文件版本", "Check language and file version"))
        for values in reader:
            if len(values) != len(FIELDS):
                parser.error("incomplete history row")
            yield dict(zip(FIELDS, map(uncell, values)))


def main() -> None:
    parser = argparse.ArgumentParser(description=say("每天查固定商品的价格，和上一次比", "Check the prices of fixed products once a day and compare with the last time"))
    parser.add_argument("--snapshot", type=Path)
    parser.add_argument("--demo-day", type=int, choices=(1, 2))
    parser.add_argument("list", nargs="?", help=say("商品清单，每行：平台 商品编号 备注", "the list, one per line: site, product ID, your note"))
    parser.add_argument("--out", default=None, help=say("历史价格，每次往后加", "price history, appended to on every run"))
    parser.add_argument("--yes", action="store_true", help=say("确认调用（不加只报价）", "make the calls (without it, only the price is shown)"))
    parser.add_argument("--english", action="store_true", help="English output and CSV headers")
    args = parser.parse_args()

    if sum(bool(arg) for arg in (args.list, args.demo_day, args.snapshot)) > 1 or (args.yes and not args.list):
        parser.error("use one of watch list, --snapshot or --demo-day. Only watch lists take --yes")
    demo = None if args.list or args.snapshot else sample(args.demo_day or 1)
    if demo:
        print(say("人工离线样例", "Offline fixture"))
        if not args.out:
            print(demo, change(demo, []))
            return

    out = Path(args.out or "history.csv")
    fresh = not out.exists() or not out.stat().st_size
    past = [] if fresh else list(read_rows(out, parser))
    watch, snapshots, merchants = {}, {}, {}
    if not args.list:
        if args.snapshot and args.snapshot.resolve() == out.resolve():
            parser.error("choose a different history file")
        for entry in [demo] if demo else read_rows(args.snapshot, parser):
            pair = entry["site"], entry["id"]
            watch[pair] = ""
            snapshots.setdefault(pair, []).append(entry)
        dates = {day_of(r["observed"]) for rows in snapshots.values() for r in rows}
        if len(dates) != 1:
            parser.error("one snapshot day required")
        today = dates.pop()
    else:
        today = datetime.now(CHINA).date()
        for line in Path(args.list).read_text(encoding="utf-8-sig").splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            site, product, note = (line.split(maxsplit=2) + ["", ""])[:3]
            if site not in SITES or not (product.isdigit() or site == "amazon" and re.fullmatch(r"[A-Z0-9]{10}", product)):
                parser.error(say(f"看不懂这一行：{line}", f"cannot read this line: {line}"))
            if note.startswith("shop="):
                token, _, note = note.partition(" ")
                merchant = token[5:]
                if not merchant or merchants.setdefault((site, product), merchant) != merchant:
                    parser.error("conflicting or empty shop")
            watch.setdefault((site, product), note)

    recorded = [r for r in past if day_of(r["observed"]) == today]
    if args.list:
        # A detail call fetches all variants. Deduplicate the paid request only.
        known = {(r["site"], r["id"]) for r in recorded}
        todo = [pair for pair in watch if pair not in known]
    else:
        known = {tuple(r[k] for k in KEY) for r in recorded}
        for pair, rows in snapshots.items():
            snapshots[pair] = [r for r in rows if tuple(r[k] for k in KEY) not in known]
        todo = [pair for pair in watch if snapshots[pair]]
    if not todo:
        print(say("没有待查商品", "Nothing left to check"))
        return
    if args.list:
        total = sum(Decimal(SITES[s][2]) for s, _ in todo)
        print(say(f"清单 {len(watch)} 件，今天还要查 {len(todo)} 件，最多 ${total}，出错不收费。",
                  f"{len(watch)} on the list, {len(todo)} still to check today: at most ${total}. Errors are not charged."))
        if not args.yes:
            print(say("加 --yes 真跑。", "Add --yes to run it."))
            return
        need_key(SIGN_UP)
        api = Api(SOURCE)

    with out.open("a", encoding="utf-8-sig" if fresh else "utf-8", newline="") as f:
        write = price_writer(f, header=fresh)
        for site, product in todo:
            if not args.list:
                rows = snapshots[site, product]
            else:
                name, endpoint, price_cap = SITES[site]
                try:
                    item = (api.call(endpoint, id=product, view="full", max_price=price_cap).get("data") or {}).get("item") or {}
                except ApiError as error:
                    print(f"{name} {product}: {error}", file=sys.stderr)
                    if error.code != "not_found":
                        continue
                    item = {}
                if item.get("id") is not None and str(item["id"]) != product:
                    print(f"{product}: ID mismatch", file=sys.stderr)
                    continue
                merchant = merchants.get((site, product))
                if merchant and not (item.get("shop") or {}).get("id") and not item.get("shop_id"):
                    item = {**item, "shop_id": merchant}
                rows = list(records(site, product, item, datetime.now(CHINA).isoformat(), watch[site, product]))
            for row in rows:
                write(row)
                duplicate = sum(all(other[k] == row[k] for k in KEY) for other in rows) > 1
                result = say("不可比（重复）", "not comparable (duplicate)") if duplicate else change(row, past, describe=bool(args.list))
                if args.list:
                    label = f"{name} {row['note'] or product}"
                    price = f"{row['price']} {row['currency']}".strip()
                    ids = f" [{product} / {row['shop']} / {row['variant']}]" if row["shop"] or row["variant"] else ""
                    print(say(f"{label}：{price}，{result}", f"{label}: {price}, {result}") + ids)
                else:
                    print(site, product, row["variant"], row["price"], row["currency"], result)
            f.flush()
    if args.list:
        print(say(f"记到 {out}，实际花费 ${api.charged}。", f"Added to {out}. Charged ${api.charged}."))


if __name__ == "__main__":
    main()
