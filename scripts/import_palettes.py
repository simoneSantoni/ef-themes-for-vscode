#!/usr/bin/env python3
"""Import Ef theme palettes from a local checkout of upstream ef-themes."""

import argparse
import json
import re
import subprocess
from pathlib import Path


PAIR = re.compile(r"^\s*'?\(+([\w-]+)\s+(?:\"(#[0-9a-fA-F]{6})\"|([\w-]+))\)", re.M)


def section(source: str, start: str, end: str) -> str:
    begin = source.index(start)
    finish = source.find(end, begin + len(start))
    return source[begin : finish if finish >= 0 else None]


def pairs(block: str) -> dict[str, str]:
    return {match.group(1): (match.group(2) or match.group(3)).lower() for match in PAIR.finditer(block)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("upstream", type=Path, help="Path to an ef-themes checkout")
    parser.add_argument("--output", type=Path, default=Path("src/palettes.json"))
    args = parser.parse_args()

    themes = {}
    for path in sorted(args.upstream.glob("ef-*-theme.el")):
        source = path.read_text()
        name = path.name.removesuffix("-theme.el")
        palette = pairs(section(source, f"(defconst {name}-palette-partial", f"(defconst {name}-palette-mappings-partial"))
        mappings = pairs(section(source, f"(defconst {name}-palette-mappings-partial", f"(defcustom {name}-palette-overrides"))
        kind_match = re.search(r"\(modus-themes-theme\s+.*?\n\s*'(light|dark)\s*$", source, re.M | re.S)
        if not palette or not mappings or not kind_match:
            raise ValueError(f"Could not parse {path}")
        themes[name] = {"type": kind_match.group(1), "palette": palette, "mappings": mappings}

    commit = subprocess.run(
        ["git", "-C", str(args.upstream), "rev-parse", "HEAD"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"upstreamCommit": commit, "themes": themes}, indent=2) + "\n")
    print(f"Imported {len(themes)} palettes at {commit}")


if __name__ == "__main__":
    main()
