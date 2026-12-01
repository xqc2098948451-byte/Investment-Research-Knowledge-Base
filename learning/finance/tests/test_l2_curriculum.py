"""L2 single-curriculum and prerequisite regression checks."""
from collections import Counter
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
L2 = ROOT / "02-分析方法-L2"
PLAN = L2 / "L2经济学与投资分析学习路线.md"


class L2CurriculumTests(unittest.TestCase):
    def test_canonical_units_and_prerequisites(self):
        rows = [ln.strip("|").split("|") for ln in PLAN.read_text(encoding="utf-8").splitlines()
                if re.match(r"^\| L2-\d{2} \|", ln)]
        rows = [[x.strip() for x in row] for row in rows]
        self.assertEqual([f"L2-{i:02}" for i in range(1, 46)], [row[0] for row in rows])
        self.assertEqual(dict(zip([f"M{i:02}" for i in range(1, 9)], [18, 2, 3, 9, 5, 2, 3, 3])),
                         dict(Counter(row[1] for row in rows)))
        for index, row in enumerate(rows, 1):
            self.assertEqual(7, len(row), row)
            if row[-1] != "L1":
                deps = [int(x) for x in re.findall(r"\b\d{2}\b", row[-1])]
                self.assertTrue(deps, row)
                self.assertTrue(all(0 < d < index for d in deps), row)

    def test_legacy_aliases_map_to_canonical_units_without_second_curriculum(self):
        plans = sorted(L2.glob("M*/教学规划.md"))
        self.assertEqual(8, len(plans))
        old = []
        for p in plans:
            body = p.read_text(encoding="utf-8")
            self.assertIn("L2经济学与投资分析学习路线.md", body)
            self.assertIn("检索别名", body)
            self.assertNotIn("## 计划学习的模型", body)
            self.assertNotIn("学习状态：未开始", body)
            aliases = [l for l in body.splitlines() if re.match(r"^\| M\d{2}-A\d{2} ", l)]
            old.extend(re.findall(r"M\d{2}-A\d{2}", "\n".join(aliases)))
            for line in aliases:
                self.assertRegex(line, r"\| L2-\d{2}")
        self.assertEqual(36, len(old))
        self.assertEqual(36, len(set(old)))


if __name__ == "__main__":
    unittest.main()
