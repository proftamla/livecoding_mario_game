"""Verify timing outcomes independently of real clock speed or drawing."""

import pytest

from src.game.config import FIXED_DT, MAX_FRAME_SECONDS, MAX_UPDATES_PER_FRAME
from src.game.game import Game
from src.game.timing import FixedStepTimer
from src.ui.renderer import Renderer


@pytest.mark.parametrize("render_rate", [30, 60, 144])
def test_one_second_has_same_update_count_at_different_render_rates(render_rate):
    calls = []
    timer = FixedStepTimer()
    for _ in range(render_rate):
        timer.advance(1 / render_rate, calls.append)
    assert len(calls) == 120
    assert calls == [FIXED_DT] * 120
    assert timer.accumulator == pytest.approx(0, abs=1e-10)


def test_fractional_time_is_carried_into_next_frame():
    calls = []
    timer = FixedStepTimer()
    assert timer.advance(FIXED_DT * 0.5, calls.append) == 0
    assert timer.advance(FIXED_DT * 0.5, calls.append) == 1
    assert calls == [FIXED_DT]


def test_long_stall_is_capped_and_does_not_leave_a_catch_up_backlog():
    calls = []
    timer = FixedStepTimer()
    timer.advance(5.0, calls.append)
    assert len(calls) == MAX_UPDATES_PER_FRAME
    assert sum(calls) == pytest.approx(MAX_FRAME_SECONDS)
    assert timer.advance(0, calls.append) == 0
    assert timer.advance(FIXED_DT, calls.append) == 1


@pytest.mark.parametrize("elapsed", [-1, float("nan"), float("inf")])
def test_invalid_elapsed_time_is_rejected(elapsed):
    with pytest.raises(ValueError):
        FixedStepTimer().advance(elapsed, lambda dt: None)


def test_updates_do_not_require_drawing_or_window_initialization():
    game = Game(Renderer())
    game.process_frame(1 / 60, fps=60)
    assert game.stats.frame_count == 1
    assert game.stats.update_count == 2
    assert game.stats.simulation_seconds == pytest.approx(1 / 60)
    assert game.stats.fps == 60
