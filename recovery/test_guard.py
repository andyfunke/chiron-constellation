"""Standalone negative checks for Guard; never imports or patches pinned Horus."""
from __future__ import annotations

import unittest

from guard import Guard


class Hold(RuntimeError):
    pass


class BaseRun:
    def __init__(self, *, state=None, manifest=None, refs=None, report=None):
        self.state = state or {}
        self.manifest = manifest or {"cards": ["Duration"], "crossings": []}
        self.refs = refs or {}
        self.report = report
        self.base_judge_called = False

    @staticmethod
    def need(condition, reason):
        if not condition:
            raise Hold(reason)

    def read(self, reference):
        return self.refs[reference]

    def report_body(self, result):
        return self.report

    def judge_report(self, frame, result):
        self.base_judge_called = True


GuardedRun = type("GuardedRun", (Guard, BaseRun), {})


class GuardNegativeTests(unittest.TestCase):
    def test_frozen_suite_drift_is_held_without_replacing_reference(self):
        frozen = {"marks": [{"test": "test_duration.Duration.test_minutes"}], "open": [],
                  "files": {"test_duration.py": "aa"}}
        refs = {"born": frozen}
        state = {"born": {"card:Duration": {"value": "born", "writer": "megistus.testgen"}},
                 "frozen": {"Duration": "suite-sha"}}
        run = GuardedRun(state=state, refs=refs)

        with self.assertRaisesRegex(Hold, "frozen suite rewrite refused"):
            run.keep_tests("card:Duration", "megistus.testgen",
                           {**frozen, "files": {"test_duration.py": "bb"}}, {}, None)

        self.assertEqual(run.state["born"]["card:Duration"]["value"], "born")
        self.assertEqual(run.refs["born"], frozen)

    def test_false_aggregate_is_held_even_when_all_report_rows_are_green(self):
        refs = {
            "duration-born": {"marks": [{"test": "test_duration.Duration.test_minutes"}], "open": []},
            "root-born": {"marks": [{"test": "test_whole.test_round_trip"}], "open": []},
        }
        state = {"born": {
            "card:Duration": {"value": "duration-born"},
            "ROOT": {"value": "root-born"},
        }}
        rows = [
            {"feature": "Duration", "test": "test_duration.Duration.test_minutes",
             "status": "green", "born": "ADMITTED"},
            {"feature": "ROOT", "test": "test_whole.test_round_trip",
             "status": "green", "born": "ADMITTED"},
        ]
        report = {"rows": rows, "summary": {"green": 2, "red": 0, "hollow": 0, "not_run": 0,
                                              "unmarked": 0, "open": 0},
                  "green": False, "tombstones": [], "faults": []}
        run = GuardedRun(state=state, manifest={"cards": ["Duration"], "crossings": []},
                         refs=refs, report=report)

        with self.assertRaisesRegex(Hold, "aggregate verdict is not green"):
            run.judge_report({}, {})

        self.assertFalse(run.base_judge_called)

    def test_uncleared_armed_tombstone_is_held(self):
        refs = {
            "duration-born": {"marks": [{"test": "test_duration.Duration.test_minutes"}], "open": []},
            "root-born": {"marks": [{"test": "test_whole.test_round_trip"}], "open": []},
        }
        state = {"born": {
            "card:Duration": {"value": "duration-born"},
            "ROOT": {"value": "root-born"},
        }}
        rows = [
            {"feature": "Duration", "test": "test_duration.Duration.test_minutes",
             "status": "green", "born": "ADMITTED"},
            {"feature": "ROOT", "test": "test_whole.test_round_trip",
             "status": "green", "born": "ADMITTED"},
        ]
        report = {"rows": rows, "summary": {"green": 2, "red": 0, "hollow": 0, "not_run": 0,
                                              "unmarked": 0, "open": 0},
                  "green": True,
                  "tombstones": [{"state": "armed", "verdict": "blocked"}], "faults": []}
        run = GuardedRun(state=state, manifest={"cards": ["Duration"], "crossings": []},
                         refs=refs, report=report)

        with self.assertRaisesRegex(Hold, "uncleared armed tombstones"):
            run.judge_report({}, {})

        self.assertFalse(run.base_judge_called)

    def test_report_cannot_drop_a_frozen_test_id(self):
        refs = {
            "duration-born": {"marks": [{"test": "test_duration.Duration.test_minutes"}], "open": []},
            "root-born": {"marks": [{"test": "test_whole.test_round_trip"}], "open": []},
        }
        state = {"born": {
            "card:Duration": {"value": "duration-born"},
            "ROOT": {"value": "root-born"},
        }}
        report = {"rows": [{"feature": "ROOT", "test": "test_whole.test_round_trip",
                            "status": "green", "born": "ADMITTED"}],
                  "summary": {"green": 1, "red": 0, "hollow": 0, "not_run": 0,
                              "unmarked": 0, "open": 0},
                  "green": True, "tombstones": [], "faults": []}
        run = GuardedRun(state=state, manifest={"cards": ["Duration"], "crossings": []},
                         refs=refs, report=report)

        with self.assertRaisesRegex(Hold, "test ids differ"):
            run.judge_report({}, {})

        self.assertFalse(run.base_judge_called)


if __name__ == "__main__":
    unittest.main(verbosity=2)
