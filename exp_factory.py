"""
ExpertFactory – creates difficult enemies (Goblin or Troll).
"""
import random
from enemy_factory import EnemyFactory
from exp_goblin import ExpGoblin
from exp_troll import ExpTroll


class ExpertFactory(EnemyFactory):
    """Randomly hand back an expert-tier monster."""
    def create_random_enemy(self):
        """Choose a class at random, then build it."""
        cls = random.choice([ExpGoblin, ExpTroll])
        return cls()
