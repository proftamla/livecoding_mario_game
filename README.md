# Python Platform Adventure — livecoding_mario_game

Educational Python/Pygame platform adventure developed systematically through the SDLC.

## Current status

Phase 1 and Phase 2 approved on 2026-11-26. **Milestones 1–11 confirmed. Milestone 12 adds original artwork, animated characters and polished UI; awaiting owner review.**

The 960×540 Pygame game is now presented as **Meadow Run**, with an original animated human explorer, woodland beetle, illustrated scenery, grassy platforms and a compact HUD. Move with Left/Right or A/D; release to stop. Opposite keys cancel and window boundaries keep the player visible. Escape/close exits. Space jumps while grounded. Solid ground and two raised platforms support landings and block sides/undersides; walking off an edge triggers falling. Four gold coins award 10 points each, once per playthrough. The HUD shows score and coins remaining. A red enemy patrols and reverses. Start with 3 health; contact costs 1 with 1 second immunity. The leftmost 120 pixels are a pit: falls cost 1 and respawn you if health remains, preserving score and coins. Zero health shows GAME OVER; reaching the green flag alive shows YOU WIN. Both freeze gameplay; press R for a fresh run. Coins are optional for winning. F fires in the last movement direction; shots stop at solids and remove the first enemy hit, with no score bonus.

- [Milestone 12 explanation](docs/implementation/milestone-12.md)
- [Milestone 12 verification results](docs/testing/milestone-12-results.md)
- [Artwork provenance and exact prompts](docs/implementation/artwork-provenance.md)
- [Milestone 11 explanation](docs/implementation/milestone-11.md)
- [Milestone 11 verification results](docs/testing/milestone-11-results.md)
- [Milestone 10 explanation](docs/implementation/milestone-10.md)
- [Milestone 10 verification results](docs/testing/milestone-10-results.md)
- [Milestone 9 explanation](docs/implementation/milestone-9.md)
- [Milestone 9 verification results](docs/testing/milestone-9-results.md)
- [Milestone 8 explanation](docs/implementation/milestone-8.md)
- [Milestone 8 verification results](docs/testing/milestone-8-results.md)
- [Milestone 7 explanation](docs/implementation/milestone-7.md)
- [Milestone 7 verification results](docs/testing/milestone-7-results.md)
- [Milestone 6 explanation](docs/implementation/milestone-6.md)
- [Milestone 6 verification results](docs/testing/milestone-6-results.md)
- [Milestone 5 explanation](docs/implementation/milestone-5.md)
- [Milestone 5 verification results](docs/testing/milestone-5-results.md)
- [Milestone 4 explanation](docs/implementation/milestone-4.md)
- [Milestone 4 verification results](docs/testing/milestone-4-results.md)
- [Milestone 3 explanation](docs/implementation/milestone-3.md)
- [Milestone 3 verification results](docs/testing/milestone-3-results.md)
- [Milestone 2 explanation](docs/implementation/milestone-2.md)
- [Milestone 2 verification results](docs/testing/milestone-2-results.md)
- [Milestone 1 explanation](docs/implementation/milestone-1.md)
- [Milestone 1 verification results and limitations](docs/testing/milestone-1-results.md)
- [Requirements](docs/requirements/phase-1-requirements.md)
- [Architecture](docs/architecture/overview.md)
- [UML diagrams](docs/uml/README.md)
- [Architecture Decision Records](docs/architecture/adr/README.md)
- [Verification design](docs/testing/verification-plan.md)
- [Development workflow](docs/development-workflow.md)
- Repository: https://github.com/proftamla/livecoding_mario_game

## Internal documentation website

For a readable handbook with searchable requirements, plain-language explanations and rendered UML, see [website instructions](documentation/README.md).

```sh
npm ci --prefix documentation
python3 documentation/serve.py
```

Open http://127.0.0.1:8765. This runs the documentation viewer; Milestone 12 awaits owner review.

## Technology

Python, Pygame, Visual Studio Code, Git, GitHub. The execution target is a local desktop window, not a browser or localhost server.

## Open in VS Code

Open this repository folder using File → Open Folder, or run `code .` from its directory.

## Setup, running, debugging and testing

Verified locally with Python 3.13.5, Pygame 2.6.1 and pytest 8.3.5 on macOS ARM64. Use Python 3.13 for this setup; the system Python and Python 3.14 have not been verified for this project.

From the repository root, create a virtual environment with your Python 3.13 installation. On this machine the verified command is:

```sh
/opt/anaconda3/bin/python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m src.main
```

On another machine, replace the first command with `python3.13 -m venv .venv` after installing Python 3.13. Runtime-only installation uses `requirements.txt`. Windows setup and compatibility will be verified separately before support is claimed.

To run without activating the environment:

```sh
.venv/bin/python -m src.main
```

Escape or the window close button exits. Use Left/Right or A/D to move; Space jumps while grounded. Click the game window to focus it.

Run tests:

```sh
.venv/bin/python -m pytest -q
.venv/bin/python -m pip check
```

Tests use SDL's dummy display; launching the game normally uses the native desktop display. No localhost server is required for the game.

### VS Code

Open this repository folder. The Python, Python Debugger and Pylance extensions are already installed locally; recommended extensions are listed in `.vscode/extensions.json`.

Use **Python: Select Interpreter** from the Command Palette if necessary and choose `.venv/bin/python`. Open `src/main.py`, choose **Platform Adventure — Milestone 12** in Run and Debug, then press **F5**. The launch configuration explicitly uses `.venv` and the repository working directory.

For debugging, click the gutter beside the `Game(Renderer()).run()` line to set a breakpoint. F5 starts/continues; F10 steps over; F11 steps into; Shift+F5 stops. Interactive breakpoint stepping is documented but not yet manually verified. The Testing panel discovers the pytest suite.

## Next step

Review the character animations, scene, HUD, immunity feedback, shooting and outcome cards. Stop for owner approval before final acceptance and publication work.

## Roadmap

Requirements and architecture approved → Milestones 1–11 confirmed → Milestone 12 review → full QA → local execution verification → documentation completion → GitHub readiness.

## Known issues and screenshots

No confirmed game defect from the current checks. Physical close/Escape interaction and interactive debugger stepping remain manual review checks; see the results document. Final presentation polish and the optional projectile extension are implemented. Sound, scrolling and additional levels are outside this milestone. R restarts from GAME_OVER or WON. The fractional-contact defect found in Milestone 5 is fixed and documented in its results.

![Milestone 12 Meadow Run](docs/screenshots/milestone-12-meadow.png)
