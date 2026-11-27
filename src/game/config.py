"""Window and timing settings; gameplay constants arrive in later milestones."""

WINDOW_SIZE = (960, 540)
WINDOW_TITLE = "Platform Adventure — Milestone 11"
BACKGROUND_COLOR = (20, 40, 56)
TEXT_COLOR = (235, 244, 248)
ACCENT_COLOR = (114, 215, 188)

TARGET_FPS = 60
FIXED_DT = 1.0 / 120.0
MAX_FRAME_SECONDS = 0.1
MAX_UPDATES_PER_FRAME = 12

PLAYER_SIZE = (40, 56)
GROUND_Y = 406.0  # Authored ground height; collision uses its solid rectangle.
PLAYER_SPAWN = ((WINDOW_SIZE[0] - PLAYER_SIZE[0]) / 2, GROUND_Y - PLAYER_SIZE[1])
PLAYER_SPEED = 300.0  # Pixels per second, independent of render frequency.

GRAVITY = 1800.0  # Pixels per second squared; positive Y points down.
JUMP_SPEED = 600.0  # Upward impulse magnitude in pixels per second.
MAX_FALL_SPEED = 900.0

COIN_POINTS = 10

MAX_HEALTH = 3
DAMAGE_IMMUNITY_SECONDS = 1.0
FALL_Y = WINDOW_SIZE[1]  # Entire player is below the window when its top reaches this.

PROJECTILE_SIZE = (12, 8)
PROJECTILE_SPEED = 600.0
PROJECTILE_LIFETIME = 1.5
FIRE_COOLDOWN = 0.25
