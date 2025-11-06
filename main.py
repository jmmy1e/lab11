"""
LAB #11
    11/5/2025
    Student 1: Jimmy Le
    Student 2: Daniel McCray

    Monster Trials: Enemies are spawned via Beginner and Expert factories.
    Pick targets, use sword or arrow, and defeat two beginner plus one expert to win.
"""
from check_input import get_int_range
from hero import Hero
from beg_factory import BeginnerFactory
from exp_factory import ExpertFactory


def prompt_enemy_choice(enemies):
    """List enemies with HP and ask which one to hit next."""
    print("\nChoose an enemy to attack:")
    for i, e in enumerate(enemies, start=1):
        print(f"{i}. {e}")
    choice = get_int_range("Enter choice: ", 1, len(enemies))
    return choice - 1


def prompt_attack_choice(hero):
    """Show hero HP and offer sword or arrow."""
    print(f"\n{hero.name} HP: {hero.hp}")
    print("1. Sword Attack")
    print("2. Arrow Attack")
    return get_int_range("Enter choice: ", 1, 2)


def hero_turn(hero, target, attack_choice):
    """Run the chosen attack and return the combat message."""
    if attack_choice == 1:
        return hero.melee_attack(target)
    else:
        return hero.ranged_attack(target)


def main():
    """Run the monster game and print win/lose at the end."""
    print("Monster Trials")
    name = input("What is your name? ").strip()
    if name == "":
        name = "Hero"

    hero = Hero(name)
    beg_factory = BeginnerFactory()
    exp_factory = ExpertFactory()

    # Create two beginner enemies and one expert enemy
    enemies = [
        beg_factory.create_random_enemy(),
        beg_factory.create_random_enemy(),
        exp_factory.create_random_enemy()
    ]

    print("\nYou will face a series of 3")
    print(f"monsters, {hero.name}.")
    print("Defeat them all to win.")

    # Main game loop
    while hero.hp > 0 and len(enemies) > 0:
        idx = prompt_enemy_choice(enemies)
        target = enemies[idx]

        atk_choice = prompt_attack_choice(hero)
        print()
        print(hero_turn(hero, target, atk_choice))

        if target.hp <= 0:
            print(f"You have slain the {target.name}")
            enemies.pop(idx)
        else:
            # Enemy counterattack
            print(target.melee_attack(hero))

    # End messages
    if hero.hp <= 0:
        print("\nGame Over – you have fallen.")
    else:
        print("\nCongratulations! You defeated all three monsters!")
        print("Game Over")


if __name__ == "__main__":
    main()