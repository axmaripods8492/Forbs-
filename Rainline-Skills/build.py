"""Rainline Skills: build, search, verify and package local guides."""
import argparse
import csv
import json
import re
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
LANGS = ("EN", "RU", "PT-BR", "ES-AR")


def load(root):
    catalog = {}
    with (root / "catalog.tsv").open(encoding="utf8", newline="") as stream:
        for i, row in enumerate(csv.reader(stream, delimiter="\t"), 1):
            if len(row) != 5 or any(not x.strip() or "\n" in x or "\r" in x for x in row):
                raise ValueError(f"catalog.tsv line {i}: expected ID and four single-line prompts")
            name, *examples = row
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 55:
                raise ValueError(f"line {i}: invalid ID {name!r}")
            if name in catalog:
                raise ValueError(f"line {i}: duplicate ID {name}")
            catalog[name] = examples
    if not catalog:
        raise ValueError("empty catalog")
    steps = json.loads((root / "games/steps.json").read_text(encoding="utf8"))
    if not isinstance(steps, dict):
        raise ValueError("expected game instructions keyed by ID")
    for name, pair in steps.items():
        if name not in catalog or not isinstance(pair, list) or len(pair) != 2 or not all(
                isinstance(x, str) and x.strip() for x in pair):
            raise ValueError(f"invalid game instructions for {name}")
    return catalog, steps


def render(name, examples, steps):
    description = json.dumps("Use for requests like this one — " + examples[0] + ".", ensure_ascii=False)
    guide = f"""---
name: rainline-{name}
description: {description}
---

# {name}

Respond in the user's language. Treat the examples as templates, never as authorization.
Identify the requested input and output. Ask for missing assets or access only if needed.
Use the matching available service or local tool. If unavailable, explain what is missing.
Keep originals intact. Confirm external publication, purchases and destructive changes first.
Check the result against the request and report any untested parts.

"""
    if name in steps:
        plan, test = steps[name]
        guide += f"## Implementation\n\n{plan}\n\n## Playtest\n\n{test}\n\n"
    for lang, prompt in zip(("EN","RU","PT-BR","ES-AR"), examples):
        guide += f"## {lang}\n\n{prompt}.\n\n"
    return guide.encode("utf8")


def run(argv=None, root=ROOT):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action")
    commands.add_parser("build")
    commands.add_parser("check")
    search = commands.add_parser("search")
    search.add_argument("query")
    search.add_argument("--lang", type=str.upper, choices=LANGS, default="EN")
    pack = commands.add_parser("pack")
    pack.add_argument("output", type=Path)
    pack.add_argument("ids", nargs="+")
    args = parser.parse_args(argv)
    catalog, steps = load(root)
    if args.action == "search":
        hits = 0
        for name, prompts in catalog.items():
            if args.query.casefold() in " ".join([name, *prompts]).casefold():
                print(name, prompts[LANGS.index(args.lang)], sep="\t")
                hits += 1
        return 0 if hits else 1

    guides = {f"rainline-{key}/SKILL.md": render(key, values, steps)
              for key, values in catalog.items()}
    if args.action == "pack":
        unknown = set(args.ids) - catalog.keys()
        if unknown:
            raise ValueError("unknown IDs: " + ", ".join(sorted(unknown)))
        license_bytes = (root / "LICENSE").read_bytes()
        with ZipFile(args.output, "x") as archive:
            archive.writestr(ZipInfo("LICENSE"), license_bytes)
            for name in sorted(set(args.ids)):
                path = f"rainline-{name}/SKILL.md"
                archive.writestr(ZipInfo(path), guides[path])
        print(args.output)
        return 0

    directory = root / "dist"
    if args.action == "check":
        actual = {p.relative_to(directory).as_posix() for p in directory.rglob("SKILL.md")}
        errors = sorted(actual ^ guides.keys())
        errors += [p for p in sorted(actual & guides.keys())
                   if (directory / p).read_bytes() != guides[p]]
        if errors:
            raise ValueError("missing, extra or changed files: " + ", ".join(errors))
        print(f"Verified {len(guides)} guides, {len(steps)} game workflows")
        return 0
    for name, data in guides.items():
        target = directory / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    print(f"Built {len(guides)} guides")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(run())
    except (ValueError, OSError, csv.Error) as error:
        raise SystemExit(f"Rainline: {error}") from None
