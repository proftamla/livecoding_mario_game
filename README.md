# Python Platform Adventure — livecoding_mario_game

Educational Python/Pygame platform adventure developed systematically through the SDLC.

## Current status

Phase 1 and Phase 2 approved on 2026-11-26. **Milestone 1 confirmed. Milestone 2 implements the timed game loop and awaits confirmation before Milestone 3.**

The application opens a 960×540 Pygame window with live frame/update counts, simulated time, FPS and a loop activity marker. Escape/close exits. Player controls and gameplay are not implemented yet.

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

Open http://127.0.0.1:8765. This runs the documentation viewer; Milestone 2 awaits confirmation before Milestone 3.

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

Escape or the window close button exits. Milestone 2 displays live loop diagnostics; there is no player control yet.

Run tests:

```sh
.venv/bin/python -m pytest -q
.venv/bin/python -m pip check
```

Tests use SDL's dummy display; launching the game normally uses the native desktop display. No localhost server is required for the game.

### VS Code

Open this repository folder. The Python, Python Debugger and Pylance extensions are already installed locally; recommended extensions are listed in `.vscode/extensions.json`.

Use **Python: Select Interpreter** from the Command Palette if necessary and choose `.venv/bin/python`. Open `src/main.py`, choose **Platform Adventure — Milestone 2** in Run and Debug, then press **F5**. The launch configuration explicitly uses `.venv` and the repository working directory.

For debugging, click the gutter beside the `Game(Renderer()).run()` line to set a breakpoint. F5 starts/continues; F10 steps over; F11 steps into; Shift+F5 stops. Interactive breakpoint stepping is documented but not yet manually verified. The Testing panel discovers the pytest suite.

## Next step

Review the timed loop and Milestone 2 results. Confirm Milestone 2 before development begins on Milestone 3: player and keyboard controls.

## Roadmap

Requirements and architecture approved → Milestone 1 confirmed → Milestone 2 review → remaining incremental implementation → full QA → local execution verification → documentation completion → GitHub readiness.

## Known issues and screenshots

No confirmed game defect from the current checks. Physical close/Escape interaction and interactive debugger stepping remain manual review checks; see the results document. Gameplay features remain unimplemented.

![Milestone 2 loop diagnostics](docs/screenshots/milestone-2-loop.png)
