"""Fifteen-minute native soak, 60-second FPS sample and repeated terminal resets.

Uses the real Game loop and renderer with deterministic InputFrame control. This is not a
physical-keyboard usability test. Run: .venv/bin/python -m tools.check_final_native
"""
import json
import argparse
from pathlib import Path
from time import monotonic
import platform
import pygame
from src.game.game import Game
from src.game.state import GameState
from src.ui.renderer import Renderer
from src.systems.input_frame import InputFrame


class SoakInput:
    """Deterministic controller, independent of desktop window focus."""
    def reset(self):
        self.axis = 0
        self.fire = self.restart = False

    def poll(self):
        quit_requested = any(e.type == pygame.QUIT or
            (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE)
            for e in pygame.event.get())
        frame = InputFrame(horizontal=self.axis,fire_pressed=self.fire,
                           restart_pressed=self.restart,quit_requested=quit_requested)
        self.fire = self.restart = False
        return frame


class FinalProbe(Renderer):
    def __init__(self):
        super().__init__()
        self.game = None
        self.started = None
        self.finish_seconds = 900
        self.phase = 'start'
        self.cycles = 0
        self.wins = 0
        self.deaths = 0
        self.samples = []
        self.frames_at_sample_start = None
        self.sample_start = None
        self.sample_end = None
        self.frames_at_sample_end = None
        self.driver = None

    def post(self, kind, key):
        controller = self.game.input_manager
        if key in (pygame.K_d,pygame.K_a):
            controller.axis = (1 if key == pygame.K_d else -1) if kind == pygame.KEYDOWN else 0
        elif kind == pygame.KEYDOWN and key == pygame.K_f:
            controller.fire = True
        elif kind == pygame.KEYDOWN and key == pygame.K_r:
            controller.restart = True

    def draw(self, screen, stats, player, platforms=(), coins=(), score=0, enemies=(), state=None, goal=None, projectiles=()):
        super().draw(screen,stats,player,platforms,coins,score,enemies,state,goal,projectiles)
        now = monotonic()
        if self.started is None:
            self.started = now
            self.driver = pygame.display.get_driver()
            assert self.driver == 'cocoa'
        elapsed = now-self.started
        if elapsed >= 2 and self.sample_start is None:
            self.sample_start,self.frames_at_sample_start = now,len(self.samples)
        self.samples.append(now)
        if self.sample_start is not None and self.sample_end is None and now-self.sample_start >= 60:
            self.sample_end,self.frames_at_sample_end = now,len(self.samples)
            print(json.dumps({'performance_60s_fps':self.average_fps()}),flush=True)
        if elapsed >= self.finish_seconds and self.cycles >= 10:
            pygame.image.save(screen,'docs/screenshots/final-qa-native.png')
            pygame.event.post(pygame.event.Event(pygame.QUIT))
            return
        if self.phase == 'start':
            assert state is GameState.PLAYING and player.health == 3
            assert score == 0 and len(coins) == 4 and len(enemies) == 1
            assert not projectiles and self.game.level.fire_cooldown == 0
            if self.cycles % 2 == 0:
                self.post(pygame.KEYDOWN,pygame.K_f)
                self.phase = 'shoot'
            else:
                self.post(pygame.KEYDOWN,pygame.K_a)
                self.phase = 'fall'
        elif self.phase == 'shoot' and not enemies:
            self.post(pygame.KEYUP,pygame.K_f)
            self.post(pygame.KEYDOWN,pygame.K_d)
            self.phase = 'win'
        elif self.phase in ('win','fall') and state is not GameState.PLAYING:
            assert (state is GameState.WON) == (self.phase == 'win')
            if state is GameState.WON:
                self.wins += 1
            else:
                self.deaths += 1
            self.post(pygame.KEYUP,pygame.K_d)
            self.post(pygame.KEYUP,pygame.K_a)
            self.frozen = (player,enemies,coins,score,projectiles,stats.update_count)
            self.terminal_started = now
            self.phase = 'terminal'
        elif self.phase == 'terminal':
            assert (player,enemies,coins,score,projectiles,stats.update_count) == self.frozen
            if now-self.terminal_started >= .25:
                self.post(pygame.KEYDOWN,pygame.K_r)
                self.cycles += 1
                self.phase = 'start'
                if self.cycles % 10 == 0:
                    print(json.dumps({'seconds':round(elapsed,1),'restarts':self.cycles,'wins':self.wins,'game_overs':self.deaths}),flush=True)
        if self.phase not in ('terminal','start') and elapsed > 0 and hasattr(self,'last_phase') and self.phase == self.last_phase:
            if now-self.phase_started > 20:
                raise AssertionError(f'Soak stalled: {self.phase}, {player}, {self.game.input}')
        else:
            self.phase_started = now
        self.last_phase = self.phase

    def average_fps(self):
        return (self.frames_at_sample_end-self.frames_at_sample_start)/(self.sample_end-self.sample_start)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seconds',type=int,default=900)
    parser.add_argument('--output',default='docs/testing/final-native-results.json')
    args = parser.parse_args()
    if args.seconds < 65:
        parser.error('Use at least 65 seconds for the performance sample')
    probe = FinalProbe()
    probe.finish_seconds = args.seconds
    probe.game = Game(probe,SoakInput())
    error = None
    try:
        probe.game.run()
    except Exception as exc:
        error = f'{type(exc).__name__}: {exc}'
    duration = monotonic()-probe.started if probe.started is not None else 0
    report = dict(duration_seconds=duration,required_seconds=args.seconds,driver=probe.driver,
                  python=platform.python_version(),pygame=pygame.version.ver,pygame_ce=bool(getattr(pygame,"IS_CE",False)),sdl=pygame.get_sdl_version(),os=platform.platform(),
                  physical_input_tested=False,fixtures_used=False,input_mode='deterministic InputFrame controller',
                  restarts=probe.cycles,wins=probe.wins,game_overs=probe.deaths,
                  performance_sample_seconds=(probe.sample_end-probe.sample_start) if probe.sample_end else None,
                  average_fps=probe.average_fps() if probe.sample_end else None,
                  clean_exit=not pygame.display.get_init(),error=error)
    report['passed'] = error is None and duration>=args.seconds and probe.cycles>=10 and (report['average_fps'] or 0)>=55 and report['clean_exit']
    Path(args.output).write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2),flush=True)
    assert report['passed'], report


if __name__ == '__main__':
    main()
