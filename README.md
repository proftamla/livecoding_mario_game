# Meadow Run — Python Platform Adventure

A complete single-level 2D platform adventure built with Python and Pygame during an educational SDLC livecoding project. All **12 milestones were confirmed by the project owner**. Requirements, design decisions, UML, test evidence and original artwork are included.

![Meadow Run](docs/screenshots/milestone-12-meadow.png)

Run and jump across grassy platforms, collect four coins, avoid or shoot the patrolling beetle, and reach the green flag. Start with three health points; enemy contact grants one second of immunity after damage. Falling into the left pit costs health and respawns you if health remains. Coins award 10 points each and are optional for victory. Both game over and victory freeze gameplay; restart restores the full level.

## Quick start

Verified target: **macOS ARM64, Python 3.13.5, Pygame Community Edition 2.5.8 (SDL 2.32.10)**. Install Python 3.13, Git and Visual Studio Code, then:

```sh
git clone https://github.com/proftamla/livecoding_mario_game.git
cd livecoding_mario_game
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m src.main
```

On the original development machine, `/opt/anaconda3/bin/python3 -m venv .venv` is the verified alternative to `python3.13 -m venv .venv`. Runtime-only installation uses `requirements.txt`. Additional Python versions, Windows and Linux have not been certified. The game is a **desktop window**, not a browser game; it needs no server or network connection. All artwork ships in this repository.

## Runtime upgrade from earlier milestones

Final QA selected `pygame-ce==2.5.8` after the original Pygame 2.6.1 wheel crashed during a long native soak on this Mac. It uses the same `import pygame` API. Fresh virtual environments need only the pinned requirements above. For an existing milestone environment:

```sh
python -m pip uninstall -y pygame
python -m pip install -r requirements-dev.txt
```

Do not install pygame and pygame-ce together; both provide the pygame module. See [ADR-009](docs/architecture/adr/009-native-runtime-compatibility.md) and [final QA](docs/testing/final-qa.md). Historical milestone evidence records the earlier runtime.

## Controls

Click the game window to focus it.

| Key | Action |
|---|---|
| A/D or Left/Right arrows | Move and face left/right |
| Space | Jump while grounded |
| F | Fire one shot in the last movement direction; 0.25-second cooldown |
| R | Restart after game over or victory |
| Escape or window close | Exit |

Shots stop at the nearest solid/enemy hit. One shot defeats one enemy without bonus score. Holding Space or F does not repeat the action. Focus loss clears held input. The dark left-edge gap is a pit; distant landscape is decorative scenery.

## Run, test and debug

From the repository root, without activating the environment:

```sh
.venv/bin/python -m src.main
.venv/bin/python -m pytest -q
.venv/bin/python -m pip check
```

Tests use a dummy SDL display. To run the native scripted review check on macOS:

```sh
.venv/bin/python -m tools.check_milestone12_native
```

The full release soak takes 15 minutes and requires a native display:

```sh
.venv/bin/python -m tools.check_final_native
```

Open the repository folder in VS Code (`code .`). Install its recommended Python/Python Debugger/Pylance extensions, select `.venv/bin/python`, and choose **Platform Adventure — Milestone 12** in Run and Debug. F5 starts; F10 steps over; F11 steps into; Shift+F5 stops. Breakpoints in `Game.update`, `CollisionManager.move_and_resolve` and `ProjectileSystem.step` expose the main rules. The Testing panel discovers pytest. Interactive debugger stepping remains a manual verification item.

## Internal documentation website

The optional read-only handbook provides searchable requirements, explanations, rendered UML, portrait-friendly zoom/focus viewers, decisions and test evidence. Node/npm are needed only for this viewer, not the game:

```sh
npm ci --prefix documentation
python3 documentation/serve.py
```

Open http://127.0.0.1:8765. The server binds only to the local loopback interface and reads Markdown directly from the project. No CDN or online account is required at runtime.

## Project map

```text
src/
  main.py                 Entry point
  game/                   Loop, timing, state and configuration
  entities/               Player, platform, coin, enemy, goal and projectile
  levels/                 Immutable level blueprint and fresh runtime state
  systems/                Input, geometry, collision, physics, damage, shooting
  ui/                     Renderer, cached artwork and HUD
assets/                   Original PNG artwork, provenance and exact prompts
tests/                    Automated unit/integration/lifecycle checks
tools/                    Scripted native verification tools
docs/                     Requirements, architecture, UML, milestones and evidence
documentation/            Optional local handbook website
.vscode/                  Interpreter, debugger and test configuration
```

- [Requirements and acceptance](docs/requirements/phase-1-requirements.md)
- [Current architecture](docs/architecture/overview.md) and [ADRs](docs/architecture/adr/README.md)
- [UML diagrams](docs/uml/README.md)
- [Requirements-to-tests mapping](docs/testing/verification-plan.md)
- [Final QA report](docs/testing/final-qa.md)
- [Milestone 12 and earlier implementation records](docs/implementation/milestone-12.md)
- [Artwork provenance and exact generation prompts](assets/README.md)
- [Development workflow and approvals](docs/development-workflow.md)

## Validation and remaining limits

The automated suite, clean environment setup, native gameplay, performance and reliability results are recorded in the [final QA report](docs/testing/final-qa.md). Automated input is identified separately from physical keyboard usability and debugger checks. Original generated artwork is stored locally; no franchise assets were downloaded. Sound, scrolling, additional levels, persistence and multiplayer are outside this delivered version.

## Roadmap

All 12 implementation milestones confirmed → final QA and GitHub publication → owner acceptance and any future enhancements. Historical milestone reports preserve the state and limitations at the time each milestone was reviewed.
