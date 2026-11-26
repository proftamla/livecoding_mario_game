# Python Platform Adventure — livecoding_mario_game

Educational Python/Pygame platform adventure developed systematically through the SDLC.

## Current status

Phase 1 was approved on 2026-11-26. Phase 2 architecture and UML are documented and awaiting approval. No game code has been implemented.

- [Phase 1 requirements](docs/requirements/phase-1-requirements.md)
- [Phase 2 review and architecture](docs/architecture/README.md)
- [Architecture overview](docs/architecture/overview.md)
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

Open http://127.0.0.1:8765. This runs the documentation viewer; game implementation still awaits Phase 2 approval.

## Technology

Python, Pygame, Visual Studio Code, Git, GitHub. The execution target is a local desktop window, not a browser or localhost server.

## Open in VS Code

Open this repository folder using File → Open Folder, or run `code .` from its directory.

## Setup, running, debugging and testing

Application commands, dependency versions, virtual-environment instructions and debugging configuration will be added during the approved implementation phase. There is currently no runnable game or test suite.

## Next step

Review and explicitly approve Phase 2 before Milestone 1: project setup and game window. Implement one milestone at a time, verify it, and wait for confirmation before the next.

## Roadmap

Requirements → architecture and UML → incremental implementation → QA → local execution verification → documentation completion → GitHub readiness.

## Known issues and screenshots

No implementation exists yet, so runtime behavior and screenshots are not available.
