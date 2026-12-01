#!/usr/bin/env python3
"""Read-only, offline validation of the Markdown knowledge framework (stdlib only)."""

import argparse
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
import os
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit


LEVELS = ('01-基础知识-L1', '02-分析方法-L2', '03-综合应用-L3')
MODULES = ('M01-经济金融基础', 'M02-个人财务管理', 'M03-财务安全与保障',
           'M04-金融市场与工具', 'M05-投资收益风险与配置', 'M06-长期投资策略',
           'M07-投资成本税务与行为', 'M08-生命周期与退休')
COUNTS = (5, 4, 5, 6, 4, 4, 4, 4)
HEADINGS = ('一、课程定位', '二、学习目标', '三、前置知识', '四、核心概念',
            '五、基本原理与运行机制', '六、公式与计算', '七、个人理财与长期投资应用',
            '八、常见误区', '九、练习与思考', '十、掌握标准', '十一、知识衔接')
FRAMEWORK_STATES = {'未建立', '大纲已建立', '结构已核验', '待调整'}
SOURCE_STATES = {'未关联', '已关联参考入口', '具体来源已核验', '待重新核验'}
SKIP_DIRS = {'.git', '.task', '.superpowers', '__pycache__', '.venv', 'venv'}
COURSE_ID = re.compile(r'^\d+\.\d+$')


@dataclass(frozen=True)
class Finding:
    severity: str
    code: str
    message: str


class Report:
    def __init__(self):
        self.findings = []

    def require(self, condition, code, message):
        if not condition:
            self.findings.append(Finding('ERROR', code, message))

    def passed(self, code, message):
        if not any(f.code == code and f.severity == 'ERROR' for f in self.findings):
            self.findings.append(Finding('PASS', code, message))

    def warning(self, code, message):
        self.findings.append(Finding('WARNING', code, message))


def without_code(text):
    """Ignore fenced/indented code and inline code when examining prose links."""
    lines = []
    fence = None
    for line in text.splitlines():
        marker = re.match(r'^\s{0,3}(`{3,}|~{3,})', line)
        if fence:
            if re.match(r'^\s{0,3}' + re.escape(fence[0]) + '{' + str(len(fence)) + r',}\s*$', line):
                fence = None
            lines.append('')
        elif marker:
            fence = marker.group(1)
            lines.append('')
        elif line.startswith('    ') or line.startswith('\t'):
            lines.append('')
        else:
            lines.append(line)
    return re.sub(r'(`+)(.*?)\1', '', '\n'.join(lines), flags=re.S)


def markdown_links(text):
    """Yield (label, destination); None marks an unresolved explicit reference.

    Supports repository conventions: inline links, images, balanced parentheses,
    angle destinations, and full/collapsed/defined shortcut reference links.
    This is a link scanner, not a complete CommonMark renderer.
    """
    text = without_code(text)
    references = {}
    def key(value):
        return ' '.join(value.split()).casefold()
    definition = re.compile(r'^\s{0,3}\[([^\]]+)\]:\s*(<[^>]+>|\S+).*$', re.M)
    for match in definition.finditer(text):
        references[key(match[1])] = match[2].strip('<>')
    text = definition.sub('', text)
    pattern = re.compile(r'!?\[([^\]\n]+)\]')
    position = 0
    while match := pattern.search(text, position):
        label = match[1]
        end = match.end()
        if end < len(text) and text[end] == '(':
            depth, cursor, angle = 1, end + 1, False
            start = cursor
            while cursor < len(text) and depth:
                char = text[cursor]
                if char == '\\':
                    cursor += 2
                    continue
                if char == '<':
                    angle = True
                elif char == '>':
                    angle = False
                elif not angle and char == '(':
                    depth += 1
                elif not angle and char == ')':
                    depth -= 1
                cursor += 1
            if depth:
                yield label, None
            else:
                target = text[start:cursor-1].strip()
                if target.startswith('<') and '>' in target:
                    target = target[1:target.index('>')]
                else:
                    target = re.split(r'\s+[\"\']', target, maxsplit=1)[0]
                yield label, re.sub(r'\\([()\[\] ])', r'\1', target)
            position = cursor
        elif end < len(text) and text[end] == '[':
            close = text.find(']', end + 1)
            if close >= 0:
                ref = text[end+1:close] or label
                yield label, references.get(key(ref))
                position = close + 1
            else:
                position = end
        else:
            if key(label) in references:
                yield label, references[key(label)]
            position = end


