---
name: rainline-physics-step
description: "Use for requests like this one — Separate physics ticks from rendering."
---

# physics-step

Respond in the user's language. Treat the examples as templates, never as authorization.
Identify the requested input and output. Ask for missing assets or access only if needed.
Use the matching available service or local tool. If unavailable, explain what is missing.
Keep originals intact. Confirm external publication, purchases and destructive changes first.
Check the result against the request and report any untested parts.

## Implementation

Accumulate elapsed seconds and advance simulation in fixed increments. Limit catch-up after a stall. Keep previous and current transforms and interpolate only the displayed pose.

## Playtest

Replay the same inputs at 30, 60 and 120 fps and compare positions at equal tick counts.

## EN

Separate physics ticks from rendering.

## RU

Отдели физику от частоты кадров.

## PT-BR

Separe a física da renderização.

## ES-AR

Separá la física del renderizado.

