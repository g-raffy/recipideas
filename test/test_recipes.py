import json
import yaml
from jsonschema import validate, ValidationError, SchemaError
from pathlib import Path
from unittest import TestCase


def validate_recipe(recipe_file_path: str):

    # 1. Load YAML file
    yaml_file = Path(recipe_file_path)
    with open(yaml_file, "r", encoding="utf-8") as f:
        yaml_data = yaml.safe_load(f)  # Returns a Python dict

    # 2. Load JSON Schema file
    schema_file = Path("orf/schema.json")
    with open(schema_file, "r", encoding="utf-8") as f:
        schema = json.load(f)

    # 3. Validate
    try:
        validate(instance=yaml_data, schema=schema)
        print(f"✅ {recipe_file_path} is valid against the schema!")
    except ValidationError as e:
        print(f"❌ {recipe_file_path} has a validation error:\n{e.message}")
        print(f"Path: {e.absolute_path}")
    except SchemaError as e:
        print(f"❌ {recipe_file_path} has a schema error:\n{e.message}")


class UnitTest(TestCase):

    def test_recipes(self):
        for recipe_file in Path("recipes").rglob("*.yaml"):
            validate_recipe(recipe_file)
