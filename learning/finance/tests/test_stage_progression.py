"""Ensure the knowledge index uses whole-level gates, not per-topic vertical jumps."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
L1 = ROOT / "01-基础知识-L1"
L2 = ROOT / "02-分析方法-L2"
L3 = ROOT / "03-综合应用-L3"


def content(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


class StageProgressionTests(unittest.TestCase):
    def test_global_gate_policy_is_written_and_linked(self):
        rules = content("00-学习指南/整层递进与通关规则.md")
        for phrase in (
            "L1 全体系基础",
            "L1 整层通关考核",
            "L2 整层通关考核",
            "L3：只在基础与分析两层都完成后整合",
            "不能",
            "36",
        ):
            self.assertIn(phrase, rules)
        for name in (
            "README.md",
            "GPT_START_HERE.md",
            "PROJECT_INSTRUCTIONS.md",
            "00-学习指南/学习路径.md",
            "00-学习指南/三级递进学习标准.md",
            "00-学习指南/GPT-学习调用规范.md",
        ):
            with self.subTest(file=name):
                self.assertIn("整层", content(name))

    def test_all_36_l1_courses_keep_prerequisites_inside_l1(self):
        lessons = [
            p for p in L1.rglob("*.md")
            if re.fullmatch(r"\d+\.\d+-.*\.md", p.name)
        ]
        self.assertEqual(36, len(lessons))
        for p in lessons:
            text = p.read_text(encoding="utf-8")
            with self.subTest(path=p.relative_to(ROOT).as_posix()):
                self.assertEqual(11, len(re.findall(r"^## ", text, re.M)))
                self.assertIn("## 十一、知识衔接", text)
                transition = text.split("## 十一、知识衔接", 1)[1]
                self.assertIn("**阶段约束**", transition)
                self.assertIn("全部36节基础课", transition)
                self.assertIn("L2八模块与整层考核", transition)
                self.assertIn("未来知识索引", transition)
                self.assertIn("整层递进与通关规则.md", transition)
                self.assertIn("学习状态以 PROGRESS 为准", text)
                self.assertNotIn("后续方向：先核对本模块目录中的后续课程与前置要求，再进入 L2", text)

    def test_all_8_l2_modules_require_global_l2_gate(self):
        plans = sorted(L2.glob("M*/教学规划.md"))
        self.assertEqual(8, len(plans))
        for p in plans:
            body = p.read_text(encoding="utf-8")
            with self.subTest(module=p.parent.name):
                self.assertIn("**阶段约束**", body)
                self.assertIn("L1全部36节基础课及L1整层考核", body)
                self.assertIn("L2全部八模块与L2整层综合考核", body)
                self.assertIn("未来L3专题索引", body)
                self.assertNotIn("形成可复核的分析记录后，进入", body)

    def test_all_8_l3_projects_require_full_l1_and_l2(self):
        projects = sorted(L3.glob("M*/实践专题.md"))
        self.assertEqual(8, len(projects))
        for p in projects:
            body = p.read_text(encoding="utf-8")
            with self.subTest(module=p.parent.name):
                self.assertIn("## 阶段准入与知识整合", body)
                self.assertIn("L1八模块36课及L1整层综合考核", body)
                self.assertIn("L2八模块分析及L2整层综合考核", body)
                self.assertIn("**阶段约束**", body)

    def test_l1_prerequisites_are_earlier_in_default_learning_order(self):
        dep = content("00-学习指南/知识依赖关系.md")
        rows = [line for line in dep.splitlines() if line.startswith("| [")]
        self.assertEqual(36, len(rows))
        for row in rows:
            values = row.strip().split("|")
            own = re.match(r"\s*\[(\d+)\.(\d+)\s", values[1])
            self.assertIsNotNone(own, row)
            own_id = int(own[1]) * 100 + int(own[2])
            prior = re.findall(r"\[(\d+)\.(\d+)\s", values[2])
            for module, num in prior:
                with self.subTest(course=own_id, dependency=f"{module}.{num}"):
                    self.assertLess(int(module) * 100 + int(num), own_id)


if __name__ == "__main__":
    unittest.main()
