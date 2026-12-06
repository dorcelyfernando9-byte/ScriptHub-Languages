#!/usr/bin/env python3
"""Validate ScriptHub locale catalogs against the English source catalog."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LANG_DIR = ROOT / "lang"
BASE = json.loads((LANG_DIR / "en.json").read_text(encoding="utf-8"))
EXPECTED = {section: set(BASE.get(section, {})) for section in ("exact", "prefix", "pattern")}
errors = []

for path in sorted(LANG_DIR.glob("*.json")):
    if path.name == "index.json":
        continue
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path.name}: invalid JSON: {exc}")
        continue

    for section, expected in EXPECTED.items():
        actual = set(data.get(section, {}))
        missing = sorted(expected - actual)
        extra = sorted(actual - expected)
        if missing:
            errors.append(f"{path.name}: {section}: missing {len(missing)} keys")
        if extra:
            errors.append(f"{path.name}: {section}: unexpected {len(extra)} keys")

        for key, value in data.get(section, {}).items():
            if not isinstance(value, str):
                errors.append(f"{path.name}: {section}[{key!r}] is not a string")

if errors:
    print("\n".join(errors))
    sys.exit(1)

print("Locale structure OK: all catalogs match en.json.")
