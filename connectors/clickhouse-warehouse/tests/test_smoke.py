"""Smoke tests for the clickhouse-warehouse connector package."""

import json
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]


def test_manifest_is_readable():
    manifest = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
    assert isinstance(manifest, dict)
    assert manifest.get("name")


def test_readme_is_present():
    assert (PACKAGE / "README.md").read_text(encoding="utf-8").strip()
