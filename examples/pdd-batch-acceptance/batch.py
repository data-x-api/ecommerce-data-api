"""Pinduoduo subsidy acceptance run. Offline unless --live --yes."""
import argparse
import concurrent.futures
import fcntl
import json
import os
import re
import sqlite3
import time
import uuid
from contextlib import closing
from decimal import Decimal
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener

METHOD = "pinduoduo.products.subsidy.list"
PATH = METHOD.replace(".", "/")
CAP = "0.012"
DAY = 24 * 3600


def money(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d+(\.\d{1,6})?", value):
        raise ValueError("Check USD amount")
    return Decimal(value)


def batches(lines):
    mapping = {}
    for line, key in enumerate(lines, 1):
        if not isinstance(key, str) or not re.fullmatch(r"[1-9][0-9]{0,21}", key):
            raise ValueError(f"Invalid ID on line {line}")
        mapping.setdefault(key, []).append(line)
    if not mapping:
        raise ValueError("Empty input")
    ids = list(mapping)
    return [{key: mapping[key] for key in ids[i:i+50]} for i in range(0, len(ids), 50)]


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def live(path, batch=None):
    headers = {"Authorization": "Bearer " + os.environ["DATAXAPI_API_KEY"],
               "X-Source": "gh-ecommerce-data-api"}
    data = None
    if batch:
        headers.update({"Idempotency-Key": batch["uuid"], "X-Max-Price": CAP,
                        "Content-Type": "application/json"})
        data = json.dumps({"product_ids": list(batch["mapping"])}).encode()
    request = Request("https://api.dataxapi.com/v1/" + path, data=data, headers=headers)
    try:
        reply = build_opener(NoRedirect).open(request, timeout=60)
    except HTTPError as error:
        reply = error
    with reply:
        return reply.status, reply.headers.get("Retry-After"), json.load(reply)


def demo(path, batch=None):
    if path == "account":
        return 200, None, {"code": "ok", "data": {"key": {"id": "demo"}}}
    if path != PATH:
        return 404, None, {}
    items = [{"id": key, "is_subsidy": i % 2 == 0} for i, key in enumerate(batch["mapping"])]
    return 200, None, {"code": "ok", "request_id": batch["uuid"], "data": {"items": items},
                       "meta": {"billing": {"amount": CAP}}}


def save(db, row):
    with db:
        db.execute("insert or replace into batches values (?,?)", (row["number"], json.dumps(row)))


def load(db, groups, identity, budget):
    db.execute("create table if not exists batches(number integer primary key, record text not null)")
    rows = [json.loads(r[0]) for r in db.execute("select record from batches order by number")]
    if rows:
        if [r["mapping"] for r in rows] != groups or any(
            r["identity"] != identity or r["cap"] != CAP or r["budget"] != budget or
            list(r["mapping"]) != list(group) for r, group in zip(rows, groups)
        ):
            raise ValueError("Checkpoint requires original input, mode, key, cap and budget")
        return rows
    with db:
        for i, group in enumerate(groups, 1):
            row = dict(number=i, identity=identity, budget=budget, cap=CAP, mapping=group,
                       uuid=str(uuid.uuid4()), state="ready", first_sent=None, request_id=None,
                       count=0, charged=None, elapsed_ms=0, attempts=[])
            rows.append(row)
            db.execute("insert into batches values (?,?)", (i, json.dumps(row)))
    return rows


def accept(row, body, amount):
    # The original receipt, never a replay's incremental amount, counts against the plan.
    if money(amount) > money(CAP):
        raise ValueError("Review amount")
    row["charged"] = amount
    items = body["data"]["items"]
    if not isinstance(items, list):
        return
    row["count"] = len(items)
    if ([item["id"] for item in items] != list(row["mapping"]) or
            not all(isinstance(item["is_subsidy"], bool) for item in items)):
        return
    row.update(state="done", items=items)


def read_back(row, api):
    status, _, body = api("calls?idempotency_key=" + row["uuid"])
    if status != 200 or body.get("code") != "ok":
        return
    receipt = body["data"]
    if receipt.get("idempotency_key") != row["uuid"] or receipt.get("capability") != METHOD:
        return
    row["receipt"] = receipt
    rid = receipt.get("request_id")
    if not rid or receipt.get("charged") is None:
        return
    row.update(request_id=rid, charged=receipt["charged"])
    if receipt.get("state") == "settled":
        status, _, result = api("calls/" + str(uuid.UUID(rid)) + "/result")
        if status == 200 and result.get("code") == "ok" and result.get("request_id") == rid:
            accept(row, result, receipt["charged"])


def retry_at(header, body, now):
    delay = max(1, int(body.get("retry_after_seconds") or 0))
    if header:
        if str(header).isdigit():
            delay = max(delay, int(header))
        else:
            delay = max(delay, parsedate_to_datetime(header).timestamp() - now)
    return now + delay


def send(row, api, clock):
    started = time.monotonic()
    try:
        status, wait, body = api(PATH, row)
        rid = body.get("request_id")
        row.update(request_id=rid, code=body.get("code"))
        row["attempts"].append({"http": status, "request_id": rid, "at": clock()})
        if status == 429 and body.get("charged") is False and body.get("retry") == "yes":
            row.update(retry_at=retry_at(wait, body, clock()), state="wait", charged="0")
        elif status == 200 and body.get("code") == "ok" and rid and not body["meta"].get("replayed"):
            accept(row, body, body["meta"]["billing"]["amount"])
        elif body.get("charged") is True:
            row["charged"] = body.get("amount")
        elif body.get("charged") is False:
            row["charged"] = "0"
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError):
        pass  # unknown stays blocked; the only next operation is a receipt lookup
    finally:
        row["elapsed_ms"] += round((time.monotonic() - started) * 1000)


