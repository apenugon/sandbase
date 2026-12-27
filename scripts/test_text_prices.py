import json
import runpy
import unittest
from decimal import Decimal

import build_catalog as build

estimate = runpy.run_path(str(build.ROOT / "examples/python/estimate_text.py"))["estimate"]


class TextPrices(unittest.TestCase):
    def test_snapshot_matches_published_records(self):
        table = json.loads((build.ROOT / "catalog/text-prices.json").read_text())
        index = json.loads((build.ROOT / "catalog/index.json").read_text())
        self.assertEqual(table["generated_at"], index["generated_at"])
        expected = {}
        for row in index["models"]:
            if row["type"] != "llm" or row.get("status") == "coming_soon":
                continue
            record = json.loads((build.ROOT / row["record"]).read_text())
            tiers = build.text_rates(record["pricing"])
            if tiers:
                expected[row["name"]] = {"context": record.get("context_length"), "tiers": tiers}
        self.assertEqual(table["models"], expected)

    def test_tier_boundaries_and_cost(self):
        price = {"currency": "USD", "model": "per_token", "per_million_tokens": {"input": 1, "output": 2}}
        model = {"context": 1000}
        for op, lower in [(">", 101), (">=", 100)]:
            price["formula"] = (f"usage.prompt_tokens {op} 100 ? (usage.prompt_tokens * 3 / 1000000 + "
                                "usage.completion_tokens * 4 / 1000000) : "
                                "(usage.prompt_tokens * 1 / 1000000 + usage.completion_tokens * 2 / 1000000)")
            model["tiers"] = build.text_rates(price)
            self.assertEqual(estimate(model, lower - 1, 1)[0], 0)
            self.assertEqual(estimate(model, lower, 1)[0], lower)
            self.assertEqual(estimate(model, 200, 50)[3], Decimal("0.0008"))
        with self.assertRaises(ValueError):
            estimate(model, 999, 2)
        with self.assertRaises(ValueError):
            estimate(model, -1, 2)
        price["formula"] += " + 0.01"
        self.assertEqual(build.text_rates(price), [])
        self.assertEqual(build.text_rates({"model": "unknown"}), [])
