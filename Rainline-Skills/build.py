"""Build independent skill guides. Requires Python 3.9+."""
import csv
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent
rows = list(csv.reader((root / "catalog.tsv").open(encoding="utf8"), delimiter="\t"))
assert len(rows) == len({row[0] for row in rows}) == 80
for row in rows:
    assert len(row) == 5 and all(x.strip() for x in row)
    assert re.fullmatch("[a-z0-9-]+", row[0])

steps = json.loads((root / "games/steps.json").read_text(encoding="utf8"))
assert len(steps) == 12 and set(steps) <= {row[0] for row in rows}
for name, *examples in rows:
    folder = root / "dist" / ("rainline-" + name)
    folder.mkdir(parents=True, exist_ok=True)
    guide = f"""---
name: rainline-{name}
description: "Use for requests like this one — {examples[0]}."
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
    (folder / "SKILL.md").write_text(guide, encoding="utf8")
print(f"Built {len(rows)} guides")