def reconcile(db, rows, api):
    for row in rows:
        if row["state"] == "unknown":
            try:
                read_back(row, api)
            except (OSError, ValueError, TypeError, KeyError, AttributeError):
                pass
            save(db, row)


def run(lines, checkpoint, max_budget, concurrency=1, api=demo, clock=time.time, sleep=time.sleep):
    groups = batches(lines)
    if concurrency not in (1, 2, 4):
        raise ValueError("Concurrency must be 1, 2 or 4")
    if len(groups) * money(CAP) > money(max_budget):
        raise ValueError("Entire order exceeds --max-budget")
    checkpoint = Path(checkpoint).resolve()
    with open(str(checkpoint) + ".lock", "a+b") as lock, closing(sqlite3.connect(checkpoint)) as db:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        status, _, account = api("account")
        if status != 200 or account.get("code") != "ok" or not account["data"]["key"]["id"]:
            raise ValueError("Cannot verify key ID")
        identity = ("demo:" if api is demo else "live:") + account["data"]["key"]["id"]
        rows = load(db, groups, identity, max_budget)
        reconcile(db, rows, api)
        with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as pool:
            while True:
                pending = [r for r in rows if r["state"] != "done"]
                if not pending or any(r["state"] not in ("ready", "wait") for r in pending):
                    break
                now = clock()
                pause = max(r.get("retry_at", 0) for r in pending) - now
                if any(r["state"] == "wait" and
                       (len(r["attempts"]) >= 3 or not 0 <= now + max(0, pause) - r["first_sent"] < DAY)
                       for r in pending):
                    for r in pending:
                        if r["state"] == "wait":
                            r["state"] = "unknown"
                            save(db, r)
                    reconcile(db, rows, api)
                    break
                if pause > 0:
                    sleep(pause)
                    continue
                wave = pending[:concurrency]
                for r in wave:
                    if r["first_sent"] is None:
                        r["first_sent"] = now
                    r.update(state="unknown", charged=None)
                    save(db, r)  # durable before any request, including the first
                futures = [(r, pool.submit(send, r, api, clock)) for r in wave]
                for r, future in futures:
                    future.result()
                    save(db, r)
                if any(r["state"] == "unknown" for r in wave):
                    reconcile(db, wave, api)
                    break
        return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", type=Path)
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--max-budget", required=True)
    parser.add_argument("--concurrency", type=int, choices=[1, 2, 4], default=1)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--yes", action="store_true")
    args = parser.parse_args()
    if args.live != args.yes:
        parser.error("A paid run requires both --live and --yes")
    rows = run(args.ids.read_text(encoding="utf8").splitlines(), args.checkpoint,
               args.max_budget, args.concurrency, live if args.live else demo)
    for row in rows:
        print(json.dumps(row))
    if any(r["state"] != "done" for r in rows):
        raise SystemExit("Stopped. Check receipt and original checkpoint before continuing.")


if __name__ == "__main__":
    main()
