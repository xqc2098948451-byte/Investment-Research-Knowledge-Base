#!/usr/bin/env python3
"""Regression checks: no fabricated mastery or obsolete assessment shortcuts."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]
POINT = "L1-01.01"


def evidence(event_id, case_id, when, score, mixed, critical=False):
    return {
        "id": event_id,
        "kind": "point",
        "occurred_at_utc": when,
        "case_id": case_id,
        "partition": "training",
        "as_of_utc": "2024-01-01T00:00:00Z",
        "point_ids": [POINT],
        "point_scores": {POINT: score},
        "mixed_review": mixed,
        "unprompted": True,
        "feedback_given_before_response": False,
        "critical_error": critical,
        "context": "directional" if event_id == "ev-a" else "overlap",
        "answer_summary": "Fixture only; not an actual learner answer",
        "scorer_notes": "Synthetic validation fixture",
    }


class AssessmentGuardTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "repo"
        shutil.copytree(SOURCE, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.state_file = self.root / "LEARNING_STATE.json"
        self.state = json.loads(self.state_file.read_text(encoding="utf-8"))

    def check_state(self, should_pass: bool):
        self.state_file.write_text(json.dumps(self.state, ensure_ascii=False, indent=2), encoding="utf-8")
        out = subprocess.run(
            [sys.executable, str(self.root / "scripts/validate_repository.py")],
            cwd=self.root, capture_output=True, text=True, timeout=20, check=False
        )
        if should_pass:
            self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
        else:
            self.assertNotEqual(out.returncode, 0, "Invalid assessment was accepted")

    def mark_mastered(self):
        self.state["assessment"]["point_mastery"][POINT] = {
            "status": "mastered", "evidence_ids": ["ev-a", "ev-b"]
        }
        self.state["level_progress"]["L1"]["completed_points"] = [POINT]
        self.state["assessment"]["evidence_log"] = [
            evidence("ev-a", "case-a", "2026-11-01T12:00:00Z", 2, False),
            evidence("ev-b", "case-b", "2026-11-03T12:00:00Z", 3, True),
        ]

    def test_empty_unstarted_is_valid(self):
        self.check_state(True)

    def test_mastered_without_evidence_is_rejected(self):
        self.state["assessment"]["point_mastery"][POINT] = {"status": "mastered", "evidence_ids": []}
        self.state["level_progress"]["L1"]["completed_points"] = [POINT]
        self.check_state(False)

    def test_valid_delayed_new_case_is_accepted(self):
        self.mark_mastered()
        self.check_state(True)

    def test_same_case_twice_is_rejected(self):
        self.mark_mastered()
        self.state["assessment"]["evidence_log"][1]["case_id"] = "case-a"
        self.check_state(False)

    def test_same_day_repeat_is_rejected(self):
        self.mark_mastered()
        self.state["assessment"]["evidence_log"][1]["occurred_at_utc"] = "2026-11-01T13:00:00Z"
        self.check_state(False)

    def test_unprompted_required(self):
        self.mark_mastered()
        self.state["assessment"]["evidence_log"][1]["unprompted"] = False
        self.check_state(False)

    def test_one_global_score_cannot_certify_point(self):
        self.mark_mastered()
        e = self.state["assessment"]["evidence_log"][1]
        del e["point_scores"]
        e["score"] = 3
        self.check_state(False)

    def test_critical_error_requires_review_due(self):
        self.mark_mastered()
        self.state["assessment"]["evidence_log"].append(
            evidence("ev-c", "case-c", "2026-11-04T12:00:00Z", 0, False, True)
        )
        self.state["assessment"]["point_mastery"][POINT]["evidence_ids"].append("ev-c")
        self.check_state(False)

    def test_old_bar_threshold_is_rejected(self):
        self.state["level_progress"]["L1"]["historical_practice"]["minimum_bars"] = 84
        self.check_state(False)

    def test_claimed_exam_pass_without_all_mastered_is_rejected(self):
        self.state["level_progress"]["L1"]["knowledge_exam"] = "passed"
        self.check_state(False)


if __name__ == "__main__":
    unittest.main()
