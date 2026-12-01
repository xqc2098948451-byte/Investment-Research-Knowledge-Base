"""Regression checks for dated QS university shortlist and evidence provenance.

Scope: static repository assertions only; not proof of rankings freshness or textbook content.
"""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
RANKING = ROOT / "07-参考资料/2026-QS会计与金融前20院校索引.md"
CATALOG = ROOT / "07-参考资料/参考资源.md"
UNIVERSITY = ROOT / "07-参考资料/名校教材与公开课程索引.md"


class QsUniversitySourceTests(unittest.TestCase):
    def test_ranking_has_20_institutions_and_ties(self):
        text = RANKING.read_text(encoding="utf-8")
        rows = [
            ln for ln in text.splitlines()
            if re.match(r"^\| (?:[1-9]|1\d|20|=15) \|", ln)
        ]
        self.assertEqual(20, len(rows))
        ranks = [row.split("|")[1].strip() for row in rows]
        self.assertEqual(
            [str(i) for i in range(1, 15)] + ["=15"] * 3 + ["18", "19", "20"],
            ranks
        )
        self.assertEqual(20, len({row.split("|")[2].strip() for row in rows}))
        self.assertIn("Accounting & Finance", text)
        self.assertIn("2026-03-25", text)
        self.assertIn("课程介绍", text)
        self.assertIn("不是纯金融学", text)

    def test_source_register_contains_new_official_course_candidates(self):
        text = CATALOG.read_text(encoding="utf-8")
        source_ids = re.findall(r"^\| (R\d+) \|", text, flags=re.M)
        expected = [f"R{i:02}" for i in range(1, 49)]
        self.assertEqual(expected, source_ids[:len(expected)])
        self.assertEqual(len(source_ids), len(set(source_ids)))
        self.assertEqual(
            [f"R{i:02}" for i in range(1, len(source_ids) + 1)],
            source_ids
        )
        for identifier in expected[24:]:
            self.assertIn(f"| {identifier} |", text)
        self.assertIn("R38", text)
        self.assertIn("全文未成功读取", text)
        self.assertIn("示例参考书", text)

    def test_ranking_references_valid_catalog_source_ids(self):
        ranking = RANKING.read_text(encoding="utf-8")
        catalog = CATALOG.read_text(encoding="utf-8")
        available = set(re.findall(r"^\| (R\d+) \|", catalog, flags=re.M))
        rows = [
            line for line in ranking.splitlines()
            if re.match(r"^\| (?:[1-9]|1\d|20|=15) \|", line)
        ]
        for line in rows:
            cells = [s.strip() for s in line.strip("|").split("|")]
            self.assertEqual(5, len(cells), line)
            for source in re.findall(r"R\d+", cells[3]):
                with self.subTest(row=cells[1], source=source):
                    self.assertIn(source, available)
        university = UNIVERSITY.read_text(encoding="utf-8")
        self.assertIn("indicative", university.lower())
        self.assertIn("2026-QS会计与金融前20院校索引.md", university)

    def test_opening_rules_prioritize_textbook_not_rank(self):
        for path in [
            ROOT / "GPT_START_HERE.md",
            ROOT / "PROJECT_INSTRUCTIONS.md",
            ROOT / "00-学习指南/GPT-学习调用规范.md"
        ]:
            with self.subTest(path=path.name):
                text = path.read_text(encoding="utf-8")
                self.assertIn("2026-QS会计与金融前20院校索引.md", text)
                self.assertIn("L1", text)
                self.assertIn("教材", text)


if __name__ == "__main__":
    unittest.main()
