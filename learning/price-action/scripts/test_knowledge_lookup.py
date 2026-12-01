#!/usr/bin/env python3
"""Regression checks for symptom lookup and stable knowledge references."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parent
sys.path.insert(0, str(SCRIPTS))
from search_knowledge import lookup  # noqa: E402


class KnowledgeSearchTests(unittest.TestCase):
    def test_public_breakout_case_is_returned_for_matching_problem(self):
        result = lookup("刚突破就回到原区间了")
        match = next(row for row in result["problem_matches"] if row["id"] == "P016")
        self.assertEqual(match["case_paths"], ["knowledge/cases/CASE-20240111-001.md"])
        for path in match["case_paths"]:
            self.assertTrue((ROOT / path).is_file())

    def test_catalog_has_all_74_course_points(self):
        course = json.loads((ROOT / "knowledge/catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(len(course["entries"]), 74)
        self.assertEqual(len({x["id"] for x in course["entries"]}), 74)
        for item in course["entries"]:
            self.assertTrue((ROOT / item["path"]).is_file())
            self.assertEqual(item["status"], "reference_draft")

    def test_bos_query_returns_no_fabricated_brooks_claim(self):
        # Do not synthesize knowledge beyond the supported course catalog.
        result = lookup("BOS CHoCH")
        self.assertEqual(result["reference_status"].startswith("reference_draft"), True)

    def test_exact_course_id_lookup(self):
        result = lookup("L1-06.02")
        self.assertEqual(result["point_matches"][0]["id"], "L1-06.02")

    def test_english_high_two_alias(self):
        results = lookup("H2")
        self.assertTrue(any(x["id"] == "L3-01.03" for x in results["point_matches"]))

    def test_breakout_close_query(self):
        result = lookup("收盘突破")
        self.assertTrue(any(x["id"] == "L1-06.02" for x in result["point_matches"]))

    def test_forward_looking_bias(self):
        result = lookup("前视偏差")
        self.assertTrue(any(x["id"] == "L3-06.03" for x in result["point_matches"]))

    def test_problem_route_guides_are_real_files(self):
        routes = json.loads((ROOT / "knowledge/problem_routes.json").read_text(encoding="utf-8"))["routes"]
        self.assertEqual(len(routes), 36)
        for item in routes:
            self.assertTrue((ROOT / item["guide"]).is_file(), item["guide"])
            self.assertTrue(item["concept_ids"], item["id"])

    def test_cli_json_output(self):
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS / "search_knowledge.py"), "突破后回落", "--json"],
            cwd=ROOT, capture_output=True, text=True, check=False, timeout=20
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        found = json.loads(proc.stdout)
        self.assertEqual(found["query"], "突破后回落")
        self.assertTrue(found["point_matches"] or found["problem_matches"])

    def test_lookup_does_not_modify_progress(self):
        before = (ROOT / "LEARNING_STATE.json").read_bytes()
        lookup("止损滑点")
        after = (ROOT / "LEARNING_STATE.json").read_bytes()
        self.assertEqual(before, after)

    def test_public_breakout_case_is_verifiable_and_excluded_from_blind_tests(self):
        case_path = ROOT / "knowledge/cases/CASE-20240111-001.md"
        self.assertTrue(case_path.is_file())
        case = case_path.read_text(encoding="utf-8")
        index = (ROOT / "knowledge/cases/README.md").read_text(encoding="utf-8")
        self.assertIn("CASE-20240111-001.md", index)
        for fact in (
            "BTCUSDT", "现货", "4h", "2024-01-11 16:00 UTC",
            "47695.93", "48969.48", "46783.78",
            "87e793786cacd14285fe8a54c2a96bdb7f618861e30c63ba962b09e5500bc937",
            "review", "不可用于正式盲测", "非学员原始判断",
        ):
            with self.subTest(fact=fact):
                self.assertIn(fact, case)


if __name__ == "__main__":
    unittest.main()
