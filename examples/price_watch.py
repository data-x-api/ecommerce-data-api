#!/usr/bin/env python3
"""每天查一遍固定的几件商品，把价格记进 CSV，和上一次比，打印涨跌。

    python3 price_watch.py watch.txt          # 只报价，不调用
    python3 price_watch.py watch.txt --yes    # 真跑

watch.txt 每行一件：平台 商品编号 备注。平台写 jd、alibaba_1688 或 xianyu，编号就是商品链接里那串数字：
    jd 100372418110 我们的主推款

同一天再跑，已经查到的商品不会再查。出错不收费。只用 Python 标准库，3.9 以上，和 dataxapi.py 放在同一个目录。
"""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

from dataxapi import Api, ApiError, need_key

SOURCE = "gh-price-watch"
SIGN_UP = f"https://dataxapi.com/zh/signin/?button={SOURCE}"
# 平台：名字、接口、查一件多少钱（美元，2026-12-23）。这个数也是单次限价：涨价了会拒绝执行、不扣费。
SITES = {
    "jd": ("京东", "jd.products.get", "0.005"),
    "alibaba_1688": ("1688", "alibaba_1688.products.get", "0.005"),
    "xianyu": ("闲鱼", "xianyu.products.get", "0.015"),
}
COLUMNS = ["日期", "平台", "编号", "备注", "价格", "货币", "标题", "链接"]


def main() -> None:
    parser = argparse.ArgumentParser(description="每天查固定商品的价格，和上一次比")
    parser.add_argument("list", help="商品清单，每行：平台 商品编号 备注")
    parser.add_argument("--out", default="history.csv", help="历史价格，每次往后加")
    parser.add_argument("--yes", action="store_true", help="确认调用（不加只报价）")
    args = parser.parse_args()

    watch = []
    for line in Path(args.list).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            site, number, note = (line.split(maxsplit=2) + ["", ""])[:3]
            if site not in SITES or not number.isdigit():
                parser.error(f"看不懂这一行：{line}")
            if (site, number) not in {w[:2] for w in watch}:  # 同一件写了两行，只查一次
                watch.append((site, number, note))

    out, today = Path(args.out), date.today().isoformat()
    past: list[dict] = []
    if out.exists():
        with out.open(encoding="utf-8-sig", newline="") as f:
            past = list(csv.DictReader(f))
    known = {(r["平台"], r["编号"]) for r in past if r["日期"] == today}
    todo = [w for w in watch if (SITES[w[0]][0], w[1]) not in known]
    total = sum(Decimal(SITES[s][2]) for s, _, _ in todo)
    print(f"清单 {len(watch)} 件，今天还要查 {len(todo)} 件，最多 ${total}，出错不收费。")
    if not args.yes:
        print("加 --yes 真跑。")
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
                print(f"{name} {number}：没取到，{error}", file=sys.stderr)
                if error.code != "not_found":
                    continue  # 临时没取到的，当天再跑会补查
                item = {}
            if item.get("price") is None:
                print(f"{name} {number}：没有价格，可能下架了，今天不再查", file=sys.stderr)
                writer.writerow(dict(zip(COLUMNS, [today, name, number, note, "", "", "", ""])))
                f.flush()
                continue
            now = Decimal(str(item["price"]))
            title = str(item.get("title") or "")
            writer.writerow(dict(zip(COLUMNS, [today, name, number, note, now, item.get("currency") or "",
                                               "'" + title if title.startswith(("=", "+", "-", "@")) else title, item.get("url") or ""])))
            f.flush()  # 查到一件存一件，中途断了不用重查
            before = [r for r in past if (r["平台"], r["编号"]) == (name, number) and r["价格"]]
            if not before:
                change = "第一次记"
            else:
                old = Decimal(before[-1]["价格"])
                change = "没变" if now == old else f"{'涨' if now > old else '降'}了 {abs(now - old)}（{(now - old) / old:+.1%}，{before[-1]['日期']} 是 {old}）" if old else f"上次是 {old}"
            print(f"{name} {note or number}：{now}，{change}")
    print(f"记到 {args.out}，实际花费 ${api.charged}。")


if __name__ == "__main__":
    main()
