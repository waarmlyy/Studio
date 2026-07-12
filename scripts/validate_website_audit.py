#!/usr/bin/env python3
"""Validate a Website Audit run's acquisition/ bundle and report.md (schema + cross-references)."""
import argparse
import json
import os
import re
import sys
from collections import Counter

SUPPORTED_SCHEMA_VERSION = "1.0"
REQUIRED_META_KEYS = [
    "schema_version", "source_type", "url", "backend", "created_at", "viewports",
    "unavailable_fields",
]
OPTIONAL_FIELDS = {
    "dom.html": "dom",
    "computed-styles.json": "computed-styles",
    "accessibility-tree.json": "accessibility-tree",
    "performance.json": "performance",
    "network.json": "network",
    "console.json": "console",
}


def validate_meta(site_dir, label, errors):
    meta_path = os.path.join(site_dir, "meta.json")
    if not os.path.isfile(meta_path):
        errors.append(f"{label}: meta.json missing")
        return None
    try:
        with open(meta_path, "r", encoding="utf-8") as f:
            meta = json.load(f)
    except json.JSONDecodeError as e:
        errors.append(f"{label}: meta.json is not valid JSON ({e})")
        return None
    for key in REQUIRED_META_KEYS:
        if key not in meta:
            errors.append(f"{label}: meta.json missing required key '{key}'")
    if meta.get("schema_version") != SUPPORTED_SCHEMA_VERSION:
        errors.append(
            f"{label}: meta.json schema_version '{meta.get('schema_version')}' is not supported "
            f"(expected '{SUPPORTED_SCHEMA_VERSION}')"
        )
    return meta


def validate_site_bundle(site_dir, label, errors):
    meta = validate_meta(site_dir, label, errors)
    if meta is None:
        return
    unavailable = set(meta.get("unavailable_fields", []))
    viewports = meta.get("viewports", [])
    if not viewports:
        errors.append(f"{label}: meta.json 'viewports' is empty — at least one viewport must be captured")
    screenshots_dir = os.path.join(site_dir, "screenshots")
    if not os.path.isdir(screenshots_dir):
        errors.append(f"{label}: screenshots/ directory missing")
    else:
        for vp in viewports:
            shot = os.path.join(screenshots_dir, f"{vp}.png")
            if not os.path.isfile(shot):
                errors.append(f"{label}: screenshots/{vp}.png missing")
    for filename, flag in OPTIONAL_FIELDS.items():
        path = os.path.join(site_dir, filename)
        exists = os.path.isfile(path)
        flagged_unavailable = flag in unavailable
        if flagged_unavailable and exists:
            errors.append(f"{label}: {filename} exists but is flagged unavailable in meta.json")
        if not flagged_unavailable and not exists:
            errors.append(f"{label}: {filename} missing and not flagged unavailable in meta.json")


def validate_acquisition(audit_dir, errors):
    acquisition_dir = os.path.join(audit_dir, "acquisition")
    target_dir = os.path.join(acquisition_dir, "target")
    if not os.path.isdir(target_dir):
        errors.append("acquisition/target/ missing")
    else:
        validate_site_bundle(target_dir, "target", errors)
    competitors_dir = os.path.join(acquisition_dir, "competitors")
    if os.path.isdir(competitors_dir):
        for slug in sorted(os.listdir(competitors_dir)):
            site_dir = os.path.join(competitors_dir, slug)
            if os.path.isdir(site_dir):
                validate_site_bundle(site_dir, f"competitors/{slug}", errors)


REQUIRED_REPORT_SECTIONS = ["## Executive Summary", "## Scope & Context", "## Observations", "## Recommendations"]
REQUIRED_PRIORITY_HEADINGS = ["### Critical", "### High", "### Medium", "### Low"]


def split_sections(body):
    sections = {}
    current = None
    buf = []
    for line in body.splitlines():
        if line.startswith("## "):
            if current is not None:
                sections[current] = "\n".join(buf)
            current = line[3:].strip()
            buf = []
        else:
            buf.append(line)
    if current is not None:
        sections[current] = "\n".join(buf)
    return sections


def parse_competitors_included(scope_section):
    m = re.search(r"^-\s+Competitors included:\s*(.+)$", scope_section, re.MULTILINE)
    if not m:
        return None
    value = m.group(1).strip()
    if value.lower() == "none":
        return []
    return [c.strip() for c in value.split(",") if c.strip()]


