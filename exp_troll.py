"""
Expert Troll enemy.
"""
import random
from entity import Entity


class ExpTroll(Entity):
    """Mean troll that slams hard and soaks damage."""
    def __init__(self):
        """Tougher HP for the expert tier."""
        super().__init__("Horrible Troll", random.randint(15, 18))

    def melee_attack(self, enemy):
        """Slams for 8–12; return a short message."""
        dmg = random.randint(8, 12)
        enemy.take_damage(dmg)
        return f"Horrible Troll slams {enemy.name} for {dmg} damage."
