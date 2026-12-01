"""Regression guard: teaching grouping preserves canonical L1 topic order and IDs."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "00-学习指南" / "L1合并授课计划.md"


class TeachingUnitsTests(unittest.TestCase):
    def test_units_cover_l1_exactly_once_in_original_order(self):
        expected = {}
        for path in (ROOT / "01-基础知识-L1").glob("M*/*.md"):
            match = re.match(r"^(\d+\.\d+)-", path.name)
            if match:
                expected[match.group(1)] = path.resolve()
        rows = [line for line in PLAN.read_text(encoding="utf-8").splitlines()
                if re.match(r"^\| U\d{2} \|", line)]
        self.assertEqual(len(expected), 36)
        # The unit count is adjustable; coverage and original order are invariant.
        ids = []
        unit_ids = []
        for row in rows:
            cells = row.split("|")
            unit_ids.append(cells[1].strip())
            for topic, target in re.findall(r"\[(\d+\.\d+) [^\]]+\]\(([^)]+)\)", cells[4]):
                ids.append(topic)
                self.assertEqual((PLAN.parent / target).resolve(), expected[topic])
        self.assertEqual(unit_ids, [f"U{i:02d}" for i in range(1, len(rows) + 1)])
        self.assertEqual(ids, sorted(expected, key=lambda x: tuple(map(int, x.split(".")))))
        self.assertEqual(len(ids), len(set(ids)))
        self.assertLessEqual(len(rows), len(expected))


if __name__ == "__main__":
    unittest.main()
