"""
Entity base class for Monster Trials.
Abstract parent for Hero and all Enemies.
"""
from abc import ABC, abstractmethod


class Entity(ABC):
    """Abstract game entity with a name and hit points."""

    def __init__(self, name, hp):
        """Initialize with display name and starting HP, clamped to 0."""
        self._name = str(name)
        self._hp = max(0, int(hp))

    @property
    def name(self):
        """Return the entity's name."""
        return self._name

    @property
    def hp(self):
        """Return the entity's current hit points."""
        return self._hp

    def take_damage(self, dmg):
        """Apply damage, clamping hp to a minimum of 0."""
        dmg = max(0, int(dmg))
        self._hp = max(0, self._hp - dmg)

    def __str__(self):
        """Format as 'Name HP: X' for menus."""
        return f"{self.name} HP: {self.hp}"

    @abstractmethod
    def melee_attack(self, enemy):
        """Perform a melee attack and return a short message."""
        pass
