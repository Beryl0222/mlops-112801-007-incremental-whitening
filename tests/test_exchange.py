import json
from pathlib import Path
import unittest

import numpy as np


class ExchangeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = Path(__file__).resolve().parents[1] / "fixtures" / "whitening.json"
        cls.data = json.loads(source.read_text(encoding="utf-8"))

    def test_missingness_creates_distinct_pair_support(self):
        obs = {row["id"]: row for row in self.data["observations"]}
        b2_ids = {"t3", "t4", "t5", "t6", "t7", "t8"}
        xyz = self.data["groups"]["joint"]
        pair_supports = {
            (x, y): {key for key in b2_ids if {x, y} <= obs[key]["value"].keys()}
            for x, y in (("a", "b"), ("a", "c"), ("b", "c"))
        }
        self.assertEqual(set(xyz), {"a", "b", "c"})
        self.assertTrue(all(len(ids) >= 2 for ids in pair_supports.values()))
        self.assertEqual(len({frozenset(ids) for ids in pair_supports.values()}), 3)
        self.assertTrue(all(obs[i]["value"]["b"] * obs[i]["value"]["c"] < 0
                            for i in pair_supports["b", "c"]))

    def test_replay_and_online_use_distinct_requests_with_shared_pairs(self):
        updates = self.data["updates"]
        self.assertEqual(updates[1], updates[2])
        self.assertNotEqual(updates[1]["drop"], updates[3]["drop"])
        self.assertTrue(set(self.data["groups"]["pair"]) <= set(self.data["groups"]["joint"]))
        self.assertEqual({q["via"] for q in self.data["queries"]}, {"online", "replay"})
