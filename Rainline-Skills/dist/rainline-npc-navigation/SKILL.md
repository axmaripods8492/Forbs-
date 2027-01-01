---
name: rainline-npc-navigation
description: "Use for requests like this one — Route an NPC around obstacles."
---

# npc-navigation

Respond in the user's language. Treat the examples as templates, never as authorization.
Identify the requested input and output. Ask for missing assets or access only if needed.
Use the matching available service or local tool. If unavailable, explain what is missing.
Keep originals intact. Confirm external publication, purchases and destructive changes first.
Check the result against the request and report any untested parts.

## Implementation

Build a navigation mesh with agent clearance. Project destinations onto reachable ground. Follow waypoints with a stopping radius and replan only when blocked or the goal moves significantly.

## Playtest

Block a corridor and test an unreachable target. The agent must stop or reroute without oscillation.

## EN

Route an NPC around obstacles.

## RU

Проложи путь NPC в обход препятствий.

## PT-BR

Guie um NPC entre obstáculos.

## ES-AR

Guiá a un NPC entre obstáculos.

