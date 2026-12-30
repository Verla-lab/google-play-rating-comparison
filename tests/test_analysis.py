import json
import sys
import unittest
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "src"))
from export import build, project, unique  # noqa: E402


class Report(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((root / "examples/input.json").read_text())
        self.rows = self.data["records"]

    def reject(self, **updates):
        self.rows[0].update(updates)
        with self.assertRaises(ValueError):
            build(self.data)

    def test_incomplete(self):
        for status in ["verification", "partial", "denied", "rate_limited", None]:
            self.data["status"] = status
            with self.assertRaises(ValueError):
                build(self.data)

    def test_empty(self):
        self.rows.clear()
        with self.assertRaises(ValueError):
            build(self.data)

    def test_extra_fields(self):
        self.reject(email="do-not-export")

    def test_duplicate_key(self):
        with self.assertRaises(ValueError):
            unique([("x", 1), ("x", 2)])

    def test_order(self):
        original = build(self.data)
        self.rows.reverse()
        self.assertEqual(build(self.data), original)

    def test_limit(self):
        self.data["records"] = self.rows * 5001
        with self.assertRaises(ValueError):
            build(self.data)

    def test_delta(self):
        self.assertEqual(
            [r["delta"] for r in build(self.data)], ["-0.60", "0.30", None, None]
        )

    def test_min(self):
        row = build(self.data)[0]
        self.assertEqual((row["US_min"], row["DE_min"]), (1000000, 1000000))

    def test_reverse(self):
        self.data["markets"].reverse()
        self.assertEqual(build(self.data)[0]["delta"], "0.60")

    def test_missing(self):
        self.assertEqual(build(self.data)[2]["state"], "missing_DE")

    def test_unrated(self):
        self.assertEqual(build(self.data)[3]["state"], "unrated")

    def test_other(self):
        self.reject(gl="IN")

    def test_dupe(self):
        self.rows.append(self.rows[0])
        self.assertEqual(len(build(self.data)), 4)

    def test_conflict(self):
        self.rows.append(dict(self.rows[0], rating=2))
        with self.assertRaises(ValueError):
            build(self.data)

    def test_identical(self):
        self.data["markets"] = ["DE", "DE"]
        with self.assertRaises(ValueError):
            build(self.data)

    def test_score(self):
        self.reject(rating=True)

    def test_floor(self):
        self.reject(installs_min=-1)

    def test_sheet(self):
        self.reject(sku="=demo.app")

    def test_projection(self):
        a = self.rows[0]
        self.assertEqual(
            project(
                [
                    dict(
                        a,
                        source="play.google.com",
                        price_source="listing",
                        title="Demo",
                    )
                ]
            ),
            [a],
        )

    def test_reject_block(self):
        with self.assertRaises(ValueError):
            project(
                [
                    dict(
                        self.rows[0],
                        source="play.google.com",
                        price_source="listing",
                        status="blocked",
                    )
                ]
            )
