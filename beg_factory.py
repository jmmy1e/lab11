"""
BeginnerFactory – creates easy enemies (Goblin or Troll).
"""
import random
from enemy_factory import EnemyFactory
from beg_goblin import BegGoblin
from beg_troll import BegTroll


class BeginnerFactory(EnemyFactory):
    """Randomly hand back a beginner-tier monster."""
    def create_random_enemy(self):
        """Choose a class at random, then build it."""
        cls = random.choice([BegGoblin, BegTroll])
        return cls()
