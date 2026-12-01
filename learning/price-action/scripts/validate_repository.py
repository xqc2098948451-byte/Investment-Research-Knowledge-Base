#!/usr/bin/env python3
"""V3.1: verify curriculum, learning evidence, and repository links (stdlib only)."""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {"L1": 24, "L2": 24, "L3": 26}
REQUIRED_SCENARIOS = {
    "L1": {"directional", "overlap", "breakout_test"},
    "L2": {"trend_pullback", "range", "breakout_followthrough", "failed_breakout_or_reversal"},
    "L3": {"trend_plan", "range_or_no_trade", "failure_management", "risk_and_validation"},
}
RUBRIC_REQUIRED = {
    "L1": {"F": 3, "U": 3, "X": 3, "C": 2, "D": 2},
    "L2": {"F": 3, "C": 3, "R": 3, "U": 3, "X": 3, "D": 2},
    "L3": {k: 3 for k in ("F", "C", "R", "U", "D", "X", "E", "S")},
}
POINT_STATUS = {"not_started", "learning", "provisional", "mastered", "review_due"}
MODULE_RE = re.compile(r"^- \*\*(L[123]-\d{2})\s+[^*]+\*\*：(.+)$", re.M)
POINT_RE = re.compile(r"\b\d{2}\.\d{2}\b")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def parse_utc(value: object, context: str) -> datetime | None:
    if not isinstance(value, str):
        fail(f"{context}: missing UTC timestamp")
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        fail(f"{context}: invalid UTC timestamp")
        return None
    if parsed.tzinfo is None or parsed.utcoffset() != timedelta(0):
        fail(f"{context}: timestamp must contain UTC timezone")
        return None
    return parsed


def meets_rubric(dims: object, level: str) -> bool:
    return isinstance(dims, dict) and all(
        isinstance(dims.get(d), int) and not isinstance(dims.get(d), bool)
        and dims[d] >= required and dims[d] <= 3
        for d, required in RUBRIC_REQUIRED[level].items()
    )


curriculum = (ROOT / "CURRICULUM.md").read_text(encoding="utf-8")
modules: dict[str, set[str]] = {}
points: set[str] = set()
for mid, body in MODULE_RE.findall(curriculum):
    if mid in modules:
        fail(f"Duplicate curriculum module: {mid}")
    ids = {f"{mid}.{short.split('.', 1)[1]}" for short in POINT_RE.findall(body)}
    modules[mid] = ids
    points.update(ids)
if len(modules) != 18:
    fail(f"Expected 18 modules, got {len(modules)}")
if len(points) != 74:
    fail(f"Expected 74 point IDs, got {len(points)}")
for lv, count in EXPECTED.items():
    cards = (ROOT / "lessons" / f"{lv}_TEACHING_CARDS.md").read_text(encoding="utf-8")
    card_ids = re.findall(rf"^### ({lv}-\d{{2}}\.\d{{2}})\s", cards, re.M)
    curriculum_ids = {p for p in points if p.startswith(lv + "-")}
    if len(curriculum_ids) != count:
        fail(f"{lv}: curriculum count {len(curriculum_ids)} != {count}")
    if len(card_ids) != count or set(card_ids) != curriculum_ids:
        fail(f"{lv}: lesson card ID mismatch; found {len(card_ids)}")
    if len(card_ids) != len(set(card_ids)):
        fail(f"{lv}: duplicate card IDs")

state = json.loads((ROOT / "LEARNING_STATE.json").read_text(encoding="utf-8"))
if state.get("curriculum_version") != "3.0":
    fail("curriculum_version must remain 3.0 (74 existing IDs)")
if state.get("schema_version") != "3.1":
    fail("STATE schema_version must be 3.1")
if state.get("assessment_framework_version") != "2.0":
    fail("STATE assessment_framework_version must be 2.0")
if state.get("point") not in points:
    fail("STATE current point not in curriculum")
if state.get("module") != state.get("point", "")[:5]:
    fail("STATE module does not match point")
if state.get("level") != state.get("point", "")[:2]:
    fail("STATE level does not match point")

assessment = state.get("assessment", {})
if not isinstance(assessment, dict):
    fail("assessment must be an object")
    assessment = {}
point_mastery = assessment.get("point_mastery", {})
review_queue = assessment.get("review_queue", [])
events = assessment.get("evidence_log", [])
module_checks = assessment.get("module_checks", {})
level_diagnostics = assessment.get("level_diagnostics", {})
segments = assessment.get("assessment_segments", [])
if not isinstance(point_mastery, dict):
    fail("point_mastery must be an object")
    point_mastery = {}
if not isinstance(events, list):
    fail("evidence_log must be a list")
    events = []
