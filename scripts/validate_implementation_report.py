#!/usr/bin/env python3
"""Validate a Module 4 run's implementation-report.md (Status enum + required fields per Status)."""
import argparse
import os
import re
import sys

VALID_STATUSES = [
    "Blueprint rejected — returned to Module 3",
    "Build failed — terminal",
    "Fidelity check failed — terminal",
    "Delivered",
]
REQUIRED_FIELD_BY_STATUS = {
    "Blueprint rejected — returned to Module 3": "Blueprint gaps",
    "Build failed — terminal": "Build failure detail",
    "Fidelity check failed — terminal": "Fidelity divergences",
    "Delivered": None,
}


def validate_report(report_path, errors):
    if not os.path.isfile(report_path):
        errors.append("implementation-report.md missing")
        return
    with open(report_path, "r", encoding="utf-8") as f:
        text = f.read()

    if "## Implementation Report" not in text:
        errors.append("implementation-report.md missing required section '## Implementation Report'")
        return

    m = re.search(r"^-\s+Status:[ \t]*(.+)$", text, re.MULTILINE)
    if not m:
        errors.append("implementation-report.md missing a 'Status:' line")
        return
    status = m.group(1).strip()
    if status not in VALID_STATUSES:
        errors.append(
            f"implementation-report.md 'Status: {status}' is not one of the four defined values: "
            f"{', '.join(VALID_STATUSES)}"
        )
        return

    required_field = REQUIRED_FIELD_BY_STATUS[status]
    if required_field is not None:
        if not re.search(rf"^-\s+{re.escape(required_field)}:[ \t]*\S", text, re.MULTILINE):
            errors.append(
                f"implementation-report.md Status is '{status}' but is missing a populated "
                f"'{required_field}:' line"
            )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("report_path", help="path to project-workspace/<slug>/implementation-report.md")
    args = parser.parse_args()

    errors = []
    validate_report(args.report_path, errors)

    if errors:
        print(f"FAIL: {args.report_path}")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print(f"PASS: {args.report_path}")
    sys.exit(0)


if __name__ == "__main__":
    main()
