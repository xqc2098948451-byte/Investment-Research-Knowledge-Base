"""Regression tests for lookup navigation; no internet or third-party packages."""

from pathlib import Path
import re
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LOOKUP = ROOT / "08-知识检索"
CASE_DIR = ROOT / "04-案例研究" / "金融事件"


class KnowledgeLookupTests(unittest.TestCase):
    def test_aliases_point_to_new_short_answers(self):
        aliases = (LOOKUP / "术语别名索引.md").read_text(encoding="utf-8")
        expected = {
            "实际收益": "K005-名义与实际收益.md",
            "净资产": "K006-净资产与现金流.md",
            "现金流": "K006-净资产与现金流.md",
            "应急金": "K004-应急资金可用性.md",
        }
        for term, card in expected.items():
            with self.subTest(term=term):
                rows = [line for line in aliases.splitlines() if line.startswith(f"| {term} /")]
                self.assertEqual(len(rows), 1)
                if rows:
                    self.assertIn(f"知识卡片/{card}", rows[0])

    def test_new_short_answers_have_sources_and_curriculum_routes(self):
        index = (LOOKUP / "按问题检索.md").read_text(encoding="utf-8")
        cards = {
            "K004-应急资金可用性.md": ("consumerfinance.gov", "3.2-应急资金管理.md"),
            "K005-名义与实际收益.md": ("fred.stlouisfed.org", "1.3-通货膨胀与购买力.md"),
            "K006-净资产与现金流.md": ("investor.gov", "2.2-个人资产负债表.md"),
        }
        for filename, (source, lesson) in cards.items():
            with self.subTest(card=filename):
                page = LOOKUP / "知识卡片" / filename
                self.assertTrue(page.is_file())
                if not page.is_file():
                    continue
                body = page.read_text(encoding="utf-8")
                self.assertIn(source, body)
                self.assertIn(lesson, body)
                self.assertIn("核验日期", body)
                self.assertTrue("条件" in body or "局限" in body)
                self.assertIn(f"知识卡片/{filename}", index)
        formula = (ROOT / "05-金融数学与模型/基础公式/已学金融公式汇总.md").read_text(encoding="utf-8")
        card = (LOOKUP / "知识卡片/K005-名义与实际收益.md")
        if card.is_file():
            self.assertIn("r_real = (1 + r_nominal) / (1 + π) - 1", formula)
            self.assertIn("r_real = (1 + r_nominal) / (1 + π) - 1", card.read_text(encoding="utf-8"))

    def test_problem_routes_disclose_available_material(self):
        page = (LOOKUP / "按问题检索.md").read_text(encoding="utf-8")
        questions = list(re.finditer(r"^\*\*(.+?[？?])\*\*(.*)$", page, flags=re.M))
        self.assertGreaterEqual(len(questions), 21)
        for i, match in enumerate(questions):
            end = questions[i + 1].start() if i + 1 < len(questions) else len(page)
            block = page[match.end():end]
            with self.subTest(question=match.group(1)):
                state = re.fullmatch(r" · 状态：`(速查正文|仅课程大纲|需现时核验)`", match.group(2))
                self.assertIsNotNone(state)
                if state and state.group(1) == "速查正文":
                    self.assertTrue("知识卡片/K" in block or "已学金融公式汇总.md" in block)
        self.assertIn("需现时核验", page)
        self.assertIn("辖区", page)
        self.assertIn("具体产品", page)

    def test_partial_related_cards_are_not_called_direct_short_answers(self):
        page = (LOOKUP / "按问题检索.md").read_text(encoding="utf-8")
        for question in (
            "信用债和国债有哪些不同风险？",
            "业绩跑赢指数是否等于完成财务目标？",
        ):
            with self.subTest(question=question):
                self.assertIn(f"**{question}** · 状态：`仅课程大纲`", page)
        self.assertIn("关联卡片仅解释部分机制", page)

    def test_topic_index_covers_exactly_36_l1_lessons(self):
        index = (LOOKUP / "主题索引.md").read_text(encoding="utf-8")
        indexed = re.findall(r"^\|\s*\[(\d+\.\d+)\s", index, flags=re.M)
        existing = []
        for path in (ROOT / "01-基础知识-L1").glob("M*/*.md"):
            match = re.match(r"^(\d+\.\d+)-.+\.md$", path.name)
            if match:
                existing.append(match.group(1))
        self.assertEqual(len(existing), 36)
        self.assertEqual(len(indexed), 36)
        self.assertEqual(len(set(indexed)), 36)
        self.assertEqual(set(indexed), set(existing))

    def test_all_lookup_and_case_relative_links_exist(self):
        paths = list(LOOKUP.rglob("*.md")) + list(CASE_DIR.rglob("*.md"))
        self.assertGreaterEqual(len(paths), 10)
        for page in paths:
            content = page.read_text(encoding="utf-8")
            for match in re.finditer(r"\[[^\]\n]+\]\(([^)\n]+)\)", content):
                target = match.group(1).split("#", 1)[0]
                if not target or re.match(r"^(https?://|mailto:)", target):
                    continue
                target_file = (page.parent / unquote(target)).resolve()
                with self.subTest(page=str(page.relative_to(ROOT)), target=target):
                    self.assertTrue(target_file.is_file(), f"Broken lookup link: {page}: {target}")

    def test_historical_cases_contain_primary_sources_and_limits(self):
        cases = list(CASE_DIR.glob("E*.md"))
        self.assertGreaterEqual(len(cases), 2)
        for page in cases:
            content = page.read_text(encoding="utf-8")
            with self.subTest(case=page.name):
                self.assertIn("## ", content)
                self.assertIn("https://", content)
                self.assertTrue("局限" in content or "不能" in content)
        self.assertIn("federalreserve.gov", (CASE_DIR / "E001-2023硅谷银行危机.md").read_text(encoding="utf-8"))
        self.assertIn("bis.org", (CASE_DIR / "E002-2022股债同跌.md").read_text(encoding="utf-8"))

    def test_historical_event_dates_are_separate_from_report_dates(self):
        svb = (CASE_DIR / "E001-2023硅谷银行危机.md").read_text(encoding="utf-8")
        stock_bond = (CASE_DIR / "E002-2022股债同跌.md").read_text(encoding="utf-8")
        self.assertIn("3月9日", svb)
        self.assertIn("400亿美元", svb)
        self.assertIn("2023年4月28日", svb)
        self.assertIn("2021年中期", stock_bond)
        self.assertIn("发布于2023年", stock_bond)
        self.assertIn("2026-11-12", stock_bond)
        self.assertIn("2022-ar-financial-stability.htm", stock_bond)
        self.assertIn("美国长期国债价格", stock_bond)
        self.assertIn("股票价格", stock_bond)
        self.assertIn("不等于总回报", stock_bond)


if __name__ == "__main__":
    unittest.main()
