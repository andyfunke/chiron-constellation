"""Proposed explicit runtime guard mixin for the pinned Horus Run class.

This module does not import, patch, or monkeypatch Horus. Compose with
``guarded_class(Run)`` at an explicit deployment boundary, retain its receipt,
and keep the original pinned Run class available as the second base.
"""
from __future__ import annotations

import hashlib
from pathlib import Path


PINNED_COMMIT = "f0cfae4e45f0fa8f49d8d51d8b677aa1ee1ed21a"
PINNED_LEGIS_HOST_SHA256 = "3dce2d052552b69921d9f9cdbd6f12ed84da5bd63ee0dabdf6bf1e36d8f788b1"
ARMED_TOMBSTONE_STATES = frozenset(("armed", "reopened", "rebind_pending"))


class Guard:
    """Guard frozen test evidence and require complete, truthful report joins.

    The pinned Run is the next class in the MRO. All preconditions use its
    inherited ``self.need`` so a missing witness leaves the lane held.
    """

    def keep_tests(self, scope, writer, body, frame, value):
        """Allow the first freeze only; an existing gate record is immutable."""
        feature = "ROOT" if scope == "ROOT" else scope.removeprefix("card:")
        born = self.state.setdefault("born", {}).get(scope)
        if born:
            original = self.read(born["value"])
            self.need(body == original, "frozen suite rewrite refused for " + scope)
            self.need(born.get("writer") == writer, "frozen suite writer changed for " + scope)
            return None
        self.need(feature not in self.state.get("frozen", {}),
                  "frozen suite exists without its gate record for " + scope)
        return super().keep_tests(scope, writer, body, frame, value)

    def testgen_current(self, scope):
        """Verify the existing gate without allowing its verification to replace it."""
        born = self.state.get("born", {}).get(scope)
        self.need(born and born.get("value") and born.get("archimedes"),
                  "no immutable gate evidence for " + scope)
        original = self.read(born["value"])
        original_ref = dict(born["value"])
        original_proof_ref = dict(born["archimedes"])
        super().testgen_current(scope)
        current = self.state.get("born", {}).get(scope) or {}
        self.need(current.get("value") == original_ref and current.get("archimedes") == original_proof_ref,
                  "frozen suite references changed during verification for " + scope)
        self.need(self.read(current["value"]) == original,
                  "frozen suite bytes changed during verification for " + scope)

    def new_author(self, job):
        """Do not rewrite a suite after freeze, including an Evidence Defect route."""
        ruling = job.get("ruling") or {}
        if ruling.get("cause") == "Evidence Defect":
            self.need(False, "Evidence Defect requires a new authorized suite revision; frozen tests are immutable")
        self.need(False, "new test author cannot change a frozen suite")

    def _guard_expected_report_ids(self):
        """Exact test ids represented by each frozen gate plus every wiring row."""
        expected = set()
        for feature in list(self.manifest["cards"]) + ["ROOT"]:
            scope = "ROOT" if feature == "ROOT" else "card:" + feature
            held = self.state.get("born", {}).get(scope)
            self.need(held and held.get("value"), "missing frozen gate for report feature " + feature)
            body = self.read(held["value"])
            marks = body.get("marks")
            opened = body.get("open")
            self.need(isinstance(marks, list) and isinstance(opened, list),
                      "malformed frozen test ids for " + feature)
            for mark in marks:
                test = mark.get("test") if isinstance(mark, dict) else None
                self.need(isinstance(test, str) and test, "frozen gate contains an unnamed test in " + feature)
                expected.add((feature, test))
            for sentence in opened:
                self.need(isinstance(sentence, dict) and sentence.get("number") and sentence.get("title"),
                          "frozen gate contains an unnamed open sentence in " + feature)
                expected.add((feature, f"{sentence['number']} {sentence['title']}"))
        for edge in self.manifest["crossings"]:
            expected.add((f"{edge['from']}-{edge['to']}", "wiring"))
        return expected

    def judge_report(self, frame, result):
        """Require exact rows and the report's full aggregate/tombstone verdict."""
        body = self.report_body(result)
        rows = body.get("rows")
        self.need(isinstance(rows, list) and rows, "central report has no rows")
        actual = []
        for row in rows:
            self.need(isinstance(row, dict) and isinstance(row.get("feature"), str)
                      and isinstance(row.get("test"), str) and isinstance(row.get("status"), str),
                      "central report has a malformed row")
            actual.append((row["feature"], row["test"]))
        actual_set = set(actual)
        expected = self._guard_expected_report_ids()
        self.need(len(actual) == len(actual_set), "central report duplicated a feature/test id")
        self.need(actual_set == expected,
                  "central report test ids differ from the frozen suites or wiring contract")

        summary = body.get("summary")
        self.need(isinstance(summary, dict), "central report has no aggregate summary")
        for status in ("green", "red", "hollow", "not_run"):
            self.need(summary.get(status) == sum(row["status"] == status for row in rows),
                      "central report summary disagrees with its " + status + " rows")
        if any("born" in row for row in rows):
            self.need(summary.get("unmarked") == sum(row.get("born") == "unmarked" for row in rows),
                      "central report unmarked count disagrees with its rows")
            self.need(summary.get("open") == sum(row.get("born") == "open" for row in rows),
                      "central report open count disagrees with its rows")

        tombstones = body.get("tombstones")
        self.need(isinstance(tombstones, list), "central report has no tombstone verdict list")
        self.need(all(isinstance(case, dict) and isinstance(case.get("state"), str)
                      and isinstance(case.get("verdict"), str) for case in tombstones),
                  "central report has a malformed tombstone verdict")
        unsettled = [case for case in tombstones if isinstance(case, dict)
                     and case.get("state") in ARMED_TOMBSTONE_STATES
                     and case.get("verdict") != "clear"]
        self.need(not unsettled, "central report has uncleared armed tombstones")
        faults = body.get("faults")
        self.need(isinstance(faults, list) and all(isinstance(fault, dict) for fault in faults),
                  "central report has no valid fault list")
        self.need(not any(fault.get("kind") == "lost" for fault in faults),
                  "central report lost a prior tombstone history")

        # Preserve the pinned runner's ordinary Fault route for red rows. If it
        # returns, its rows passed; a false aggregate then indicates a separate
        # gate/tombstone/evidence problem and must remain held.
        if all(row["status"] == "green" for row in rows) and not any(
                f.get("status") == "open" for f in self.state.get("findings", {}).values()):
            self.need(body.get("green") is True, "central report aggregate verdict is not green")
        super().judge_report(frame, result)
        self.need(body.get("green") is True, "central report aggregate verdict is not green")

    def flash(self, key, left):
        """One writer per identical ruling, including the oracle's matching finding."""
        jobs = super().flash(key, left)
        merged = []
        for job in jobs:
            match = next((other for other in merged if other.get("ruling") == job.get("ruling")
                          and other["scope"] == job["scope"]), None)
            if (match is not None and job.get("ruling", {}).get("node")
                    and job["ruling"]["cause"] in self.MENDS):
                match["rows"].extend(job["rows"])
            else:
                merged.append(dict(job, rows=list(job["rows"])))
        return merged

    def land(self, frame, result, job, rows, tests):
        """Require every pre-repair row in the affected reach to remain reported."""
        sentinel = object()
        prior = getattr(self.local, "guard_expected_ids", sentinel)
        reach = set(self.reach(job["born"] if tests else frame["scope"]))
        reach.update(f"{e['from']}-{e['to']}" for e in self.manifest["crossings"]
                     if {e["from"], e["to"]} & reach)
        expected = {(row["feature"], row["test"]) for row in rows.values()
                    if row.get("feature") in reach}
        self.local.guard_expected_ids = expected
        try:
            return super().land(frame, result, job, rows, tests)
        finally:
            if prior is sentinel:
                delattr(self.local, "guard_expected_ids")
            else:
                self.local.guard_expected_ids = prior

    def part(self, names):
        """Reject a partial run that silently drops an old test row."""
        rows = super().part(names)
        expected = getattr(self.local, "guard_expected_ids", None)
        if expected is not None:
            subset = expected
            actual = [(row.get("feature"), row.get("test")) for row in rows]
            self.need(len(actual) == len(set(actual)), "repair report duplicated a feature/test id")
            self.need(set(actual) == subset,
                      "repair report omitted or added a feature/test id in the affected reach")
        return rows


