"""
EnemyFactory interface (abstract base) for Monster Trials.
"""
from abc import ABC, abstractmethod


class EnemyFactory(ABC):
    """Abstract factory for creating enemy instances."""

    @abstractmethod
    def create_random_enemy(self):
        """Return a freshly constructed random enemy of this factory's difficulty."""
        pass
