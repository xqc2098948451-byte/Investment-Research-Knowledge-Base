#!/usr/bin/env python3
"""Offline keyword lookup for the project's course-linked practice knowledge base.

Examples:
  python scripts/search_knowledge.py "突破前高后收回"
  python scripts/search_knowledge.py "H2" --limit 5
  python scripts/search_knowledge.py "止损滑点" --json

No network, no dependency, no changes to learning progress.
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "knowledge" / "catalog.json"
ROUTES = ROOT / "knowledge" / "problem_routes.json"


def norm(value: object) -> str:
    text = unicodedata.normalize("NFKC", str(value)).casefold()
    return re.sub(r"[^\w\u4e00-\u9fff]+", "", text).replace("_", "")


def grams(text: str, n: int = 2) -> set[str]:
    text = norm(text)
    return {text[i:i+n] for i in range(len(text)-n+1)}


def affinity(query: str, phrases: list[str], summary: str = "") -> float:
    q = norm(query)
    if not q:
        return 0.0
    qgrams = grams(q)
    total = 0.0
    for phrase in phrases:
        p = norm(phrase)
        if not p:
            continue
        if q == p:
            total += 90.0
        elif len(p) > 1 and p in q:
            total += 15.0 + min(len(p), 6)
        elif len(q) > 1 and q in p:
            total += 10.0 + min(len(q), 6)
        if len(q) >= 2 and len(p) >= 2:
            common = len(qgrams & grams(p))
            if common:
                total += 2.0 * common / max(1, len(grams(p)))
    summary_terms = grams(summary)
    if qgrams and summary_terms:
        total += 2.0 * len(qgrams & summary_terms) / max(1, len(qgrams))
    return total


def lookup(query: str, limit: int = 5) -> dict:
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    routes = json.loads(ROUTES.read_text(encoding="utf-8"))
    points = []
    for c in catalog["entries"]:
        phrases = [c["id"], c["title"], *c["aliases"]]
        score = affinity(query, phrases, c.get("summary", ""))
        if score > 1.5:
            points.append({"score": round(score, 2), "id": c["id"],
                           "title": c["title"], "path": c["path"], "status": c["status"]})
    points.sort(key=lambda x: (-x["score"], x["id"]))
    scenarios = []
    for r in routes["routes"]:
        score = affinity(query, [r["problem"], *r["keywords"]], r["first_check"])
        if score > 1.5:
            scenarios.append({"score": round(score, 2), "id": r["id"],
                              "problem": r["problem"], "guide": r["guide"],
                              "first_check": r["first_check"], "concept_ids": r["concept_ids"],
                              "case_paths": r.get("case_paths", [])})
    scenarios.sort(key=lambda x: (-x["score"], x["id"]))
    return {"query": query, "point_matches": points[:limit],
            "problem_matches": scenarios[:limit],
            "reference_status": "reference_draft; not a verified Brooks original-text claim"}


def main() -> int:
    parser = argparse.ArgumentParser(description="Search practice problems and 74 reference cards.")
    parser.add_argument("query", help="Chinese/English question, alias, or point ID")
    parser.add_argument("--limit", type=int, default=5, help="Max matches in each group (default 5)")
    parser.add_argument("--json", action="store_true", help="Machine-readable results")
    args = parser.parse_args()
    if args.limit < 1 or args.limit > 50:
        parser.error("--limit must be between 1 and 50")
    result = lookup(args.query, args.limit)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    print(f"查询：{args.query}")
    print("\n[实践问题 / 排错指南]")
    for row in result["problem_matches"]:
        print(f"- {row['problem']} ({row['id']})")
        print(f"  {row['guide']} | 首查：{row['first_check']}")
        for case_path in row["case_paths"]:
            print(f"  公开复盘：{case_path}（review；非盲测）")
    if not result["problem_matches"]:
        print("  未命中现有问题路由；可从 knowledge/PROBLEM_INDEX.md 检查。")
    print("\n[相关知识点]")
    for row in result["point_matches"]:
        print(f"- {row['id']} {row['title']}: {row['path']}")
    if not result["point_matches"]:
        print("  未直接命中术语。可先查 knowledge/GLOSSARY.md 或向GPT描述时点与困惑。")
    print("\n提示：查询结果不是盲测成绩；参考卡尚未逐点核对原著。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