def guarded_class(host_run: type, *, source_commit: str) -> tuple[type, dict]:
    """Return an explicit subclass and receipt; never alter ``host_run`` itself.

    The caller must pass the commit from its verified package source register.
    """
    if source_commit != PINNED_COMMIT:
        raise RuntimeError("refusing guard composition: package commit is not the pinned target")
    code = getattr(getattr(host_run, "__init__", None), "__code__", None)
    if not code:
        raise RuntimeError("cannot locate pinned Horus Run source for receipt")
    source = Path(code.co_filename).resolve()
    raw = Path(source).read_bytes()
    source_sha256 = hashlib.sha256(raw).hexdigest()
    if source_sha256 != PINNED_LEGIS_HOST_SHA256:
        raise RuntimeError("refusing guard composition: Horus source hash is not the pinned target")
    guarded = type("Guarded" + host_run.__name__, (Guard, host_run),
                   {"__module__": host_run.__module__})
    guard_source = Path(__file__).read_bytes()
    receipt = {
        "kind": "explicit-runtime-mixin",
        "mixin": "recovery.guard.Guard",
        "mixin_sha256": hashlib.sha256(guard_source).hexdigest(),
        "base": f"{host_run.__module__}.{host_run.__qualname__}",
        "base_source_sha256": source_sha256,
        "verified_commit": source_commit,
        "mro": [f"{cls.__module__}.{cls.__qualname__}" for cls in guarded.__mro__],
    }
    return guarded, receipt