if not isinstance(review_queue, list):
    fail("review_queue must be a list")
    review_queue = []
if not isinstance(module_checks, dict):
    fail("module_checks must be an object")
    module_checks = {}
if not isinstance(level_diagnostics, dict):
    fail("level_diagnostics must be an object")
    level_diagnostics = {}
if not isinstance(segments, list):
    fail("assessment_segments must be a list")
    segments = []

indexed_events: dict[str, dict] = {}
for i, event in enumerate(events):
    if not isinstance(event, dict):
        fail(f"evidence_log[{i}] is not an object")
        continue
    eid = event.get("id")
    if not isinstance(eid, str) or not eid.strip() or eid in indexed_events:
        fail(f"evidence_log[{i}] has missing/duplicate id")
        continue
    indexed_events[eid] = event
    parse_utc(event.get("occurred_at_utc"), f"event {eid}")
    for p in event.get("point_ids", []):
        if p not in points:
            fail(f"event {eid}: unknown point {p}")
    if event.get("kind") == "point":
        ps = event.get("point_scores")
        if not isinstance(ps, dict) or set(ps) != set(event.get("point_ids", [])):
            fail(f"event {eid}: point_scores must give one rubric value per assessed point")
        elif any(not isinstance(v, int) or isinstance(v, bool) or v < 0 or v > 3 for v in ps.values()):
            fail(f"event {eid}: invalid point rubric value")
    if event.get("critical_error") not in (True, False):
        fail(f"event {eid}: critical_error must be boolean")

for pid, item in point_mastery.items():
    if pid not in points:
        fail(f"Unknown point in point_mastery: {pid}")
    if not isinstance(item, dict):
        fail(f"{pid}: mastery record must be object")
        continue
    status = item.get("status")
    if status not in POINT_STATUS:
        fail(f"{pid}: invalid mastery status {status}")
    referenced = item.get("evidence_ids", [])
    if not isinstance(referenced, list) or any(not isinstance(x, str) for x in referenced) or len(referenced) != len(set(referenced)):
        fail(f"{pid}: evidence_ids must be unique list")
        continue
    point_events = []
    for eid in referenced:
        ev = indexed_events.get(eid)
        if ev is None or pid not in ev.get("point_ids", []):
            fail(f"{pid}: broken evidence reference {eid}")
        else:
            point_events.append(ev)
    independent = []
    for ev in point_events:
        if (ev.get("unprompted") is True
            and ev.get("feedback_given_before_response") is False
            and ev.get("critical_error") is False
            and ev.get("partition") == "training"
            and ev.get("kind") == "point"
            and isinstance(ev.get("point_scores"), dict)
            and isinstance(ev["point_scores"].get(pid), int)
            and not isinstance(ev["point_scores"].get(pid), bool)
            and ev["point_scores"][pid] >= 2
            and ev.get("case_id")
            and ev.get("as_of_utc")):
            timestamp = parse_utc(ev.get("occurred_at_utc"), f"{pid} independent event")
            if timestamp:
                independent.append((timestamp, ev))
    if status == "provisional" and not independent:
        fail(f"{pid}: provisional without independent new-case evidence")
    if status == "mastered":
        has_pair = any(
            t1 + timedelta(hours=24) <= t2
            and e1.get("case_id") != e2.get("case_id")
            and e2.get("point_scores", {}).get(pid) == 3
            and e2.get("mixed_review") is True
            for t1, e1 in independent
            for t2, e2 in independent
        )
        if not has_pair:
            fail(f"{pid}: mastered requires two different independent cases >=24h apart, second mixed/score3")
        last_mastery = max((t for t, _ in independent), default=None)
        if last_mastery and any(
            (t is not None and t > last_mastery)
            for ev in point_events if ev.get("critical_error") is True
            for t in [parse_utc(ev.get("occurred_at_utc"), f"{pid} later event")]
        ):
            fail(f"{pid}: later critical error requires review_due")
    if status == "review_due" and not referenced:
        fail(f"{pid}: review_due must preserve prior evidence")

queued_points = []
for item in review_queue:
    if not isinstance(item, dict) or item.get("point_id") not in points:
        fail("review_queue entries must include valid point_id")
        continue
    queued_points.append(item["point_id"])
if len(queued_points) != len(set(queued_points)):
    fail("Duplicate point_id in review_queue")

for mid, item in module_checks.items():
    if mid not in modules:
        fail(f"Unknown module_check: {mid}")
    if not isinstance(item, dict):
        fail(f"Invalid module_check: {mid}")
        continue
    if item.get("status") == "passed" and not item.get("evidence_ids"):
        fail(f"{mid}: passed module without evidence")

