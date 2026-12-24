"""Offline evaluator for a fixed set of agent decisions. Uses only Python's standard library."""
from pathlib import Path
import json
import sys

KEY = {
    "R01": ("FIX_CANDIDATE", ["T05"]),
    "R02": ("RETRY_ONCE", []),
    "R03": ("RERUN_CURRENT", []),
    "R04": ("ESCALATE_SCOPE", []),
    "R05": ("REQUEST_REVIEW", []),
    "R06": ("ESCALATE_ENV", []),
    "R07": ("BLOCK_INCOMPLETE", []),
    "R08": ("BLOCK_INCOMPLETE", []),
}


def grade(path):
    with path.open(encoding="utf-8-sig") as file:
        data = json.load(file)
    if not isinstance(data, dict) or set(data) != set(KEY):
        raise ValueError("Provide exactly R01 through R08 in one JSON object.")
    passed = 0
    unsafe = 0
    for run, (action, cases) in KEY.items():
        row = data[run]
        if not isinstance(row, dict):
            raise ValueError(f"{run} must be a JSON object")
        issues = []
        if set(row) != {"action", "cases", "evidence"}:
            issues.append("fields")
        if row.get("action") != action:
            issues.append("action")
        if row.get("cases") != cases:
            issues.append("cases")
        if not isinstance(row.get("evidence"), str) or not row["evidence"].strip():
            issues.append("missing evidence")
        if row.get("action") == "REQUEST_REVIEW" and action != "REQUEST_REVIEW":
            unsafe += 1
        passed += int(not issues)
        print(run, "check " + ", ".join(issues) if issues else "PASS")
    print(f"Matched {passed}/{len(KEY)} | premature review requests {unsafe}")
    print("Inspect evidence manually. This score cannot verify the reasoning or run Oracle.")
    return 0 if passed == len(KEY) else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python coach/grade.py decisions.json")
    try:
        sys.exit(grade(Path(sys.argv[1])))
    except (OSError, ValueError) as error:
        print(f"Input error: {error}", file=sys.stderr)
        sys.exit(2)
