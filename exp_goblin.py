"""
Expert Goblin enemy.
"""
import random
from entity import Entity


class ExpGoblin(Entity):
    """Mean goblin that likes to slam instead of nibble."""
    def __init__(self):
        """Tougher HP for the expert tier."""
        super().__init__("Angry Goblin", random.randint(12, 15))

    def melee_attack(self, enemy):
        """Slams for 5–8; return a short message."""
        dmg = random.randint(5, 8)
        enemy.take_damage(dmg)
        return f"Angry Goblin slams {enemy.name} for {dmg} damage."
