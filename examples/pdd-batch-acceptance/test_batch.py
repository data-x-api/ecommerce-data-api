import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import Mock

from batch import CAP, DAY, METHOD, PATH, batches, demo, retry_at, run


class Acceptance(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.db = Path(directory.name) / "check.sqlite"
        self.ids = [str(i) for i in range(1, 102)]

    def test_ids_use_only_one_to_twenty_two_ascii_digits(self):
        self.assertEqual(batches(["1", "9"*22]), [{"1": [1], "9"*22: [2]}])
        for value in ("1２", "１２", "1٢", " ", "", " 1", "1 ", "1\t2", "01", "0", "9"*23):
            with self.subTest(value=value), self.assertRaises(ValueError):
                batches(["101", value])

    def test_offline_dedup_budget_and_resume(self):
        api = Mock(side_effect=demo)
        lines = ["1"] + self.ids
        for budget in ("0.035999", "NaN", "-1"):
            with self.assertRaises(ValueError):
                run(lines, self.db, budget, 4, api)
        api.assert_not_called()
        rows = run(lines, self.db, "0.036", 4, api)
        self.assertEqual([r["count"] for r in rows], [50, 50, 1])
        self.assertEqual(rows[0]["mapping"]["1"], [1, 2])
        self.assertFalse(rows[0]["items"][1]["is_subsidy"])
        self.assertEqual(len({r["uuid"] for r in rows}), 3)
        self.assertEqual(run(lines, self.db, "0.036", 1, api), rows)
        self.assertEqual(sum(c.args[0] == PATH for c in api.call_args_list), 3)
        with self.assertRaises(ValueError):
            run(self.ids, self.db, "0.036", 1, api)
        api.side_effect = lambda path: (200, None, {"code": "ok", "data": {"key": {"id": "other"}}})
        with self.assertRaises(ValueError):
            run(lines, self.db, "0.036", 1, api)

    def test_concurrency(self):
        for n in (1, 2, 4):
            barrier = threading.Barrier(n, timeout=5)

            def api(path, row=None):
                if row:
                    barrier.wait()
                return demo(path, row)
            rows = run([str(i) for i in range(1, 201)], self.db.with_suffix(f".{n}"), "0.048", n, api)
            self.assertTrue(all(r["state"] == "done" for r in rows))

    def test_wait_survives_restart_and_uses_same_key(self):
        now = [100]
        keys = []

        def api(path, row=None):
            if row:
                keys.append((row["uuid"], now[0]))
                if len(keys) == 1:
                    return 429, "15", {"charged": False, "retry": "yes"}
            return demo(path, row)

        def crash(seconds):
            raise InterruptedError()

        with self.assertRaises(InterruptedError):
            run(["1"], self.db, CAP, 1, api, lambda: now[0], crash)
        rows = run(["1"], self.db, CAP, 1, api, lambda: now[0], lambda s: now.append(now.pop()+s))
        self.assertEqual(keys, [(rows[0]["uuid"], 100), (rows[0]["uuid"], 115)])
        self.assertEqual(rows[0]["charged"], CAP)
        self.assertEqual(retry_at("Thu, 01 Jan 1970 00:02:00 GMT", {}, 100), 120)

    def test_expired_wait_never_resubmits(self):
        api = Mock(side_effect=lambda path, row=None:
                   (429, "5", {"charged": False, "retry": "yes"}) if row else demo(path))
        with self.assertRaises(InterruptedError):
            run(["1"], self.db, CAP, 1, api, lambda: 100, Mock(side_effect=InterruptedError))
        rows = run(["1"], self.db, CAP, 1, api, lambda: 100+DAY)
        self.assertEqual(rows[0]["state"], "unknown")
        self.assertEqual(sum(c.args[0] == PATH for c in api.call_args_list), 1)
        self.assertTrue(api.call_args.args[0].startswith("calls?"))

    def test_missing_or_wrong_ids_and_charged_failure_stop(self):
        for error in ("missing", "extra", "wrong", "duplicate", "invalid", "charged"):
            def api(path, row=None):
                if not row:
                    return demo(path)
                if error == "charged":
                    return 404, None, {"code": "not_found", "charged": True, "amount": CAP}
                status, headers, body = demo(path, row)
                items = body["data"]["items"]
                if error == "missing":
                    items.pop()
                elif error == "extra":
                    items.append(items[0])
                elif error == "invalid":
                    items[0]["is_subsidy"] = 0
                else:
                    items[0]["id"] = "2" if error == "duplicate" else "wrong"
                return status, headers, body
            rows = run(self.ids, self.db.with_suffix("." + error), "0.036", 1, api)
            self.assertEqual([r["state"] for r in rows], ["unknown", "ready", "ready"])
            self.assertEqual(rows[0]["charged"], CAP)

    def test_lost_response_recovers_only_by_receipt(self):
        purchases = []
        settled = False

        def api(path, row=None):
            if row:
                purchases.append(row)
                if len(purchases) == 1:
                    raise TimeoutError()
            if path.startswith("calls?"):
                key = purchases[0]["uuid"]
                self.assertEqual(path, "calls?idempotency_key=" + key)
                receipt = dict(idempotency_key=key, capability=METHOD, request_id=key,
                               state="settled" if settled else "in_progress", charged=CAP if settled else None)
                return 200, None, {"code": "ok", "data": receipt}
            if path.endswith("/result"):
                status, headers, body = demo(PATH, purchases[0])
                body["meta"]["billing"]["amount"] = "0"
                return status, headers, body
            return demo(path, row)
        for _ in range(2):
            rows = run(self.ids, self.db, "0.036", 1, api)
            self.assertEqual(rows[0]["state"], "unknown")
            self.assertEqual(len(purchases), 1)
        settled = True
        rows = run(self.ids, self.db, "0.036", 1, api)
        self.assertEqual(len(purchases), 3)
        self.assertEqual([r["charged"] for r in rows], [CAP]*3)
        self.assertEqual([r["state"] for r in rows], ["done"]*3)


if __name__ == "__main__":
    unittest.main()