def table_rows(text, headers, report, code, path):
    def cells(line):
        return [x.strip().replace(r'\|', '|') for x in re.split(r'(?<!\\)\|', line.strip().strip('|'))]
    lines = without_code(text).splitlines()
    for i, line in enumerate(lines[:-1]):
        if not line.startswith('|'):
            continue
        names = cells(line)
        if not set(headers).issubset(names):
            continue
        if not all(re.fullmatch(r':?-{3,}:?', x) for x in cells(lines[i+1])):
            continue
        result = []
        for row in lines[i+2:]:
            if not row.startswith('|'):
                break
            values = cells(row)
            report.require(len(values) == len(names), code, f'{path}: 表格列数不一致')
            if len(values) == len(names):
                result.append(dict(zip(names, values)))
        return result
    report.require(False, code, f'{path}: 缺少表头 {"、".join(headers)}')
    return []


def section(text, heading):
    match = re.search(r'^## ' + re.escape(heading) + r'\s*\n(.*?)(?=^## |\Z)', text, flags=re.M | re.S)
    return match[1] if match else ''


def heading_anchors(text):
    anchors, counts = set(), Counter()
    for heading in re.findall(r'^#{1,6}\s+(.+?)\s*#*\s*$', without_code(text), re.M):
        base = ''.join(c for c in heading.lower() if c in '_-' or unicodedata.category(c)[0] not in 'PS')
        base = re.sub(r'\s', '-', base)
        index = counts[base]
        anchors.add(base + (f'-{index}' if index else ''))
        counts[base] += 1
    anchors.update(re.findall(r'(?:id|name)=[\"\']([^\"\']+)', text))
    return anchors


