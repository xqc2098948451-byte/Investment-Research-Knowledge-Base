"""Check all Markdown local destinations and anchors, reusing the finance parser."""
from pathlib import Path
import os
import sys
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "learning" / "finance" / "scripts"))
from validate_repo import markdown_links, heading_anchors, SKIP_DIRS

def validate(root):
    root = Path(root).resolve()
    paths = [p for p in root.rglob("*") if not any(part in SKIP_DIRS for part in p.relative_to(root).parts)]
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

def main():
    count, links, errors = validate(ROOT)
    for error in errors:
        print("ERROR:", error)
    print(f"Markdown files={count}; internal links={links}; errors={len(errors)}")
    print("Offline structural validation only; external facts, URLs and full Markdown rendering are not tested.")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
