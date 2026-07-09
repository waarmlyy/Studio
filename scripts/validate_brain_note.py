#!/usr/bin/env python3
"""Validate a Studio Brain note or skill reference file's structure."""
import sys
import argparse


def split_frontmatter(text):
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "".join(lines[1:i]), "".join(lines[i + 1:])
    return None, text


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("--type", default=None, help="expected frontmatter 'type:' value")
    parser.add_argument("--keys", default="", help="comma-separated required frontmatter keys")
    parser.add_argument("--sections", default="", help="pipe-separated required '## Heading' strings")
    args = parser.parse_args()

    try:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"FAIL: {args.file}")
        print("  - file does not exist")
        sys.exit(1)

    errors = []
    frontmatter, body = split_frontmatter(text)

    if args.type is not None:
        if frontmatter is None:
            errors.append("Expected a '---' frontmatter block, found none")
            frontmatter = ""
        if f"type: {args.type}" not in frontmatter:
            errors.append(f"Frontmatter missing 'type: {args.type}'")
        for key in [k for k in args.keys.split(",") if k]:
            if f"{key}:" not in frontmatter:
                errors.append(f"Frontmatter missing required key '{key}'")
        search_text = body
    else:
        search_text = text

    for section in [s for s in args.sections.split("|") if s]:
        if section not in search_text:
            errors.append(f"Missing required section '{section}'")

    if errors:
        print(f"FAIL: {args.file}")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print(f"PASS: {args.file}")
    sys.exit(0)


if __name__ == "__main__":
    main()
