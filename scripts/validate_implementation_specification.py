#!/usr/bin/env python3
"""Validate a Design Architect run's implementation-specification.md.

Checks the Status enum (three closed values), the per-Status required sections
(design spec §16, §17; PROJECT_WORKSPACE_CONTRACT.md's implementation-specification.md
Sections), and a subset of structural completeness rules named explicitly in the design
spec: dual-field Component Decisions, state-variant coverage, and Design Constraints
presence. Structural only -- never a quality judgment (design spec §17); that judgment
belongs exclusively to the Design QA Gate reasoning stage.
"""
import argparse
import os
import re
import sys

VALID_STATUSES = [
    "Insufficient input — returned to Module 3",
    "QA exhausted — escalated to user",
    "Approved — Implementation Specification delivered",
]

CONTENT_SECTIONS = [
    "Design Tokens",
    "Typography System",
    "Color System",
    "Component Decisions",
    "Motion Specification",
    "Interaction Specification",
    "Layout Rules",
    "Responsive Rules",
    "Accessibility",
    "Conversion-Oriented UX Decisions",
    "Block-by-Block Implementation Notes",
    "Content & Microcopy Specification",
    "Asset Requirements",
    "Design Constraints",
]

STATUSES_REQUIRING_CONTENT = {
    "QA exhausted — escalated to user",
    "Approved — Implementation Specification delivered",
}


def validate_spec(spec_path, errors):
    if not os.path.isfile(spec_path):
        errors.append("implementation-specification.md missing")
        return
    with open(spec_path, "r", encoding="utf-8") as f:
        text = f.read()

    if "## Implementation Specification" not in text:
        errors.append(
            "implementation-specification.md missing required section "
            "'## Implementation Specification'"
        )
        return

    m = re.search(r"^-\s+Status:[ \t]*(.+)$", text, re.MULTILINE)
    if not m:
        errors.append("implementation-specification.md missing a 'Status:' line")
        return
    status = m.group(1).strip()
    if status not in VALID_STATUSES:
        errors.append(
            f"implementation-specification.md 'Status: {status}' is not one of the "
            f"three defined values: {', '.join(VALID_STATUSES)}"
        )
        return

    if status == "Insufficient input — returned to Module 3":
        if "## Missing Information" not in text:
            errors.append(
                "implementation-specification.md Status is 'Insufficient input — "
                "returned to Module 3' but is missing '## Missing Information'"
            )
        return

    # QA exhausted or Approved: QA History and all fourteen content sections required.
    if "## QA History" not in text:
        errors.append(
            f"implementation-specification.md Status is '{status}' but is missing "
            f"'## QA History'"
        )

    for section in CONTENT_SECTIONS:
        header = f"## {section}"
        if header not in text:
            errors.append(
                f"implementation-specification.md Status is '{status}' but is missing "
                f"required section '{header}'"
            )

    # Structural checks scoped to Component Decisions, per entry, only if the section exists.
    comp_match = re.search(
        r"## Component Decisions\n(.*?)(?=\n## |\Z)", text, re.DOTALL
    )
    if comp_match:
        comp_text = comp_match.group(1)
        if comp_text.strip():
            entry_matches = list(re.finditer(r"^### .+$", comp_text, re.MULTILINE))
            for i, entry_m in enumerate(entry_matches):
                entry_start = entry_m.start()
                entry_end = (
                    entry_matches[i + 1].start()
                    if i + 1 < len(entry_matches)
                    else len(comp_text)
                )
                entry_heading = entry_m.group(0).strip()
                entry_text = comp_text[entry_start:entry_end]
                if not re.search(r"Ideal source:[ \t]*\S", entry_text):
                    errors.append(
                        "implementation-specification.md '## Component Decisions' "
                        f"entry '{entry_heading}' is missing a populated "
                        "'Ideal source:' label"
                    )
                if not re.search(r"Executable resolution:[ \t]*\S", entry_text):
                    errors.append(
                        "implementation-specification.md '## Component Decisions' "
                        f"entry '{entry_heading}' is missing a populated "
                        "'Executable resolution:' label"
                    )
                if not re.search(r"State variants:[ \t]*\S", entry_text):
                    errors.append(
                        "implementation-specification.md '## Component Decisions' "
                        f"entry '{entry_heading}' is missing a populated "
                        "'State variants:' label"
                    )

    # Design Constraints: at least one explicit "- Do not" line.
    dc_match = re.search(r"## Design Constraints\n(.*?)(?=\n## |\Z)", text, re.DOTALL)
    if dc_match:
        if not re.search(r"^-\s+Do not\b", dc_match.group(1), re.MULTILINE):
            errors.append(
                "implementation-specification.md '## Design Constraints' has no "
                "line starting '- Do not'"
            )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "spec_path", help="path to project-workspace/<slug>/implementation-specification.md"
    )
    args = parser.parse_args()

    errors = []
    validate_spec(args.spec_path, errors)

    if errors:
        print(f"FAIL: {args.spec_path}")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print(f"PASS: {args.spec_path}")
    sys.exit(0)


if __name__ == "__main__":
    main()
