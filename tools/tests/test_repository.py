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

    def test_same_repository_github_links(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            framework = root / "framework"
            framework.mkdir()
            (framework / "methods.md").write_text("# 研究方法\n", encoding="utf-8")
            github = "https://github.com" + repository.GITHUB_REPOSITORY_PATH
            (root / "README.md").write_text(
                f"[valid]({github}blob/main/framework/methods.md#研究方法)\n"
                f"[bad anchor]({github}blob/main/framework/methods.md#missing)\n"
                f"[bad path]({github}tree/main/missing)\n"
                f"[historical]({github}blob/other/framework/old.md#historical)\n"
                "[external](https://github.com/someone/another-repo/blob/main/old.md)\n",
                encoding="utf-8",
            )

            count, links, errors = validate(root)

            self.assertEqual((count, links), (2, 3))
            self.assertEqual(len(errors), 2)
            self.assertIn("missing Markdown anchor", errors[0])
            self.assertIn("missing or case-mismatched path", errors[1])

    def test_long_documents_do_not_trigger_style_warnings(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for relative_path in (
                "framework/long.md",
                "topics/nested/long.md",
                "sources/reading/long.md",
            ):
                path = root / relative_path
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("正文\n" * 1200, encoding="utf-8")

            warnings = repository.style_warnings(root)

            self.assertEqual(warnings, [])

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