for lv, result in level_diagnostics.items():
    if lv not in EXPECTED:
        fail(f"Unknown level in level_diagnostics: {lv}")
    if not isinstance(result, dict):
        fail(f"{lv}: diagnostic must be object")
    elif result.get("status") == "passed":
        if not meets_rubric(result.get("dimension_scores"), lv):
            fail(f"{lv}: passed diagnostic without rubric dimension evidence")
        if set(result.get("covered_modules", [])) != {m for m in modules if m.startswith(lv+"-")}:
            fail(f"{lv}: passed diagnostic missing some modules")
        if len(result.get("evidence_ids", [])) < 2 or result.get("critical_error") is not False:
            fail(f"{lv}: passed diagnostic missing two separate evidence refs or has critical error")

for lv, expected in EXPECTED.items():
    progress = state.get("level_progress", {}).get(lv, {})
    completed = progress.get("completed_points", [])
    if not isinstance(completed, list):
        fail(f"{lv}: completed_points must be list")
        completed = []
    if len(completed) != len(set(completed)):
        fail(f"{lv}: duplicate completed points")
    mastered = {p for p, item in point_mastery.items()
                if p.startswith(lv+"-") and isinstance(item, dict) and item.get("status") == "mastered"}
    if set(completed) != mastered:
        fail(f"{lv}: completed_points must exactly equal current verified mastered points")
    if any(p not in points or not p.startswith(lv+"-") for p in completed):
        fail(f"{lv}: out-of-course completed point")
    if any(p in completed for p in queued_points if p.startswith(lv+"-")):
        fail(f"{lv}: queued review_due point still marked completed")
    practice = progress.get("historical_practice", {})
    if "minimum_bars" in practice:
        fail(f"{lv}: old minimum_bars must not be used")
    coverage = practice.get("covered_scenarios", [])
    if not isinstance(coverage, list):
        fail(f"{lv}: covered_scenarios must be list")
        coverage = []
    if any(s not in REQUIRED_SCENARIOS[lv] for s in coverage):
        fail(f"{lv}: unknown practice scenario")
    if practice.get("status") == "passed":
        if not REQUIRED_SCENARIOS[lv].issubset(set(coverage)):
            fail(f"{lv}: practice passed without scenario coverage")
        checks = practice.get("training_checks", [])
        if len(set(checks)) < 2:
            fail(f"{lv}: practice passed without two independent training checks")
    if progress.get("knowledge_exam") == "passed":
        if len(mastered) != expected or any(
            module_checks.get(m, {}).get("status") != "passed"
            for m in modules if m.startswith(lv+"-")
        ) or level_diagnostics.get(lv, {}).get("status") != "passed":
            fail(f"{lv}: knowledge_exam passed without mastered points/modules/diagnostic")
    if progress.get("independent_assessment") == "passed":
        accepted = [x for x in segments if isinstance(x, dict) and x.get("level") == lv and x.get("status") == "passed"]
        caseids = {x.get("case_id") for x in accepted}
        contexts = {x.get("context") for x in accepted}
        if (len(caseids) < 2 or None in caseids or len(contexts) < 2
            or any(not meets_rubric(x.get("dimension_scores"), lv)
                   or x.get("critical_error") is not False
                   or x.get("partition") != "assessment" for x in accepted)
            or progress.get("knowledge_exam") != "passed"
            or practice.get("status") != "passed"):
            fail(f"{lv}: independent_assessment passed without two distinct valid rubric-scored cases")

for md in ROOT.rglob("*.md"):
    content = md.read_text(encoding="utf-8")
    for dest in LINK_RE.findall(content):
        dest = unquote(dest.split("#", 1)[0].strip())
        if not dest or "://" in dest or dest.startswith(("mailto:", "#")):
            continue
        candidate = (md.parent / dest).resolve()
        if not candidate.is_relative_to(ROOT.resolve()) or not candidate.exists():
            fail(f"Broken local link: {md.relative_to(ROOT)} -> {dest}")


# Knowledge base consistency: keep all reference cards and route files aligned with the
# authoritative curriculum. These are references, not mastery events.
kbroot = ROOT / "knowledge"
catalog = json.loads((kbroot / "catalog.json").read_text(encoding="utf-8"))
routeset = json.loads((kbroot / "problem_routes.json").read_text(encoding="utf-8"))
if catalog.get("schema_version") != "1.0":
    fail("knowledge catalog schema version mismatch")
if routeset.get("schema_version") != "1.0":
    fail("knowledge problem router schema version mismatch")
entries = catalog.get("entries", [])
if not isinstance(entries, list):
    fail("knowledge catalog entries must be a list")
    entries = []