def validate(root):
    """Return findings without network requests or modifications to any file."""
    root = Path(root).resolve()
    report = Report()
    if not root.is_dir():
        return [Finding('ERROR', 'ROOT', f'仓库目录不存在：{root}')]
    texts = {}
    for path in sorted(root.rglob('*.md')):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        try:
            texts[path] = path.read_text(encoding='utf-8-sig')
        except (OSError, UnicodeError) as error:
            report.require(False, 'FILES', f'{path.relative_to(root)}: 无法按 UTF-8 读取：{error}')

    def document(relative, code):
        path = root / relative
        report.require(path in texts, code, f'缺少可读取文档：{relative}')
        return texts.get(path, '')

    for level in LEVELS:
        path = root / level
        report.require(path.is_dir(), 'LAYERS', f'缺少层级 {level}')
        actual = {p.name for p in path.iterdir() if p.is_dir()} if path.is_dir() else set()
        report.require(actual == set(MODULES), 'MODULES', f'{level}: 八模块不匹配，缺少 {sorted(set(MODULES)-actual)}，多出 {sorted(actual-set(MODULES))}')
    report.passed('LAYERS', 'L1、L2、L3 三个层级存在')
    report.passed('MODULES', '三个层级各有 M01—M08，共 24 个模块目录')

    courses = []
    for path, text in texts.items():
        relative = path.relative_to(root)
        if relative.parts[0] != LEVELS[0] or path.name == 'README.md':
            continue
        match = re.fullmatch(r'(\d+\.\d+)-(.+)\.md', path.name)
        report.require(bool(match), 'L1_IDS', f'L1 文件编号格式错误：{relative}')
        if not match:
            continue
        number, name = match.groups()
        courses.append((number, path))
        report.require(text.splitlines()[0] == f'# {number}：{name}' if text.splitlines() else False,
                       'L1_IDS', f'{relative}: 文件名与一级标题的编号或名称不一致')
        report.require(re.findall(r'^## (.+)$', text, re.M) == list(HEADINGS),
                       'L1_SECTIONS', f'{relative}: 11 个标准章节缺失、重复或顺序错误')
    expected = {f'{m}.{n}' for m, count in enumerate(COUNTS, 1) for n in range(1, count+1)}
    ids = Counter(n for n, _ in courses)
    report.require(ids == Counter(expected), 'L1_IDS', f'L1 编号必须恰为 36 课；缺少 {sorted(expected-set(ids))}，额外或重复 {sorted(n for n in ids if n not in expected or ids[n] != 1)}')
    for m, (module, count) in enumerate(zip(MODULES, COUNTS), 1):
        members = [(n,p) for n,p in courses if p.parent == root / LEVELS[0] / module]
        report.require(len(members) == count and all(n.startswith(f'{m}.') for n,_ in members),
                       'L1_COUNTS', f'{module}: 应有 {count} 课且编号与模块一致，实际 {len(members)} 课')
    report.passed('L1_IDS', 'L1 恰好 36 个唯一编号，标题与文件名一致')
    report.passed('L1_COUNTS', '各模块课程数为 5、4、5、6、4、4、4、4')
    report.passed('L1_SECTIONS', '36 课均保留规定的 11 个标准章节')
    course_paths = dict(courses)
    course_by_path = {p.resolve(): number for number, p in courses}

    def course_references(text, path, code):
        """Use actual targets for IDs and detect misleading numbered labels."""
        numbers = []
        for label, destination in markdown_links(text):
            label_match = re.match(r'^(\d+\.\d+)(?:\s|$)', label)
            label_id = label_match[1] if label_match else None
            actual_id = None
            if destination is not None:
                parts = urlsplit(destination)
                if not parts.scheme and not parts.netloc:
                    target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
                    actual_id = course_by_path.get(target)
            if label_id:
                report.require(label_id == actual_id, code,
                               f'{path.relative_to(root)}: 标签 {label_id} 与实际课程目标 {actual_id or "非课程文件"} 不一致')
            if actual_id:
                numbers.append(actual_id)
        return numbers

    expected_status = {n: ('L1', f'M{int(n.split(".")[0]):02}', p) for n,p in courses}
    for level, filename, code in ((2, '教学规划.md', 'L2_PLANS'), (3, '实践专题.md', 'L3_PROJECTS')):
        actual = {p for p in texts if p.name == filename and p.is_relative_to(root / LEVELS[level-1])}
        planned = {root / LEVELS[level-1] / module / filename for module in MODULES}
        report.require(actual == planned, code, f'L{level} 应有且仅有 8 份 {filename}，位置须与模块一致')
        for m, module in enumerate(MODULES, 1):
            expected_status[f'L{level}-M{m:02}'] = (f'L{level}', f'M{m:02}', root / LEVELS[level-1] / module / filename)
        report.passed(code, f'L{level} 的 8 份模块文件完整')

    # Compare actual spellings as well as existence: Windows must catch Linux case errors.
    canonical = {p.relative_to(root).as_posix() for p in root.rglob('*')
                 if not any(part in SKIP_DIRS for part in p.relative_to(root).parts)}
    link_count = 0
    for path, text in texts.items():
        for label, destination in markdown_links(text):
            location = path.relative_to(root).as_posix()
            if destination is None:
                report.require(False, 'LINKS', f'{location}: 未解析或未闭合的链接 [{label}]')
                continue
            try:
                parts = urlsplit(destination)
            except ValueError:
                report.require(False, 'LINKS', f'{location}: 链接格式错误 {destination}')
                continue
            if parts.scheme in {'http', 'https', 'mailto', 'tel', 'data'} or destination.startswith('//'):
                continue  # Explicitly no verification of external content or availability.
            decoded = unquote(parts.path)
            if parts.scheme or decoded.startswith(('/', '\\')):
                report.require(False, 'LINKS', f'{location}: 内部链接须为相对路径 {destination}')
                continue
            written_target = Path(os.path.abspath(path.parent / decoded)) if decoded else path
            target = written_target.resolve()
            link_count += 1
            if not target.is_relative_to(root):
                report.require(False, 'LINKS', f'{location}: 链接超出仓库 {destination}')
                continue
            relative = written_target.relative_to(root).as_posix()
            report.require(target.exists() and (relative in canonical or target == root), 'LINKS',
                           f'{location}: 目标缺失或大小写不一致 {destination}')
            if parts.fragment and target in texts:
                report.require(unquote(parts.fragment) in heading_anchors(texts[target]), 'LINKS',
                               f'{location}: Markdown 锚点不存在 {destination}')
    report.passed('LINKS', f'{link_count} 处内部相对链接及适用的 Markdown 锚点检查通过')

    graph = {n: set(course_references(section(texts[p], '三、前置知识'), p, 'DEPENDENCIES')) for n,p in courses}
    for number, deps in graph.items():
        report.require(deps.issubset(course_paths), 'DEPENDENCIES', f'{number}: 引用未知前置课程 {sorted(deps-set(course_paths))}')
    index_path = '00-学习指南/知识依赖关系.md'
    rows = table_rows(document(index_path, 'DEPENDENCIES'), ['课程', '直接前置课程'], report, 'DEPENDENCIES', index_path)
    index_ids = []
    for row in rows:
        numbers = course_references(row['课程'], root / index_path, 'DEPENDENCIES')
        report.require(len(numbers) == 1, 'DEPENDENCIES', '依赖索引中的课程行需有唯一编号')
        if len(numbers) == 1:
            number = numbers[0]
            index_ids.append(number)
            report.require(set(course_references(row['直接前置课程'], root / index_path, 'DEPENDENCIES')) == graph.get(number, set()),
                           'DEPENDENCIES', f'{number}: 知识依赖索引与课程前置知识不一致')
    report.require(Counter(index_ids) == Counter(course_paths.keys()), 'DEPENDENCIES', '知识依赖索引未完整且唯一列出全部 L1 课程')
    visited, active = set(), set()
    def visit(number):
        if number in active:
            report.require(False, 'DEPENDENCIES', f'前置知识形成循环：{number}')
            return
        if number in visited:
            return
        active.add(number)
        for dependency in graph.get(number, set()):
            visit(dependency)
        active.remove(number)
        visited.add(number)
    for number in graph:
        visit(number)
    report.passed('DEPENDENCIES', '前置编号有效、无循环，课程与知识依赖索引一致')

    catalog_path = '07-参考资料/参考资源.md'
    catalog_headers = ['来源ID', '机构或作者', '资料名称', '原始URL', '资料类型', '适用金融模块', '国家或地区', '发布日期或版本', '最近实际核验日期', '核验状态', '使用限制']
    catalog = table_rows(document(catalog_path, 'SOURCES'), catalog_headers, report, 'SOURCES', catalog_path)
    sources = [row['来源ID'] for row in catalog]
    report.require(bool(sources) and all(re.fullmatch(r'R\d+', n) for n in sources) and len(set(sources)) == len(sources),
                   'SOURCES', '参考资源目录的来源 ID 必须非空、格式有效且唯一')
    report.passed('SOURCES', f'{len(sources)} 个来源 ID 与目录字段完整；未验证外部资料内容')
    mapping_path = '07-参考资料/知识点来源映射.md'
    mapping_text = document(mapping_path, 'SOURCE_MAP')
    mapping = table_rows(mapping_text, ['课程ID', '核心知识主题', '推荐来源ID', '用途', '核验状态'], report, 'SOURCE_MAP', mapping_path)
    report.require(Counter(row['课程ID'] for row in mapping) == Counter(course_paths.keys()), 'SOURCE_MAP', '来源映射须唯一覆盖全部实际 L1 课程')
    for row in mapping:
        entry = row['推荐来源ID']
        report.require(bool(re.fullmatch(r'(?:R\d+)(?:\s*[、,，;；]\s*R\d+)*|待补充', entry)),
                       'SOURCE_MAP', f'{row["课程ID"]}: 推荐来源须为来源 ID 列表或明确的「待补充」，不能留空或填无效值')
    referenced_sources = set(re.findall(r'\bR\d+\b', mapping_text))
    report.require(referenced_sources.issubset(sources), 'SOURCE_MAP', f'映射引用未知来源 ID：{sorted(referenced_sources-set(sources))}')
    gaps = [row['课程ID'] for row in mapping if '待补充' in row['推荐来源ID'] or '待补充' in row['核验状态']]
    if gaps:
        report.warning('SOURCE_GAPS', f'{len(gaps)} 课标有来源待补充：{"、".join(gaps)}；不影响结构使用，不代表其余主题已逐条核验')
    report.passed('SOURCE_MAP', '36 课映射完整，L1 及模块入口引用的来源 ID 均存在')

    status_path = 'CONTENT_STATUS.md'
    status = table_rows(document(status_path, 'CONTENT_STATUS'), ['ID', '层级', '模块', '文件链接', '框架状态', '来源状态', '最近复核'], report, 'CONTENT_STATUS', status_path)
    report.require(Counter(row['ID'] for row in status) == Counter(expected_status.keys()), 'CONTENT_STATUS', '框架状态表必须恰好覆盖 36 课、8 份 L2 规划和 8 个 L3 专题')
    for row in status:
        number = row['ID']
        report.require(row['框架状态'] in FRAMEWORK_STATES and row['来源状态'] in SOURCE_STATES,
                       'CONTENT_STATUS', f'{number}: 状态不在定义范围内')
        if number not in expected_status:
            continue
        level, module, expected_path = expected_status[number]
        targets = list(markdown_links(row['文件链接']))
        report.require(row['层级'] == level and row['模块'] == module, 'CONTENT_STATUS', f'{number}: 层级或模块错误')
        report.require(len(targets) == 1 and targets[0][1] is not None and
                       (root / unquote(urlsplit(targets[0][1]).path)).resolve() == expected_path,
                       'CONTENT_STATUS', f'{number}: 状态条目未指向对应文件')
    report.passed('CONTENT_STATUS', '52 条框架状态的 ID、层级、模块与文件对应一致；未自动改写状态')
    progress = document('PROGRESS.md', 'PROGRESS')
    progress_ids = []
    for line in progress.splitlines():
        if re.match(r'^\s*- \[[ xX]\] ', line):
            progress_ids.extend(course_references(line, root / 'PROGRESS.md', 'PROGRESS'))
    report.require(Counter(progress_ids) == Counter(course_paths.keys()), 'PROGRESS', 'PROGRESS 的任务清单编号与实际 36 课不一致或重复')
    report.passed('PROGRESS', '学习任务编号完整；未开始、学习中、已完成、需要复习均不影响结构判定')
    return report.findings


def main():
    parser = argparse.ArgumentParser(description='离线只读检查知识框架结构；不验证金融事实、外部网址内容或权威性。')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1], help='仓库根目录（默认为脚本所在仓库）')
    args = parser.parse_args()
    try:
        findings = validate(args.root)
    except (OSError, ValueError, RecursionError) as error:
        findings = [Finding('ERROR', 'INPUT', f'无法完成静态结构检查：{error}')]
    for finding in findings:
        print(f'[{finding.severity}] {finding.code}: {finding.message}')
    counts = Counter(f.severity for f in findings)
    print(f'\n结果：PASS={counts["PASS"]} WARNING={counts["WARNING"]} ERROR={counts["ERROR"]}')
    print('范围：仅结构与内部引用一致性；不评价完整教材篇幅，不核验金融事实、外部网址内容、来源权威性或实际学习成果。')
    return 1 if counts['ERROR'] else 0


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    raise SystemExit(main())
