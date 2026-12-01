"""Black-box regression tests with synthetic repositories; no network access."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'validate_repo.py'
LEVELS = ('01-基础知识-L1', '02-分析方法-L2', '03-综合应用-L3')
MODULES = ('M01-经济金融基础', 'M02-个人财务管理', 'M03-财务安全与保障',
           'M04-金融市场与工具', 'M05-投资收益风险与配置', 'M06-长期投资策略',
           'M07-投资成本税务与行为', 'M08-生命周期与退休')
COUNTS = (5, 4, 5, 6, 4, 4, 4, 4)
HEADINGS = ('一、课程定位', '二、学习目标', '三、前置知识', '四、核心概念',
            '五、基本原理与运行机制', '六、公式与计算', '七、个人理财与长期投资应用',
            '八、常见误区', '九、练习与思考', '十、掌握标准', '十一、知识衔接')


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='finance-validator-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.courses = {}
        status = ['# 状态', '', '| ID | 层级 | 模块 | 文件链接 | 框架状态 | 来源状态 | 最近复核 |',
                  '| --- | --- | --- | --- | --- | --- | --- |']
        progress = ['# 进度', '']
        mapping = ['# 映射', '', '| 课程ID | 核心知识主题 | 推荐来源ID | 用途 | 核验状态 |',
                   '| --- | --- | --- | --- | --- |']
        dependency = ['# 依赖', '', '| 课程 | 直接前置课程 |', '| --- | --- |']
        for m, (module, count) in enumerate(zip(MODULES, COUNTS), 1):
            for n in range(1, count + 1):
                number = f'{m}.{n}'
                path = f'{LEVELS[0]}/{module}/{number}-合成课程.md'
                self.courses[number] = path
                body = f'# {number}：合成课程\n\n' + '\n\n'.join(
                    f'## {heading}\n\n本课为测试用的合成框架，无前置课程。' for heading in HEADINGS)
                self.write(path, body)
                status.append(f'| {number} | L1 | M{m:02} | [课程]({path}) | 大纲已建立 | 已关联参考入口 | — |')
                progress.append(f'- [ ] [{number} 合成课程]({path}) — 未开始')
                mapping.append(f'| {number} | 合成主题 | R01 | 测试入口 | 待逐条核验 |')
                dependency.append(f'| [{number} 合成课程](../{path}) | 无金融前置课程 |')
            for level, name in ((2, '教学规划'), (3, '实践专题')):
                path = f'{LEVELS[level-1]}/{module}/{name}.md'
                self.write(path, f'# 合成{name}\n\n这是测试用模块框架。')
                status.append(f'| L{level}-M{m:02} | L{level} | M{m:02} | [框架]({path}) | 大纲已建立 | 已关联参考入口 | — |')
        self.write('CONTENT_STATUS.md', '\n'.join(status))
        self.write('PROGRESS.md', '\n'.join(progress))
        self.write('07-参考资料/知识点来源映射.md', '\n'.join(mapping))
        self.write('07-参考资料/参考资源.md', '# 来源\n\n| 来源ID | 机构或作者 | 资料名称 | 原始URL | 资料类型 | 适用金融模块 | 国家或地区 | 发布日期或版本 | 最近实际核验日期 | 核验状态 | 使用限制 |\n| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |\n| R01 | 合成机构 | 测试资料 | https://example.invalid/ | 合成资料 | M01—M08 | 不适用 | 未核验 | — | 未核验 | 仅为测试，不是真实参考来源 |')
        self.write('00-学习指南/知识依赖关系.md', '\n'.join(dependency))
        self.write('README.md', '# 测试仓库\n\n只有大纲，不含完整教材。')

    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text.rstrip() + '\n', encoding='utf-8')

    def replace(self, path, old, new):
        target = self.root / path
        text = target.read_text(encoding='utf-8')
        self.assertIn(old, text)
        self.write(path, text.replace(old, new))

    def run_validator(self):
        return subprocess.run([sys.executable, str(SCRIPT), '--root', str(self.root)],
                              capture_output=True, text=True, encoding='utf-8')

    def assert_error(self, code):
        result = self.run_validator()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(f'[ERROR] {code}', result.stdout)

    def test_outline_only_repository_passes_without_writing_any_files(self):
        before = {str(p.relative_to(self.root)): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('[PASS]', result.stdout)
        self.assertNotIn('[WARNING]', result.stdout)
        self.assertEqual(before, {str(p.relative_to(self.root)): p.read_bytes() for p in self.root.rglob('*') if p.is_file()})

    def test_missing_layer_fails(self):
        (self.root / LEVELS[1]).rename(self.root / 'wrong-layer')
        self.assert_error('LAYERS')

    def test_missing_module_fails(self):
        (self.root / LEVELS[2] / MODULES[0]).rename(self.root / LEVELS[2] / 'wrong-module')
        self.assert_error('MODULES')

    def test_missing_course_fails(self):
        (self.root / self.courses['1.1']).unlink()
        self.assert_error('L1_IDS')

    def test_duplicate_number_is_rejected_even_when_count_is_36(self):
        target = self.root / self.courses['1.2']
        target.rename(target.with_name('1.1-重复编号.md'))
        self.assert_error('L1_IDS')

    def test_course_moved_to_wrong_module_fails(self):
        target = self.root / self.courses['1.1']
        target.rename(self.root / LEVELS[0] / MODULES[1] / target.name)
        self.assert_error('L1_COUNTS')

    def test_missing_l2_plan_fails(self):
        (self.root / LEVELS[1] / MODULES[0] / '教学规划.md').unlink()
        self.assert_error('L2_PLANS')

    def test_extra_l3_project_fails(self):
        self.write(f'{LEVELS[2]}/{MODULES[0]}/嵌套/实践专题.md', '# 额外专题')
        self.assert_error('L3_PROJECTS')

    def test_missing_or_duplicated_standard_heading_fails(self):
        self.replace(self.courses['1.1'], '## 十、掌握标准', '## 九、练习与思考')
        self.assert_error('L1_SECTIONS')

    def test_course_title_id_mismatch_fails(self):
        self.replace(self.courses['1.1'], '# 1.1：', '# 1.2：')
        self.assert_error('L1_IDS')

    def test_broken_relative_link_fails(self):
        self.write('README.md', '# 入口\n\n[缺失文件](missing.md)')
        self.assert_error('LINKS')

    def test_reference_link_target_is_validated(self):
        self.write('README.md', '# 入口\n\n[资料][ref]\n\n[ref]: missing.md')
        self.assert_error('LINKS')

    def test_undefined_explicit_reference_fails(self):
        self.write('README.md', '# 入口\n\n[资料][undefined]')
        self.assert_error('LINKS')

    def test_inline_and_fenced_code_links_are_ignored(self):
        self.write('README.md', '# 入口\n\n`[示例](missing.md)`\n\n```markdown\n[示例](also-missing.md)\n```')
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_encoded_spaces_parentheses_and_heading_links_pass(self):
        self.write('资料/有 空格(示例).md', '# 中文标题\n\n正文。')
        self.write('README.md', '# 入口\n\n[资料](资料/有%20空格(示例).md#中文标题)\n\n[另一个入口][ref]\n\n[ref]: <资料/有 空格(示例).md>')
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_invalid_heading_anchor_fails(self):
        self.write('README.md', '# 入口\n\n[进度](PROGRESS.md#missing-anchor)')
        self.assert_error('LINKS')

    def test_link_cannot_escape_repository(self):
        self.write('README.md', '# 入口\n\n[外部文件](../outside.md)')
        self.assert_error('LINKS')

    def test_case_mismatch_is_rejected_on_all_platforms(self):
        self.write('README.md', '# 入口\n\n[进度](progress.md)')
        self.assert_error('LINKS')

    def test_unknown_source_id_fails(self):
        self.replace('07-参考资料/知识点来源映射.md', '| 1.1 | 合成主题 | R01 |', '| 1.1 | 合成主题 | R99 |')
        self.assert_error('SOURCE_MAP')

    def test_duplicate_source_id_fails(self):
        path = '07-参考资料/参考资源.md'
        text = (self.root / path).read_text(encoding='utf-8')
        self.write(path, text + text.splitlines()[-1] + '\n')
        self.assert_error('SOURCES')

    def test_missing_mapping_row_fails(self):
        self.replace('07-参考资料/知识点来源映射.md', '| 1.1 | 合成主题 | R01 | 测试入口 | 待逐条核验 |', '')
        self.assert_error('SOURCE_MAP')

    def test_missing_reliable_source_is_warning_not_error(self):
        self.replace('07-参考资料/知识点来源映射.md', '| 1.1 | 合成主题 | R01 | 测试入口 | 待逐条核验 |', '| 1.1 | 合成主题 | 待补充 | 无可靠入口 | 待补充 |')
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn('[WARNING] SOURCE_GAPS', result.stdout)

    def test_unknown_content_status_id_fails(self):
        self.replace('CONTENT_STATUS.md', '| 1.1 | L1 |', '| 1.99 | L1 |')
        self.assert_error('CONTENT_STATUS')

    def test_status_row_must_link_to_matching_course(self):
        self.replace('CONTENT_STATUS.md', f'[课程]({self.courses["1.1"]})', f'[课程]({self.courses["1.2"]})')
        self.assert_error('CONTENT_STATUS')

    def test_missing_l2_status_row_fails(self):
        self.replace('CONTENT_STATUS.md', '| L2-M01 |', '| L2-M99 |')
        self.assert_error('CONTENT_STATUS')

    def test_progress_missing_or_duplicate_course_fails(self):
        self.replace('PROGRESS.md', '[1.2 合成课程]', '[1.1 合成课程]')
        self.assert_error('PROGRESS')

    def test_all_learning_states_are_accepted_without_content_changes(self):
        for state in ('未开始', '学习中', '已完成', '需要复习'):
            with self.subTest(state=state):
                self.write('PROGRESS.md', '# 进度\n\n' + '\n'.join(
                    f'- [{"x" if state == "已完成" else " "}] [{n} 合成课程]({path}) — {state}'
                    for n,path in self.courses.items()))
                result = self.run_validator()
                self.assertEqual(result.returncode, 0, result.stdout)

    def test_dependency_cycle_is_error(self):
        for number, other in (('1.1', '1.2'), ('1.2', '1.1')):
            other_file = Path(self.courses[other]).name
            self.replace(self.courses[number], '## 三、前置知识\n\n本课为测试用的合成框架，无前置课程。', f'## 三、前置知识\n\n- [{other} 合成课程]({other_file})')
            path = self.courses[number]
            self.replace('00-学习指南/知识依赖关系.md', f'| [{number} 合成课程](../{path}) | 无金融前置课程 |', f'| [{number} 合成课程](../{path}) | [{other} 合成课程](../{self.courses[other]}) |')
        self.assert_error('DEPENDENCIES')

    def test_dependency_index_must_match_course_prerequisites(self):
        self.replace('00-学习指南/知识依赖关系.md', '| 无金融前置课程 |', f'| [1.2 合成课程](../{self.courses["1.2"]}) |')
        self.assert_error('DEPENDENCIES')

    def test_dependency_label_cannot_hide_actual_self_cycle(self):
        filename = Path(self.courses['1.1']).name
        self.replace(self.courses['1.1'], '## 三、前置知识\n\n本课为测试用的合成框架，无前置课程。', f'## 三、前置知识\n\n- [1.2 合成课程]({filename})')
        self.replace('00-学习指南/知识依赖关系.md', f'| [1.1 合成课程](../{self.courses["1.1"]}) | 无金融前置课程 |', f'| [1.1 合成课程](../{self.courses["1.1"]}) | [1.2 合成课程](../{self.courses["1.1"]}) |')
        self.assert_error('DEPENDENCIES')

    def test_dependency_index_course_label_must_match_target(self):
        self.replace('00-学习指南/知识依赖关系.md', f'[1.1 合成课程](../{self.courses["1.1"]})', f'[1.1 合成课程](../{self.courses["1.2"]})')
        self.assert_error('DEPENDENCIES')

    def test_dependency_index_prerequisite_label_must_match_target(self):
        filename = Path(self.courses['1.1']).name
        self.replace(self.courses['1.2'], '## 三、前置知识\n\n本课为测试用的合成框架，无前置课程。', f'## 三、前置知识\n\n- [1.1 合成课程]({filename})')
        self.replace('00-学习指南/知识依赖关系.md', f'| [1.2 合成课程](../{self.courses["1.2"]}) | 无金融前置课程 |', f'| [1.2 合成课程](../{self.courses["1.2"]}) | [1.1 合成课程](../{self.courses["1.2"]}) |')
        self.assert_error('DEPENDENCIES')

    def test_progress_label_must_match_actual_target(self):
        self.replace('PROGRESS.md', f'[1.1 合成课程]({self.courses["1.1"]})', f'[1.1 合成课程]({self.courses["1.2"]})')
        self.assert_error('PROGRESS')

    def test_source_column_requires_registered_ids_or_explicit_gap(self):
        path = '07-参考资料/知识点来源映射.md'
        original = (self.root / path).read_text(encoding='utf-8')
        for bad in ('', 'TBD', 'RX01', 'R01 其他垃圾'):
            with self.subTest(source=bad):
                self.write(path, original.replace('| 1.1 | 合成主题 | R01 |', f'| 1.1 | 合成主题 | {bad} |'))
                self.assert_error('SOURCE_MAP')


if __name__ == '__main__':
    unittest.main()
