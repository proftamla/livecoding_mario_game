# Final QA and publication

Date: 2026-11-27. All 12 milestones owner-confirmed. **Final local QA completed successfully within the verified single-process macOS workflow.** Owner authorized publishing the complete source, assets and documentation to [proftamla/livecoding_mario_game](https://github.com/proftamla/livecoding_mario_game).

## Results

| Check | Result |
|---|---|
| Automated unit/integration/lifecycle/presentation suite | **187 passed** |
| Fresh tracked checkout and new Python virtual environment | Pinned requirements installed; **187 passed**, art loaded and native run succeeded |
| Isolated fresh-checkout native run | 65.05 seconds, 18 resets, 59.37 FPS over a 60-second sample, clean exit |
| Full isolated automated soak | **900.06 seconds**, **254 resets**, 127 wins and 127 game overs, clean exit |
| Performance acceptance | **59.36 average FPS** over 60.01 seconds; passes minimum 55 FPS / target 60 |
| Runtime dependency integrity / source compilation | pip check, compileall and Git whitespace checks passed |
| Documentation dependency installation | Clean npm ci succeeds |
| npm advisory audit | **0 vulnerabilities** with Mermaid 12.4.0, DOMPurify 3.5.0, Marked 15.0.12 |
| Browser handbook | 14 current implementation UML diagrams, no rendering errors; search and portrait zoom/focus controls pass |
| Documentation routes/file links | No broken checked Markdown links; protected root/.git/traversal routes return 404 |
| Repository contents | No configured credential-pattern matches in tracked text/history; no committed venv/node_modules or files over 10 MB |

## Environment and reproducibility

Reference hardware: Mac16,8 ARM64, 48 GiB RAM; macOS 26.5, Python 3.13.5, Pygame Community Edition 2.5.8 / SDL 2.32.10. Runtime/art baseline is commit 413704c. Final QA adds release tests, diagnostic tools, reconciled documentation and viewer dependency fixes without changing gameplay rules. The final runtime dependency is pygame-ce rather than the legacy pygame wheel (ADR-009).

Fresh setup used an archive of tracked project files in a separate directory, a newly created virtual environment and requirements-dev.txt. The selected runtime was installed from the final requirements in a fresh independent checkout before its 187-case run. Native setup verification completed after installation. No additional platform compatibility is claimed.

Commands from the repository root:

```sh
.venv/bin/python -m pytest -q
.venv/bin/python -m pip check
.venv/bin/python -m compileall -q src tools
.venv/bin/python -m tools.check_final_native
.venv/bin/python -m tools.check_documentation
.venv/bin/python -m tools.audit_repository
npm ci --prefix documentation
npm audit --prefix documentation --omit=dev
```

The soak alternates normal movement/shooting to victory with three falls to game over, checks frozen terminal values and fresh-run invariants, and repeats for at least 15 wall-clock minutes. It uses a deterministic InputFrame controller with the real native display, Game loop and renderer, so desktop focus changes cannot stop the automated route. It does not certify physical keyboard handling. SDL event translation, repeat/focus behavior and native posted-key routes have separate unit/integration and milestone evidence.

## Evidence

- [Full native soak](final-native-results.json)
- [Fresh-checkout native result](final-fresh-native-results.json)
- [npm advisory audit](final-npm-audit.json)
- [Repository/history pattern audit](final-repository-audit.json)
- [HTTP route and Markdown link results](final-documentation-results.json)
- [Browser and portrait verification](../../documentation/VERIFICATION.md)
- [Functional/non-functional traceability](verification-plan.md)
- [Milestone 12 native/screenshots](milestone-12-results.md)

![Final native QA scene capture](../screenshots/final-qa-native.png)

The image is a Pygame surface capture, not a desktop screenshot. Exact generation prompts and local source PNGs are documented in the [artwork provenance](../implementation/artwork-provenance.md).

## Findings and retained attempts

**QA-DOC-001 — outdated viewer dependencies (high advisory severity).** Expected no known advisory findings before publication; npm audit initially reported 10 affected packages (8 high, 1 moderate, 1 low). Root cause: older pinned Mermaid/DOMPurify dependency tree. Updated to Mermaid 12.4.0 / DOMPurify 3.5.0 and regenerated the lockfile. Regression evidence: clean npm ci, zero audit findings, all 14 diagrams plus search/portrait controls verified. Resolved.

**QA-HARNESS-002 — focus-sensitive unattended movement (diagnostic limitation).** A posted-SDL soak lost held movement and stalled after intentional focus clearing; a separate fresh native route also stopped while unfocused. Expected uninterrupted unattended control, actual input correctly cleared on focus loss. The long soak now uses explicit test InputFrames; real keyboard translation remains separately tested. [First soak attempt](final-native-attempt1.json) and [fresh route attempt](final-fresh-native-attempt1.json) are retained, not counted as passes.

**QA-NATIVE-003 — concurrent native display error (cause unconfirmed).** A run with two simultaneous native Pygame processes encountered `pygame.error: Blit combination not supported` after 50 resets. [Attempt record](final-native-attempt2.json) retains the failure and its concurrent context. No production fix or root cause is claimed. The final selected CE configuration later passed sequential isolated verification in both a fresh checkout and the complete 15-minute run. Multi-instance native operation is not certified; the verified workflow uses one game process at a time.

**QA-NATIVE-004 — legacy runtime SIGSEGV (high, release configuration corrected).** The isolated legacy Pygame 2.6.1 / SDL 2.28.4 run exited with code 139 after 190 logged resets, before 15 minutes. The macOS report identifies EXC_BAD_ACCESS/SIGSEGV in pgSurface_Blit. [Attempt record](final-native-attempt3.json) retains that failure. The exact low-level cause is not established. Tested Pygame Community Edition 2.5.8 / SDL 2.32.10 in a separate environment: all 187 tests, the complete 15-minute soak, performance sample and final fresh-install native check passed. The release now pins this Pygame-compatible runtime, with no gameplay-code rewrite. Legacy 2.6.1 is not certified on this Mac. [ADR-009](../architecture/adr/009-native-runtime-compatibility.md), [candidate soak evidence](final-ce-native-results.json).

## Manual limits and publication

Physical keyboard/window-button usability, a formal new-player study and interactive VS Code breakpoint stepping are not certified by automated input. Owner confirmed each milestone including the polished interface. The verified target is macOS ARM64/Python 3.13.5; Windows/Linux and other interpreter versions remain untested. No sound, scrolling, extra levels, persistence or multiplayer were added. Pattern scanning and npm audit are scoped checks, not a guarantee against every possible security issue.

GitHub destination is the public main branch of the owner's specified repository, authenticated as proftamla. Publication uses a normal fast-forward push, preserving the milestone history. Post-push verification compares remote main with local HEAD and confirms both original PNG assets are in the remote tree. No hosted web deployment or binary package is implied; the desktop game and local documentation run from the cloned repository.
