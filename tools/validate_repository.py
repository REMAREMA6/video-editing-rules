#!/usr/bin/env python3
"""Repository integrity checks for the Video Editing Rules specification."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_text(relative: str) -> str:
    path = ROOT / relative
    if not path.is_file():
        fail(f"missing required file: {relative}")
    return path.read_text(encoding="utf-8")


def load_json(relative: str) -> dict:
    try:
        return json.loads(read_text(relative))
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON in {relative}: {exc}")


def validate_schema(schema_path: str, sample_path: str) -> None:
    schema = load_json(schema_path)
    sample = load_json(sample_path)
    try:
        Draft202012Validator.check_schema(schema)
    except Exception as exc:  # jsonschema reports several validation exception types
        fail(f"schema meta-validation failed for {schema_path}: {exc}")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(sample), key=lambda err: list(map(str, err.path)))
    if errors:
        details = "\n".join(
            f"  - {'/'.join(map(str, error.path)) or '$'}: {error.message}"
            for error in errors
        )
        fail(f"{sample_path} does not conform to {schema_path}:\n{details}")
    print(f"PASS: {schema_path} passes Draft 2020-12 meta-validation")
    print(f"PASS: {sample_path} conforms to {schema_path}")


def check_markdown_links() -> None:
    markdown_files = sorted(ROOT.rglob("*.md"))
    broken: list[str] = []
    link_pattern = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    for source in markdown_files:
        content = source.read_text(encoding="utf-8")
        for match in link_pattern.finditer(content):
            target = match.group(1).strip().split("#", 1)[0]
            if not target or target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            resolved = (source.parent / target).resolve()
            if not resolved.is_file() and not resolved.is_dir():
                broken.append(f"{source.relative_to(ROOT)} -> {target}")
    if broken:
        fail("broken local Markdown links:\n  - " + "\n  - ".join(broken))
    print(f"PASS: local Markdown links in {len(markdown_files)} files resolve")


def check_registries() -> None:
    registry = read_text("specification/PROPERTY-REGISTRY.md")
    property_ids = re.findall(r"^\|\s*(video\.f\d+\.[a-z0-9_]+)\s*\|", registry, re.M)
    if not property_ids:
        fail("no stable property IDs found")
    if len(property_ids) != len(set(property_ids)):
        fail("duplicate stable property IDs found")
    print(f"PASS: {len(property_ids)} unique stable property IDs")

    references = read_text("research/REFERENCES.md")
    reference_ids = [int(value) for value in re.findall(r"^\| R(\d+) \|", references, re.M)]
    if reference_ids != list(range(1, 41)):
        fail(f"reference IDs must be continuous R01-R40; found {reference_ids}")
    print("PASS: reference register contains continuous R01-R40 entries")

    traceability = read_text("specification/OPEN-QUESTIONS-TRACEABILITY.md")
    question_ids = [int(value) for value in re.findall(r"^\|\s*(\d+)\s*\|", traceability, re.M)]
    if question_ids != list(range(1, 37)):
        fail(f"traceability must contain questions 1-36 exactly once; found {question_ids}")
    print("PASS: all 36 open questions have traceability rows")


def main() -> None:
    validate_schema(
        "schemas/capture-artifact.schema.json",
        "examples/SYNTHETIC-CAPTURE.json",
    )
    validate_schema(
        "schemas/constraint.schema.json",
        "examples/SYNTHETIC-CONSTRAINT.json",
    )
    check_markdown_links()
    check_registries()
    print("All repository integrity checks passed.")


if __name__ == "__main__":
    main()
