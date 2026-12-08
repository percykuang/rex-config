#!/usr/bin/env python3
"""Export / import Rex app preferences that init.lua cannot hold.

Rex keeps appearance settings (theme, font, cursor, tabs, sidebar) in macOS
user defaults (domain com.superlogical.rex), not in init.lua. This script copies
only those keys to and from app-preferences.json, leaving window positions,
server state and everything else alone.

  ./prefs.py export            # current Mac -> app-preferences.json
  ./prefs.py import            # app-preferences.json -> current Mac (quit Rex first)
  ./prefs.py import --dry-run  # print the defaults commands without running them
"""

import json
import plistlib
import subprocess
import sys
from pathlib import Path

DOMAIN = "com.superlogical.rex"
FILE = Path(__file__).resolve().parent / "app-preferences.json"
KEYS = [
    "Workspace.interfaceStyle",
    "Workspace.lightThemeID",
    "Workspace.darkThemeID",
    "Workspace.terminalFontName",
    "Workspace.terminalFontPointSize",
    "Workspace.terminalCursorStyle",
    "Workspace.terminalCursorStyleForced",
    "Workspace.terminalCursorBlinkUsesCustomInterval",
    "Workspace.terminalCursorBlinkIntervalMilliseconds",
    "Workspace.tabStyle",
    "Workspace.tabIconTintMode",
    "Workspace.sidebarPosition",
    "Workspace.sidebarWidth",
    "Workspace.activityGrouping",
]


def read_domain() -> dict:
    out = subprocess.run(
        ["defaults", "export", DOMAIN, "-"], check=True, capture_output=True
    ).stdout
    return plistlib.loads(out)


def export() -> None:
    current = read_domain()
    prefs = {k: current[k] for k in KEYS if k in current}
    FILE.write_text(json.dumps(prefs, indent=2, ensure_ascii=False) + "\n")
    print(f"exported {len(prefs)} keys to {FILE.name}")


def write_args(key: str, value) -> list[str]:
    if isinstance(value, bool):
        flag, text = "-bool", "true" if value else "false"
    elif isinstance(value, int):
        flag, text = "-int", str(value)
    elif isinstance(value, float):
        flag, text = "-float", repr(value)
    elif isinstance(value, str):
        flag, text = "-string", value
    else:
        raise SystemExit(f"{key}: unsupported value type {type(value).__name__}")
    return ["defaults", "write", DOMAIN, key, flag, text]


def import_(dry_run: bool) -> None:
    prefs = json.loads(FILE.read_text())
    unknown = set(prefs) - set(KEYS)
    if unknown:
        raise SystemExit(f"refusing unknown keys: {sorted(unknown)}")
    for key, value in prefs.items():
        args = write_args(key, value)
        if dry_run:
            print(" ".join(args))
        else:
            subprocess.run(args, check=True)
    if not dry_run:
        print(f"imported {len(prefs)} keys; start Rex to apply them")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "export":
        export()
    elif cmd == "import":
        import_(dry_run="--dry-run" in sys.argv[2:])
    else:
        raise SystemExit(__doc__)
