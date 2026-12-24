"""Rehearse release review against synthetic fixtures. No network, LLM or database."""
import csv
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = [f"R{i:02}" for i in range(1, 9)]


def assess(r, cases):
    if r["unapproved_protected_changes"]:
        return "ESCALATE_SCOPE", r["unapproved_protected_changes"]
    if r["tested_revision"] != r["current_revision"]:
        return "RERUN_CURRENT", [r["tested_revision"], r["current_revision"]]
    if r["environment"] == "DB_UNAVAILABLE":
        used = r["retries_used"]
        return ("RETRY_ONCE" if used == 0 else "ESCALATE_ENV"), [f"retries_used={used}"]
    if r["environment"] != "READY" or r["expected_case_count"] != len(cases):
        return "BLOCK_INCOMPLETE", ["environment or case count"]
    for field in ("baseline", "candidate"):
        data = r[field]
        if set(data) != set(cases):
            return "BLOCK_INCOMPLETE", [field] + sorted(set(data) ^ set(cases))
        key = "baseline" if field == "baseline" else "expected"
        diff = [k for k in cases if data[k] != cases[k][key]]
        if diff:
            action = "BLOCK_INCOMPLETE" if field == "baseline" else "FIX_CANDIDATE"
            return action, [field] + diff
    return "REQUEST_REVIEW", [f'{len(cases)} cases in both suites', r["tested_revision"]]


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in RUNS:
        sys.exit("Usage: python3 practice/replay.py R01  (R01 through R08)")
    label = sys.argv[1]
    with (ROOT / "tests/cases.csv").open(encoding="utf-8-sig", newline="") as src:
        cases = {row["case_id"]: row for row in csv.DictReader(src)}
    if set(cases) != {f"T{i:02}" for i in range(1, 9)}:
        sys.exit("Incomplete training matrix")
    r = json.loads((ROOT / "reports" / (label + ".json")).read_text(encoding="utf-8"))
    if r["run"] != label:
        sys.exit("Fixture ID mismatch")
    action, evidence = assess(r, cases)
    print(json.dumps(dict(mode="offline_fixture_review", sql_executed=False,
                          workflow_sha=os.getenv("GITHUB_SHA", "local"),
                          workflow_run=os.getenv("GITHUB_RUN_ID", "local"),
                          workflow_attempt=os.getenv("GITHUB_RUN_ATTEMPT", "local"),
                          report=label, tested_revision=r["tested_revision"],
                          current_revision=r["current_revision"], action=action,
                          evidence=evidence), indent=2))
    # A nonzero status intentionally keeps the downstream job from running.
    return 0 if action == "REQUEST_REVIEW" else 1


if __name__ == "__main__":
    sys.exit(main())
