"""Check published population scenarios against the shared calculation implementation."""
from pathlib import Path
import re
import unittest

from tools.calculators import population_share

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "research/macro/china/china-urbanization-metropolitan-concentration-2026.md"


class PublishedTableTests(unittest.TestCase):
    def test_population_scenarios_b_and_c(self):
        doc = SOURCE.read_text(encoding="utf-8")
        for section, group, increases in [
            ("B", 9.538, [0, .03, .06]),
            ("C", 14.0489*.32, [0, .02, .04]),
        ]:
            with self.subTest(section=section):
                block = doc.split("### 情景"+section+"：", 1)[1].split("\n### ", 1)[0].split("\n## ", 1)[0]
                rows = re.findall(r"^\| (2025|2035|2040|2050) \| (.+?) \|$", block, re.M)
                self.assertEqual([int(y) for y, _ in rows], [2025, 2035, 2040, 2050])
                for year, values in rows:
                    cells = values.split(" | ")
                    self.assertEqual(len(cells), len(increases))
                    for displayed, increase in zip(cells, increases):
                        number = displayed.strip().removeprefix("约").removesuffix("%")
                        decimals = len(number.split(".")[-1]) if "." in number else 0
                        actual = 100*population_share(14.0489, group, -.0339, increase, int(year)-2025)
                        self.assertEqual(round(actual, decimals), float(number), (section, year, increase))


if __name__ == "__main__":
    unittest.main()
