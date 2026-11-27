# Milestone 12 — Verification results

Date: 2026-11-27. Python 3.13.5 / Pygame 2.6.1, macOS ARM64. Automated/native checks passed; owner review pending.

## Automated and regression checks

`.venv/bin/python -m pytest -q`: **180 passed**, retaining 171 earlier cases plus nine presentation cases in `tests/test_presentation.py`. `.venv/bin/python -m pip check`: no broken requirements. No runtime dependency added. All existing movement, platform, coin, patrol, health, game-over, victory, shooting and restart checks pass with the new renderer.

Precondition: dummy SDL display and fonts initialized, shipped artwork available, fresh Game. Each parameterized state is a separate case.

| Test ID | Requirements | Steps | Expected | Actual | Status |
|---|---|---|---|---|---|
| TC-M12-001 | FR-014/NFR usability | Load all six atlas cells and inspect alpha/dimensions | Real transparency, four player/two enemy frames normalized to entity size | As expected | Pass |
| TC-M12-002 | NFR modularity/reliability | Render full scene with a shot and compare model snapshots | No gameplay mutation | As expected | Pass |
| TC-M12-003 | NFR performance/maintainability | Draw multiple frames | Reuse artwork/font objects | As expected | Pass |
| TC-M12-004 | FR-011/013/014 | Change frame count at frozen simulation time, then advance animation time | Frozen pixels unchanged; active animation changes | As expected | Pass |
| TC-M12-005a–c | FR-014 | Render play/victory/game over | Complete 960×540 output without error | As expected | Pass |
| TC-M12-006 | NFR reliability | Shut down SDL, create a display, reuse renderer | Rebuild art/font resources safely | As expected | Pass |
| TC-M12-007 | FR-014/NFR usability | Inspect pit/ground presentation | Hazard visually differs from background meadow | As expected | Pass |

Initial integration found two existing test probes bypassed Renderer.__init__, which became necessary for the resource cache. The probes were updated to call super().__init__; the same update was applied to historical native helpers. Production gameplay behavior did not change. Current tests cover cache use and display recreation. Older helper scene expectations are not all recertified by this milestone.

## Native system check

`.venv/bin/python -m tools.check_milestone12_native`: real Cocoa display and fixed-step Game loop, scripted SDL input, no teleports or seeded health/enemies. **All 11 stages passed**: jump pose, landing, right shot, enemy defeat without bonus points, held-F suppression, left shot, cleanup, victory, victory restart, game-over card after three falls, game-over restart. Clean display shutdown.

[Raw results](milestone-12-native-results.json)

![Original meadow scene with explorer, beetle and HUD](../screenshots/milestone-12-meadow.png)

![Native jump pose](../screenshots/milestone-12-jump.png)

![Native projectile](../screenshots/milestone-12-projectile.png)

![Native victory card](../screenshots/milestone-12-victory.png)

![Native game-over card](../screenshots/milestone-12-game-over.png)

Images are Pygame surface captures, not desktop screenshots. Visually reviewed: legible HUD/controls, original character and enemy, distinct pit, grassy collision surfaces, readable outcome cards. No dedicated sustained FPS benchmark was run for this milestone; caching checks and successful native operation do not establish the complete performance acceptance criterion.

## Owner review checklist and limitations

Use physical keys to run/turn/jump/shoot, check health/immunity and scoring, reach the flag, lose health in the pit, and restart from both outcomes. Confirm the visual direction and text readability during the TikTok demonstration. Physical keyboard/window buttons and interactive debugger stepping remain manual checks.

No confirmed unresolved game defect from these checks. Original generated art is documented with exact prompts and shipped locally. No audio, scrolling or extra levels were added. Current verification is macOS ARM64 only. All implementation milestones are now implemented, but owner approval, final acceptance/QA, documentation/publication review and pushing local commits remain separate work. Stop here for review.