def parse_observation_ids_and_sources(observations_section, errors):
    ids = set()
    seen = []
    sources = []
    for line in observations_section.splitlines():
        stripped = line.strip()
        m = re.match(r"^-\s+\*\*(OBS-\d{3})\*\*:", stripped)
        if m:
            ids.add(m.group(1))
            seen.append(m.group(1))
        m = re.match(r"^-\s+Source:\s*(.+)$", stripped)
        if m:
            sources.extend(re.findall(r"`([^`]+)`", m.group(1)))
    for oid, count in Counter(seen).items():
        if count > 1:
            errors.append(f"report.md: observation ID '{oid}' is used {count} times — IDs must be unique")
    return ids, sources


def parse_competitor_subsections(observations_section):
    return [
        m.group(1).strip()
        for m in re.finditer(r"^###\s+Competitor:\s*(.+)$", observations_section, re.MULTILINE)
    ]


def parse_recommendation_refs(recommendations_section, errors):
    referenced_ids = set()
    for line in re.findall(r"^-\s+Based on:\s*(.+)$", recommendations_section, re.MULTILINE):
        referenced_ids.update(re.findall(r"OBS-\d{3}", line))

    for heading in REQUIRED_PRIORITY_HEADINGS:
        if not re.search(rf"^{re.escape(heading)}\s*$", recommendations_section, re.MULTILINE):
            errors.append(f"report.md: Recommendations is missing the required '{heading}' heading")

    for finding in re.split(r"^#### ", recommendations_section, flags=re.MULTILINE)[1:]:
        if not re.search(r"^- Confidence:\s*(High|Medium|Low)\s*$", finding, re.MULTILINE):
            errors.append("report.md: a Recommendations finding is missing a valid 'Confidence:' line")
        if not re.search(r"^- Based on:\s*OBS-\d{3}", finding, re.MULTILINE):
            errors.append("report.md: a Recommendations finding is missing a 'Based on:' line")
    return referenced_ids


def validate_report(audit_dir, errors):
    report_path = os.path.join(audit_dir, "report.md")
    if not os.path.isfile(report_path):
        errors.append("report.md missing")
        return
    with open(report_path, "r", encoding="utf-8") as f:
        text = f.read()

    sections = split_sections(text)
    for section in REQUIRED_REPORT_SECTIONS:
        if section[3:].strip() not in sections:
            errors.append(f"report.md missing required section '{section}'")

    scope = sections.get("Scope & Context", "")
    observations = sections.get("Observations", "")
    recommendations = sections.get("Recommendations", "")

    competitors_included = parse_competitors_included(scope)
    if competitors_included is None:
        errors.append("report.md '## Scope & Context' missing a 'Competitors included:' line")
        competitors_included = []

    obs_ids, sources = parse_observation_ids_and_sources(observations, errors)
    competitor_subsections = parse_competitor_subsections(observations)

    for name in competitors_included:
        if name not in competitor_subsections:
            errors.append(
                f"report.md: competitor '{name}' listed in Scope & Context has no matching "
                f"'### Competitor: {name}' subsection in Observations"
            )
    for name in competitor_subsections:
        if name not in competitors_included:
            errors.append(
                f"report.md: '### Competitor: {name}' subsection in Observations has no matching "
                f"entry in Scope & Context's Competitors included"
            )

    for path in sources:
        if not os.path.exists(os.path.join(audit_dir, "acquisition", path)):
            errors.append(f"report.md: observation cites source 'acquisition/{path}' which does not exist")

    referenced_ids = parse_recommendation_refs(recommendations, errors)
    for oid in referenced_ids:
        if oid not in obs_ids:
            errors.append(f"report.md: Recommendations cites '{oid}' which is not defined in Observations")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("audit_dir", help="path to project-workspace/<slug>/audits/<audit-id>/")
    args = parser.parse_args()

    errors = []
    validate_acquisition(args.audit_dir, errors)
    validate_report(args.audit_dir, errors)

    if errors:
        print(f"FAIL: {args.audit_dir}")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print(f"PASS: {args.audit_dir}")
    sys.exit(0)


if __name__ == "__main__":
    main()
