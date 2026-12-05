"""Check Markdown links and anchors and report advisory style warnings."""
from pathlib import Path
import os
import re
import sys
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "learning" / "finance" / "scripts"))
from validate_repo import markdown_links, heading_anchors, SKIP_DIRS, without_code

STYLE_LINE_LIMIT = 600
STYLE_OPENING_LINES = 15
STYLE_MARKER_THRESHOLD = 3
DEFENSIVE_MARKERS = re.compile(r"不是|并非|不等于|不意味着|不代表|不构成|不能|不应|不要|而非")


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
            if parts.scheme in {"http", "https", "mailto", "tel", "data"} or dest.startswith("//"):
                continue
            decoded = unquote(parts.path)
            links += 1
            if parts.scheme or decoded.startswith(("/", "\\")):
                errors.append(f"{location}: nonrelative link {dest}")
                continue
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
    """Flag long research/reading files and dense opening negation for review."""
    root = Path(root).resolve()
    warnings = []
    for path in sorted(repository_paths(root)):
        if not path.is_file() or path.suffix.lower() != ".md":
            continue
        relative = path.relative_to(root)
        lines = path.read_text(encoding="utf-8-sig").splitlines()
        if relative.parts[0] in {"research", "reading"} and len(lines) > STYLE_LINE_LIMIT:
            warnings.append(f"{relative.as_posix()}: {len(lines)} lines (over {STYLE_LINE_LIMIT})")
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
    for warning in style_warnings(ROOT):
        print("WARNING:", warning)
    print(f"Markdown files={count}; internal links={links}; errors={len(errors)}")
    print("Offline structural validation only; external facts, URLs and full Markdown rendering are not tested.")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