entry_ids = [e.get("id") for e in entries if isinstance(e, dict)]
if len(entry_ids) != len(set(entry_ids)) or set(entry_ids) != points:
    fail(f"knowledge catalog must contain exactly 74 unique valid point IDs; got {len(entry_ids)}")
index_page = (kbroot / "INDEX.md").read_text(encoding="utf-8")
glossary = (kbroot / "GLOSSARY.md").read_text(encoding="utf-8")
for e in entries:
    if not isinstance(e, dict):
        fail("knowledge catalog includes non-object entry")
        continue
    pid = e.get("id", "")
    path = e.get("path", "")
    if not isinstance(pid, str) or pid not in points:
        fail(f"unknown knowledge point {pid}")
        continue
    if path != f"knowledge/concepts/{pid}.md":
        fail(f"{pid}: knowledge card path must be stable")
        continue
    if e.get("level") != pid[:2] or e.get("module") != pid[:5]:
        fail(f"{pid}: catalog level/module mismatch")
    if not isinstance(e.get("title"), str) or not e["title"].strip():
        fail(f"{pid}: missing knowledge title")
    if e.get("status") not in {"reference_draft", "source_checked", "case_supported", "research_validated_limited"}:
        fail(f"{pid}: unrecognized source maturity status")
    if not isinstance(e.get("aliases"), list) or not e["aliases"]:
        fail(f"{pid}: missing aliases")
    if not isinstance(e.get("source_ids"), list):
        fail(f"{pid}: source_ids must be a list")
    if not isinstance(e.get("related"), list) or any(
        rel not in points for rel in e["related"]
    ):
        fail(f"{pid}: invalid related-point links")
    card = ROOT / path
    if not card.is_file():
        fail(f"{pid}: missing knowledge card {path}")
        continue
    content = card.read_text(encoding="utf-8")
    if not content.startswith(f"# {pid} ") or "## 快速回答" not in content or "## 典型误区与边界" not in content:
        fail(f"{pid}: knowledge card missing required lookup sections")
    if e.get("status") == "reference_draft" and "`reference_draft`" not in content:
        fail(f"{pid}: reference maturity claim missing from card")
    if f"[{pid}](concepts/{pid}.md)" not in index_page:
        fail(f"{pid}: missing direct link in knowledge/INDEX.md")
    if f"](concepts/{pid}.md)" not in glossary:
        fail(f"{pid}: missing in glossary")

problems = routeset.get("routes", [])
if not isinstance(problems, list) or len(problems) < 1:
    fail("problem_routes.json must contain a nonempty list")
    problems = []
route_ids = []
route_page = (kbroot / "PROBLEM_INDEX.md").read_text(encoding="utf-8")
guides = set()
for r in problems:
    if not isinstance(r, dict):
        fail("problem router entry is not an object")
        continue
    rid = r.get("id")
    route_ids.append(rid)
    topic = r.get("problem", "")
    guide = r.get("guide", "")
    if not isinstance(topic, str) or not topic.strip():
        fail(f"problem {rid}: empty problem")
    if not isinstance(guide, str) or not guide.startswith("knowledge/guides/"):
        fail(f"problem {rid}: guide location invalid")
    elif not (ROOT / guide).is_file():
        fail(f"problem {rid}: missing guide {guide}")
    else:
        guides.add(guide)
    if not isinstance(r.get("keywords"), list) or not r["keywords"]:
        fail(f"problem {rid}: keywords required")
    if not isinstance(r.get("concept_ids"), list) or not r["concept_ids"] or any(
        pid not in points for pid in r["concept_ids"]
    ):
        fail(f"problem {rid}: unknown or missing point links")
    case_paths = r.get("case_paths", [])
    if not isinstance(case_paths, list) or any(
        not isinstance(path, str)
        or not path.startswith("knowledge/cases/")
        or not (ROOT / path).is_file()
        or Path(path).name not in route_page
        for path in case_paths
    ):
        fail(f"problem {rid}: invalid or unlisted public case path")
    if topic not in route_page:
        fail(f"problem {rid}: not listed in PROBLEM_INDEX.md")
if len(route_ids) != len(set(route_ids)):
    fail("duplicate problem route IDs")
guide_index = (kbroot / "guides/README.md").read_text(encoding="utf-8")
for guide in guides:
    if Path(guide).name not in guide_index:
        fail(f"guide not linked from guides/README.md: {guide}")
if len(guides) != 10:
    fail(f"expected 10 initial reference guides, found {len(guides)}")
if not (kbroot / "cases/TEMPLATE.md").is_file():
    fail("knowledge case template missing")


if errors:
    print(f"FAILED ({len(errors)} errors)")
    for item in errors:
        print(" -", item)
    sys.exit(1)
print(f"OK: {len(modules)} modules, {len(points)} points, Assessment 2.0 evidence, state, links")
