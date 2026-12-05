import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from tools.validation import repository
from tools.validation.repository import validate

class RepositoryTests(unittest.TestCase):
    def test_links_and_anchors(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/"sub").mkdir()
            (root/"sub"/"中文 文档.md").write_text("# 标题 A\n",encoding="utf-8")
            (root/"README.md").write_text("[ok](sub/中文%20文档.md#标题-a)\n[bad](sub/中文%20文档.md#missing)\n[missing](absent.md)\n",encoding="utf-8")
            n,links,errors=validate(root)
            self.assertEqual((n,links,len(errors)),(2,3,2))
    def test_code_and_escape(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/"README.md").write_text("~~~\n[x](fake.md)\n~~~\n[x](../escape.md)\n",encoding="utf-8")
            n,links,errors=validate(root)
            self.assertEqual((n,links,len(errors)),(1,1,1))

    def test_style_warnings_line_limit_and_scope(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for relative_path, length in (
                ("research/nested/long.md", 601),
                ("reading/limit.md", 600),
                ("system/long.md", 601),
                ("research/__pycache__/ignored.md", 601),
            ):
                path = root / relative_path
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("正文\n" * length, encoding="utf-8")

            warnings = repository.style_warnings(root)

            self.assertEqual(len(warnings), 1)
            self.assertIn("research/nested/long.md", warnings[0])
            self.assertIn("601", warnings[0])

    def test_style_warnings_opening_marker_threshold(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            opening = "不是定论，也不等于预测。\n" + "\n" * 13
            (root / "README.md").write_text(opening + "这不意味着……", encoding="utf-8")
            (root / "later.md").write_text(opening + "\n这不意味着……", encoding="utf-8")
            (root / "conditions.md").write_text("尚未实施。需求不足。未来不确定。", encoding="utf-8")
            (root / "examples.md").write_text(
                "```text\n不是、并非、不等于\n```\n`不是、并非、不等于`\n",
                encoding="utf-8",
            )

            warnings = repository.style_warnings(root)

            self.assertEqual(len(warnings), 1)
            self.assertIn("README.md", warnings[0])

    def test_cli_prints_style_warning_without_failing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("不是、并非、不等于\n", encoding="utf-8")
            output = StringIO()
            with patch.object(repository, "ROOT", root), redirect_stdout(output):
                result = repository.main()

            self.assertEqual(result, 0)
            self.assertIn("WARNING: README.md", output.getvalue())
            self.assertIn("errors=0", output.getvalue())
