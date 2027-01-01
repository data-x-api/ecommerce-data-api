import contextlib
import csv
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import price_compare as compare
import price_watch as watch


class Prices(unittest.TestCase):
    def setUp(self):
        self.first, self.next = compare.sample(1), compare.sample(2)
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.out = Path(self.temp.name) / "prices.csv"
        network = patch("dataxapi.urlopen", side_effect=AssertionError("offline only"))
        network.start()
        self.addCleanup(network.stop)

    def run_cli(self, script, *args):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), patch("sys.argv", ["test", *args, "--out", str(self.out)]):
            script.main()
        return output.getvalue()

    def test_two_runs_and_repeat(self):
        self.assertIn("首次", self.run_cli(watch, "--demo-day", "1"))
        self.assertIn("-3.00 CNY", self.run_cli(watch, "--demo-day", "2"))
        self.assertIn("没有待查", self.run_cli(watch, "--demo-day", "2"))
        with self.out.open(encoding="utf-8-sig", newline="") as f:
            _, first, second = csv.reader(f)
        self.assertEqual(first[2], "'00012345678901234567890")
        self.assertEqual(second[3], "'007")
        self.assertIn("+08:00", second[8])

    def test_no_false_changes(self):
        for field, value in (("variant", ""), ("variant", "x"), ("price", ""), ("currency", "USD"),
                             ("minimum", "10"), ("shop", "002"), ("price", "NaN"), ("price", "1,2")):
            with self.subTest(field=field):
                self.assertIn("不可比", watch.change({**self.next, field: value}, [self.first]))
        self.assertIn("不可比", watch.change(self.next, [self.first, self.first]))
        self.assertIn("不可比", watch.change(self.next, [{**self.first, "price": ""}]))
        self.assertIn("首次", watch.change({**self.next, "site": "jd"}, [self.first]))
        self.assertEqual(watch.day_of("2026-12-29T18:00:00Z"), watch.day_of("2026-12-30T02:00:00+08:00"))

    def test_real_shapes_mocked(self):
        items = [{"id": "0001", "title": "=1", "url": "\tsite", "currency": "CNY", "price": "12",
                  "shop": {"id": "007"}, "ext": {"variants": [{"id": "03"}, {"id": "04", "price": "15"}]}}]
        with patch.object(compare, "need_key"), patch.object(compare, "Api") as api:
            api.return_value.call.return_value = {"data": {"items": items}}
            self.run_cli(compare, "cup", "--site", "jd,jd", "--yes")
            api.return_value.call.assert_called_once()
        with self.out.open(encoding="utf-8-sig", newline="") as f:
            _, a, b = csv.reader(f)
        self.assertEqual((a[7], b[7], b[9], b[10]), ("", "15", "'=1", "'\tsite"))
        ids = self.out.with_suffix(".txt")
        ids.write_text("alibaba_1688 0001\nalibaba_1688 0001\n")
        with patch.object(watch, "need_key"), patch.object(watch, "Api") as api:
            api.return_value.call.return_value = {"data": {"item": items[0]}}
            self.run_cli(watch, str(ids), "--yes")
            self.run_cli(watch, str(ids), "--yes")
            api.return_value.call.assert_called_once_with("alibaba_1688.products.get", id="0001", view="full", max_price="0.005")

    def test_replay_export_with_no_network(self):
        self.run_cli(compare)
        first = self.out
        self.out = first.with_name("history.csv")
        self.assertIn("首次", self.run_cli(watch, "--snapshot", str(first)))
        with first.open("w", newline="") as f:
            csv.writer(f).writerows([compare.HEAD, compare.cells({**self.first, "variant": "008"})])
        self.assertIn("008", self.run_cli(watch, "--snapshot", str(first)))
        self.assertIn("-3.00 CNY", self.run_cli(watch, "--demo-day", "2"))

    def test_cells(self):
        for start in ("=", "+", "-", "@", "\t", "\r", "  =", "'", " +", "\n"):
            self.assertEqual(compare.cell(start + "1"), "'" + start + "1")
            self.assertEqual(compare.uncell(compare.cell(start + "1")), start + "1")
