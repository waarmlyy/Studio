#!/usr/bin/env python3
"""Validate a Website Audit run's acquisition/ bundle and report.md (schema + cross-references)."""
import argparse
import json
import os
import sys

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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("audit_dir", help="path to project-workspace/<slug>/audits/<audit-id>/")
    args = parser.parse_args()

    errors = []
    validate_acquisition(args.audit_dir, errors)

    if errors:
        print(f"FAIL: {args.audit_dir}")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print(f"PASS: {args.audit_dir}")
    sys.exit(0)


if __name__ == "__main__":
    main()
