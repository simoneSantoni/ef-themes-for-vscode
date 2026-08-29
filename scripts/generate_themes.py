#!/usr/bin/env python3
"""Generate all VS Code Ef themes from the shared template and palettes."""

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PLACEHOLDER = re.compile(r"^\{\{([\w-]+)\}\}([0-9a-fA-F]{2})?$")


def title(name: str) -> str:
    return " ".join(word.capitalize() for word in name.split("-"))


def resolve_role(role: str, theme: dict) -> str:
    seen = set()
    while role not in theme["palette"]:
        if role in seen or role not in theme["mappings"]:
            raise KeyError(f"Unresolved palette role: {role}")
        seen.add(role)
        role = theme["mappings"][role]
    return theme["palette"][role]


def render(value, theme: dict):
    if isinstance(value, str):
        match = PLACEHOLDER.match(value)
        if match:
            return resolve_role(match.group(1), theme) + (match.group(2) or "")
        return value
    if isinstance(value, list):
        return [render(item, theme) for item in value]
    if isinstance(value, dict):
        return {key: render(item, theme) for key, item in value.items()}
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if generated files are stale")
    args = parser.parse_args()
    data = json.loads((ROOT / "src/palettes.json").read_text())
    template = json.loads((ROOT / "src/theme-template.json").read_text())
    output_dir = ROOT / "themes"
    output_dir.mkdir(exist_ok=True)

    expected = set()
    for name, theme in data["themes"].items():
        result = render(template, theme)
        result["name"] = title(name)
        result["type"] = theme["type"]
        path = output_dir / f"{name}-color-theme.json"
        content = json.dumps(result, indent=2) + "\n"
        if args.check:
            if not path.exists() or path.read_text() != content:
                raise SystemExit(f"Stale generated theme: {path.relative_to(ROOT)}")
        else:
            path.write_text(content)
        expected.add(path.name)

    for path in output_dir.glob("ef-*-color-theme.json"):
        if path.name not in expected:
            if args.check:
                raise SystemExit(f"Unexpected generated theme: {path.relative_to(ROOT)}")
            path.unlink()

    manifest_path = ROOT / "package.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["contributes"]["themes"] = [
        {
            "label": title(name),
            "uiTheme": "vs-dark" if theme["type"] == "dark" else "vs",
            "path": f"./themes/{name}-color-theme.json",
        }
        for name, theme in data["themes"].items()
    ]
    manifest_content = json.dumps(manifest, indent=2) + "\n"
    if args.check:
        if manifest_path.read_text() != manifest_content:
            raise SystemExit("Stale generated theme contributions in package.json")
        action = "Checked"
    else:
        manifest_path.write_text(manifest_content)
        action = "Generated"
    print(f"{action} {len(expected)} themes from upstream {data['upstreamCommit']}")


if __name__ == "__main__":
    main()
