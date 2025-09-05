#!/usr/bin/env python3
"""Validate all persona YAML files against schema."""

import yaml
import json
import jsonschema
from pathlib import Path
import sys

def validate_personas():
    # Load schema
    with open('schemas/persona.schema.json') as f:
        schema = json.load(f)
    
    errors = []
    
    # Validate all YAML files
    for yaml_file in Path('library').rglob('*.yaml'):
        print(f"Validating {yaml_file}...")
        try:
            with open(yaml_file) as f:
                persona = yaml.safe_load(f)
            
            jsonschema.validate(persona, schema)
            print(f"  ✅ Valid")
        except Exception as e:
            errors.append(f"{yaml_file}: {e}")
            print(f"  ❌ Invalid: {e}")
    
    if errors:
        print("\n❌ Validation failed:")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)
    else:
        print("\n✅ All personas valid!")

if __name__ == "__main__":
    validate_personas()
