#!/usr/bin/env python3
"""Validate all persona YAML files against the published schema."""

import json
import sys
from pathlib import Path

import jsonschema
import yaml


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "persona.schema.json"
LIBRARY_PATH = ROOT / "library"


def validate_personas() -> int:
    with SCHEMA_PATH.open(encoding="utf-8") as f:
        schema = json.load(f)

    errors: list[str] = []
    seen_ids: dict[str, Path] = {}
    yaml_files = sorted(LIBRARY_PATH.rglob("*.yaml"))
    if not yaml_files:
        errors.append("library: no persona YAML files found")

    for yaml_file in yaml_files:
        display_path = yaml_file.relative_to(ROOT)
        print(f"Validating {display_path}...")
        try:
            with yaml_file.open(encoding="utf-8") as f:
                persona = yaml.safe_load(f)

            jsonschema.validate(persona, schema)
            persona_id = persona["id"]
            if persona_id in seen_ids:
                errors.append(
                    f"{display_path}: duplicate id {persona_id!r}; "
                    f"first used by {seen_ids[persona_id].relative_to(ROOT)}"
                )
            else:
                seen_ids[persona_id] = yaml_file
            print("  Valid")
        except (OSError, yaml.YAMLError, jsonschema.ValidationError) as exc:
            errors.append(f"{display_path}: {exc}")
            print(f"  Invalid: {exc}")

    if errors:
        print("\nValidation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("\nAll personas valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(validate_personas())
