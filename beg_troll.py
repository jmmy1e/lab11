"""
Beginner Troll enemy.
"""
import random
from entity import Entity


class BegTroll(Entity):
    """A slow troll that swings a club moderately hard."""
    def __init__(self):
        """HP in a small beginner range."""
        super().__init__("Troll", random.randint(8, 10))

    def melee_attack(self, enemy):
        """Clubs for 5–9;return a short message."""
        dmg = random.randint(5, 9)
        enemy.take_damage(dmg)
        return f"Troll clubs {enemy.name} for {dmg} damage."
