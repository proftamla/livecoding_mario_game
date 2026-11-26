"""Immutable float geometry shared by models and collision systems."""

from dataclasses import dataclass

# Far below a visible pixel; distinguishes contact from floating-point noise.
CONTACT_EPSILON = 1e-9


@dataclass(frozen=True)
class AABB:
    x: float
    y: float
    width: float
    height: float

    @property
    def right(self) -> float:
        return self.x + self.width

    @property
    def bottom(self) -> float:
        return self.y + self.height

    def overlaps(self, other: "AABB") -> bool:
        """Touching edges and floating-point contact noise are not penetration."""
        return (self.x < other.right - CONTACT_EPSILON and self.right > other.x + CONTACT_EPSILON
                and self.y < other.bottom - CONTACT_EPSILON and self.bottom > other.y + CONTACT_EPSILON)
