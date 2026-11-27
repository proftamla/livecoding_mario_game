# Milestone 6 — Coins and score

Date: 2026-11-27. Milestone 5 confirmed by the owner; Milestone 6 implemented and tested. Awaiting confirmation before Milestone 7 (enemies).

## Objective and requirements

US-004: collect coins and see progress. Implement FR-006, FR-007 collection/scoring, coin-trigger portion of FR-009, and score portion of FR-014. Each collected coin awards exactly 10 points. Restart-key acceptance under FR-007/FR-012 remains scheduled for Milestone 9; a fresh level already restores its coins and starts at zero.

## Steps and modules

1. Add `src/entities/coin.py`: frozen Coin with AABB bounds, independent of Pygame.
2. Extend `src/levels/definition.py`: immutable coin layout, two ground coins and one above each raised platform. Existing custom definitions default to no coins.
3. Extend `src/levels/level.py`: own remaining coins and score; collect overlapping coins, remove them, award 10 each. All overlaps are processed together without skipping adjacent coins.
4. Call collection after solid physics in `src/game/game.py`, on each fixed update.
5. Draw remaining coins and score in `src/ui/renderer.py`; drawing never changes collection state. VS Code launch name and window label identify Milestone 6.
6. Add focused tests and a native-window check, then update documentation and stop for review.

## Design decision

Coins are immutable values. Removing them from the runtime level tuple records collection, so no separate collected flag or duplicate coin value is needed. COIN_POINTS in config is the single scoring rule. A fresh Level gets the original immutable tuple and its own score; changing one run does not mutate the blueprint or another run. Level temporarily owns score until the later session/state work justifies introducing GameSession. This keeps the current code small while retaining the approved separation of rules and rendering.

AABB overlap is a trigger, not a solid collision. Edge tangency alone does not collect; visible overlap does. Coin geometry is 20×24 pixels and movement per fixed step is 2.5 pixels horizontally and at most 7.5 vertically, so the current layout and speed do not skip a coin. Future faster projectiles or tiny triggers may need swept trigger queries.

## Run and demonstrate

From the repository root:

```sh
.venv/bin/python -m src.main
.venv/bin/python -m pytest -q
.venv/bin/python -m tools.check_milestone6_native
```

In VS Code select **Platform Adventure — Milestone 6**, then F5. Move with A/D or arrows; Space jumps. Walk right to collect a ground coin, jump right from approximately X=620 to collect the platform coin, then explore left. All four coins total 40 points. Exit and launch again to begin a fresh run. No R restart or victory state has been added.

For teaching, inspect Coin, Level.collect_coins, Game.update and Renderer.draw in that order. A breakpoint in collect_coins shows the remaining tuple and score changing together. Interactive debugger stepping remains a manual check.

## Validation and approval gate

82 automated tests pass. Five native Cocoa stages verify all four coins using normal scripted movement, score increments, stable final score and clean exit. No fixture teleports used. [Results](../testing/milestone-6-results.md). No new dependencies. Do not begin Milestone 7 until owner confirmation.

## Owner review

Milestone 6 confirmed on 2026-11-27; Milestone 7 authorized. Original gate above is historical.
