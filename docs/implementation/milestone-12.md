# Milestone 12 — UI improvements and game polish

Date: 2026-11-27. Owner confirmed Milestone 11 and requested characters/scenes resembling a finished classic platform game. Implemented and locally tested; **stop for owner review**. This milestone does not authorize deployment or publication.

## Objective and scope

Polish FR-014 and usability/readability: replace placeholder rectangles with an original human explorer and animated beetle, an illustrated meadow scene, grassy brick terrain, spinning coins, a finish door/flag, glowing shots, hearts and readable outcome cards. Gameplay dimensions, movement, collision, scoring, damage, shooting and state rules remain unchanged. This is a single-screen, single-level desktop game. Additional levels, scrolling, music and audio are not introduced in this milestone.

## Steps and affected modules

1. Use the built-in image_gen tool to generate original background art and a transparent six-cell sprite atlas. Copy selected PNGs into `assets/images/`, not a generation-only cache. [Artwork provenance and exact prompts](artwork-provenance.md).
2. `src/ui/art.py`: load/cache images and bundled fonts once per display; split the 3×2 atlas, trim transparent cell margins and scale to the existing 40×56 player / 36×32 enemy dimensions. Select idle/run/jump poses and flip by facing. Animate coins/enemies and flag using simulation seconds.
3. Draw grassy terrain from the exact existing platform rectangles; clearly darken the left-edge pit. Decorative hills, trees and cottages remain background scenery.
4. `src/ui/hud.py`: compact score/coins/hearts/goal HUD, controls footer, immunity indicator, victory/game-over cards and keyboard restart prompt. Remove developer FPS/position text from the normal game screen; diagnostics data remains in LoopStats for tests/tools.
5. `src/ui/renderer.py`: compose background, terrain, goal, coins, enemies, shots, player and HUD without changing game state. Cache is rebuilt when a new display is created; an in-game restart reuses resources. Update window and VS Code milestone labels.
6. Adapt existing renderer probe subclasses to call the new base initializer; test presentation behavior and run a native end-to-end check. Capture all review images, update docs/UML and leave the game open.

## Design decisions

Original generated artwork provides the familiar bright platform-adventure feel without depending on downloaded franchise art or an asset server. All PNGs ship with the project; only Pygame is needed at runtime. Terrain, hearts, coins and the flag are code-drawn, so they scale consistently and remain easy to teach. [ADR-008](../architecture/adr/008-artwork-and-presentation.md).

Animation uses `LoopStats.simulation_seconds`, not wall time. Victory/game-over therefore freeze the world and animation together. Player immunity adds a warm outline and a soft opacity pulse; numeric immunity remains visible. Cached resources avoid repeated image/font loads. Runtime sprite cropping is atlas decoding, not editing the original art files. Missing/malformed files raise a clear load error rather than silently hiding missing release assets.

## Run and review

```sh
.venv/bin/python -m src.main
.venv/bin/python -m pytest -q
.venv/bin/python -m tools.check_milestone12_native
```

VS Code: **Platform Adventure — Milestone 12**, F5. Click the window. A/D or arrows move, Space jumps, F shoots, R restarts after game over/victory, Escape exits. Try turning, running, jumping, immunity, shooting the beetle, reaching the flag, and falling into the pit. Confirm clear health/score feedback and that restart restores the original scene.

## Evidence and gate

180 automated tests and all 11 native check stages passed. [Results and screenshots](../testing/milestone-12-results.md). The native check posts SDL events; physical keyboard/window controls and debugger stepping remain manual review items. Owner confirmation, broader final QA/compatibility checks and GitHub/publication readiness remain separate work. No further phase begins until review.

## Owner review

Milestone 12 confirmed on 2026-11-27. Owner authorized final QA, documentation completion and pushing the complete game/assets to proftamla/livecoding_mario_game. Original status above is historical.
