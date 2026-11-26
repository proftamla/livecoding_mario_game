# Milestone 1 — Project setup and Pygame window

Status: implemented and locally checked; awaiting owner confirmation before Milestone 2.
Date: 2026-11-26. Phase 2 approved by the owner in this chat.

## Objective and requirements

Create a reproducible Python environment and a visible static Pygame window in VS Code. Begin FR-001 (window initialization only) and FR-015 (Escape/window close). FR-001 is not fully accepted yet: level, player, health and score arrive in later milestones. FR-014 has introductory text only, not a completed gameplay HUD.

## Steps performed

1. Checked local macOS/ARM64, Python installations and existing VS Code Python/debugger extensions.
2. Created `.venv` using the installed `/opt/anaconda3/bin/python3` (Python 3.13.5). Installed Pygame 2.6.1 and pytest 8.3.5.
3. Created `src/main.py`, `src/game/{config,game}.py`, and `src/ui/renderer.py` with package markers.
4. Configured `.vscode` for the local interpreter, pytest discovery and F5 module launch.
5. Ran automated lifecycle tests and dependency consistency check.
6. Started the VS Code debug session and ran a separate native display smoke check using Cocoa, not SDL's dummy test driver.
7. Saved test results and the rendered screen; updated documentation and stopped at the milestone gate.

## Design and file placement

| File | Purpose |
|---|---|
| src/main.py | Composition root; builds Game with Renderer and starts only when executed |
| src/game/config.py | Window size/title/colors; no gameplay rules yet |
| src/game/game.py | Initialize display/fonts, wait for events, repaint on exposure, clean up in finally |
| src/ui/renderer.py | Static introductory screen using Pygame’s bundled font; no external assets |
| requirements.txt | Pinned runtime dependency |
| requirements-dev.txt | Runtime requirements plus pinned pytest |
| .vscode/settings.json | Default interpreter and pytest discovery |
| .vscode/launch.json | Debug `src.main` from repository root using `.venv` |
| .vscode/extensions.json | Recommended Python/editor extensions |
| tests/conftest.py | Headless SDL settings for tests only |
| tests/test_window.py | Window startup/exit and cleanup integration checks |

A small event-wait loop is necessary to keep any native window responsive. It blocks while idle, handles close and Escape, and redraws on exposure. Milestone 2 will introduce the timed game loop; no fixed-step accumulator, gameplay update, movement or physics is implemented here.

Only packages needed now are created. Remaining architecture modules will be introduced in their respective milestones. `Game.run` and `Renderer.draw` form the initial slice of the approved design.

## Setup, run and debug

See the root README for commands. Set a breakpoint on `Game(Renderer()).run()` in `src/main.py`, choose **Platform Adventure — Milestone 1** in Run and Debug, then press F5. F10 steps over a line, F11 steps into it, F5 continues and Shift+F5 stops. The launch configuration explicitly chooses `.venv`, even if another Python interpreter was previously selected in VS Code.

The game is a desktop window. The documentation website is a separate localhost application.

## Gate

Wait for the owner to confirm Milestone 1 before implementing Milestone 2. See [verification results](../testing/milestone-1-results.md). No later game features have been implemented.
