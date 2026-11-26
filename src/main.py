"""Launch from the repository root with: python -m src.main."""

from src.game.game import Game
from src.ui.renderer import Renderer
from src.systems.input_manager import InputManager


def main() -> None:
    """Compose the application without starting it during import."""
    Game(Renderer(), InputManager()).run()


if __name__ == "__main__":
    main()
