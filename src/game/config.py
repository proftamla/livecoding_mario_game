"""Window and timing settings; gameplay constants arrive in later milestones."""

WINDOW_SIZE = (960, 540)
WINDOW_TITLE = "Platform Adventure — Milestone 3"
BACKGROUND_COLOR = (20, 40, 56)
TEXT_COLOR = (235, 244, 248)
ACCENT_COLOR = (114, 215, 188)

TARGET_FPS = 60
FIXED_DT = 1.0 / 120.0
MAX_FRAME_SECONDS = 0.1
MAX_UPDATES_PER_FRAME = 12

PLAYER_SIZE = (40, 56)
PLAYER_SPAWN = ((WINDOW_SIZE[0] - PLAYER_SIZE[0]) / 2, 350.0)
PLAYER_SPEED = 300.0  # Pixels per second, independent of render frequency.
