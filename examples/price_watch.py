#!/usr/bin/env python3
"""每天查一遍固定的几件商品，把价格记进 CSV，和上一次比，打印涨跌。

    python3 price_watch.py watch.txt          # 只报价，不调用
    python3 price_watch.py watch.txt --yes    # 真跑

watch.txt 每行一件：平台 商品编号 备注。平台写 jd、alibaba_1688、xianyu、amazon、temu、aliexpress 或 etsy，
编号就是商品链接里那串数字，亚马逊的是 10 位的 ASIN：
    jd 100372418110 我们的主推款
    amazon B004YAVF8I 竞品

同一天再跑，已经查到的商品不会再查。出错不收费。只用 Python 标准库，3.9 以上，和 dataxapi.py 放在同一个目录。
English output: add --english. One product per line in watch.txt: site, product ID, your note.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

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
COLUMNS = say("日期 平台 编号 备注 价格 货币 标题 链接", "date site id note price currency title link").split()
DAY, SITE, ID, PRICE = COLUMNS[0], COLUMNS[1], COLUMNS[2], COLUMNS[4]


def main() -> None:
    parser = argparse.ArgumentParser(description=say("每天查固定商品的价格，和上一次比", "Check the prices of fixed products once a day and compare with the last time"))
    parser.add_argument("list", help=say("商品清单，每行：平台 商品编号 备注", "the list, one per line: site, product ID, your note"))
    parser.add_argument("--out", default="history.csv", help=say("历史价格，每次往后加", "price history, appended to on every run"))
    parser.add_argument("--yes", action="store_true", help=say("确认调用（不加只报价）", "make the calls (without it, only the price is shown)"))
    parser.add_argument("--english", action="store_true", help="English output and CSV headers")
    args = parser.parse_args()

    watch = []
    for line in Path(args.list).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            site, number, note = (line.split(maxsplit=2) + ["", ""])[:3]
            if site not in SITES or not (number.isdigit() or site == "amazon" and re.fullmatch(r"[A-Z0-9]{10}", number)):
                parser.error(say(f"看不懂这一行：{line}", f"cannot read this line: {line}"))
            if (site, number) not in {w[:2] for w in watch}:  # 同一件写了两行，只查一次
                watch.append((site, number, note))

    out, today = Path(args.out), date.today().isoformat()
    past: list[dict] = []
    if out.exists():
        with out.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames and DAY not in reader.fieldnames:
                parser.error(say(f"{args.out} 的表头不是中文的，换一个 --out", f"{args.out} does not have the English headers; give another --out"))
            past = list(reader)
    known = {(r[SITE], r[ID]) for r in past if r[DAY] == today}
    todo = [w for w in watch if (SITES[w[0]][0], w[1]) not in known]
    total = sum(Decimal(SITES[s][2]) for s, _, _ in todo)
    print(say(f"清单 {len(watch)} 件，今天还要查 {len(todo)} 件，最多 ${total}，出错不收费。",
              f"{len(watch)} on the list, {len(todo)} still to check today: at most ${total}. Errors are not charged."))
    if not args.yes:
        print(say("加 --yes 真跑。", "Add --yes to run it."))
        return
    need_key(SIGN_UP)

    api, new_file = Api(SOURCE), not out.exists()
    with out.open("a", encoding="utf-8-sig" if new_file else "utf-8", newline="") as f:
        writer = csv.DictWriter(f, COLUMNS)
        if new_file:
            writer.writeheader()
        for site, number, note in todo:
            name, endpoint, price_cap = SITES[site]
            try:
                item = (api.call(endpoint, id=number, max_price=price_cap).get("data") or {}).get("item") or {}
            except ApiError as error:
                print(say(f"{name} {number}：没取到，{error}", f"{name} {number}: not fetched, {error}"), file=sys.stderr)
                if error.code != "not_found":
                    continue  # 临时没取到的，当天再跑会补查
                item = {}
            if item.get("price") is None:
                print(say(f"{name} {number}：没有价格，可能下架了，今天不再查", f"{name} {number}: no price, perhaps delisted; not checked again today"), file=sys.stderr)
                writer.writerow(dict(zip(COLUMNS, [today, name, number, note, "", "", "", ""])))
                f.flush()
                continue
            now = Decimal(str(item["price"]))
            title = str(item.get("title") or "")
            writer.writerow(dict(zip(COLUMNS, [today, name, number, note, now, item.get("currency") or "",
                                               "'" + title if title.startswith(("=", "+", "-", "@")) else title, item.get("url") or ""])))
            f.flush()  # 查到一件存一件，中途断了不用重查
            before = [r for r in past if (r[SITE], r[ID]) == (name, number) and r[PRICE]]
            if not before:
                change = say("第一次记", "first record")
            else:
                old, day = Decimal(before[-1][PRICE]), before[-1][DAY]
                if now == old:
                    change = say("没变", "no change")
                elif old:
                    change = say(f"{'涨' if now > old else '降'}了 {abs(now - old)}（{(now - old) / old:+.1%}，{day} 是 {old}）",
                                 f"{'up' if now > old else 'down'} {abs(now - old)} ({(now - old) / old:+.1%}, was {old} on {day})")
                else:
                    change = say(f"上次是 {old}", f"was {old}")
            print(say(f"{name} {note or number}：{now}，{change}", f"{name} {note or number}: {now} {item.get('currency') or ''}, {change}"))
    print(say(f"记到 {args.out}，实际花费 ${api.charged}。", f"Added to {args.out}. Charged ${api.charged}."))


if __name__ == "__main__":
    main()
