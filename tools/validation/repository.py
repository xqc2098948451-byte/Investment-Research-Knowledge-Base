"""Check Markdown links and anchors and report advisory style warnings."""

from collections import Counter
from pathlib import Path
import os
import re
import unicodedata
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[2]
SKIP_DIRS = {'.git', '.task', '.superpowers', '__pycache__', '.venv', 'venv'}

STYLE_OPENING_LINES = 15
STYLE_MARKER_THRESHOLD = 3
DEFENSIVE_MARKERS = re.compile(r"不是|并非|不等于|不意味着|不代表|不构成|不能|不应|不要|而非")
GITHUB_REPOSITORY_PATH = "/xqc2098948451-byte/Investment-Research-Knowledge-Base/"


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


def repository_paths(root):
    return (
        path for path in root.rglob("*")
        if SKIP_DIRS.isdisjoint(path.relative_to(root).parts)
    )


def validate(root):
    root = Path(root).resolve()
    paths = list(repository_paths(root))
    canonical = {p.relative_to(root).as_posix() for p in paths}
    documents = {p: p.read_text(encoding="utf-8-sig") for p in paths if p.is_file() and p.suffix.lower() == ".md"}
    anchors = {p: heading_anchors(content) for p, content in documents.items()}
    errors = []
    links = 0
    for p, content in documents.items():
        for label, dest in markdown_links(content):
            location = p.relative_to(root).as_posix()
            if dest is None:
                errors.append(f"{location}: unresolved link [{label}]")
                continue
            try:
                parts = urlsplit(dest)
            except ValueError:
                errors.append(f"{location}: invalid link {dest}")
                continue
            same_repository = False
            if parts.hostname == "github.com" and parts.path.lower().startswith(GITHUB_REPOSITORY_PATH.lower()):
                view, _, ref_and_path = parts.path[len(GITHUB_REPOSITORY_PATH):].partition("/")
                ref, _, github_path = ref_and_path.partition("/")
                same_repository = view in {"blob", "tree"} and ref == "main"
            if not same_repository and (
                parts.scheme in {"http", "https", "mailto", "tel", "data"} or dest.startswith("//")
            ):
                continue
            decoded = unquote(github_path if same_repository else parts.path)
            links += 1
            if (parts.scheme and not same_repository) or decoded.startswith(("/", "\\")):
                errors.append(f"{location}: nonrelative link {dest}")
                continue
            if same_repository:
                target = Path(os.path.abspath(root / decoded))
            else:
                target = Path(os.path.abspath(p.parent / decoded)) if decoded else p
            resolved = target.resolve()
            if not target.is_relative_to(root) or not resolved.is_relative_to(root):
                errors.append(f"{location}: link outside repository {dest}")
                continue
            if target != root and target.relative_to(root).as_posix() not in canonical:
                errors.append(f"{location}: missing or case-mismatched path {dest}")
                continue
            if parts.fragment and target in anchors and unquote(parts.fragment) not in anchors[target]:
                errors.append(f"{location}: missing Markdown anchor {dest}")
    return len(documents), links, errors


def style_warnings(root):
    """Flag dense opening negation for review."""
    root = Path(root).resolve()
    warnings = []
    for path in sorted(repository_paths(root)):
        if not path.is_file() or path.suffix.lower() != ".md":
            continue
        relative = path.relative_to(root)
        lines = path.read_text(encoding="utf-8-sig").splitlines()
        opening = without_code("\n".join(lines[:STYLE_OPENING_LINES]))
        marker_count = len(DEFENSIVE_MARKERS.findall(opening))
        if marker_count >= STYLE_MARKER_THRESHOLD:
            warnings.append(
                f"{relative.as_posix()}: {marker_count} defensive negation markers "
                f"in the first {STYLE_OPENING_LINES} lines"
            )
    return warnings


def main():
    count, links, errors = validate(ROOT)
    for error in errors:
        print("ERROR:", error)
    warnings = style_warnings(ROOT)
    for warning in warnings:
        print("WARNING:", warning)
    print(f"Markdown files={count}; internal links={links}; errors={len(errors)}; warnings={len(warnings)}")
    print("Offline structural validation only; external facts, URLs and full Markdown rendering are not tested.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
