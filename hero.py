"""
Hero class for Monster Trials.
Provides melee (2D6) and ranged (1D12) attacks.
"""
import random
from entity import Entity


class Hero(Entity):
    """Player-controlled character with basic melee/ranged attacks."""
    # Adjust if needed
    DEFAULT_HP = 25

    def __init__(self, name):
        """Start with a name and 25 HP."""
        super().__init__(name, Hero.DEFAULT_HP)

    def _roll(self, sides, times=1):
        """Roll 'times' dice with the given number of sides and add them."""
        total = 0
        for _ in range(times):
            total += random.randint(1, sides)
        return total

    def melee_attack(self, enemy):
        """Sword swing for 2d6; return a short message."""
        dmg = self._roll(6, 2)
        enemy.take_damage(dmg)
        return f"{self.name} slashes a {enemy.name} with a sword for {dmg} damage."

    def ranged_attack(self, enemy):
        """Arrow shot for 1d12; return a short message."""
        dmg = self._roll(12, 1)
        enemy.take_damage(dmg)
        return f"{self.name} pierces a {enemy.name} with an arrow for {dmg} damage."
