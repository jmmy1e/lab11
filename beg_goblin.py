"""
Beginner Goblin enemy.
"""
import random
from entity import Entity


class BegGoblin(Entity):
    """A basic goblin that nibbles for little damage."""
    def __init__(self):
        """HP in a small beginner range."""
        super().__init__("Goblin", random.randint(7, 9))

    def melee_attack(self, enemy):
        """Bites for 4–6; return a short message."""
        dmg = random.randint(4, 6)
        enemy.take_damage(dmg)
        return f"Goblin bites {enemy.name} for {dmg} damage."
