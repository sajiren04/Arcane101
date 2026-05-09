# maingame.py - Arcane Depths entry point

from player import create_player, show_stats, CLASSES
from dungeon import run_dungeon


def main():
    print("\n  ===================================")
    print("       ARCANE  ")
    print("  ===================================")
    print("  Defeat Dungeon Lord Malachar and")
    print("  Ancient Dragon Vyrathos to win.\n")

    name = ""
    while not name:
        name = input("  Enter Username: ").strip()

    print("\n  Choose your class:")
    for key, cls in CLASSES.items():
        print(f"  {key}. {cls['name']:<10} HP:{cls['hp']} ATK:{cls['atk']} DEF:{cls['def']}  {cls['desc']}")

    choice = ""
    while choice not in CLASSES:
        choice = input("\n  Enter 1-4: ").strip()

    player = create_player(name, choice)
    print(f"\n  Welcome, {player['name']} the {player['class']}!")
    show_stats(player)
    input("  [ Press Enter to begin ]")

    result = run_dungeon(player)

    print("\n  ===================================")
    if result == "win":
        print("  *** VICTORY ***")
        print(f"  {player['name']} cleared Arcane Depths!")
        print(f"  HP: {player['hp']}/{player['max_hp']}  Gold: {player['gold']}gp  Bosses slain: {player['bosses_killed']}")
    elif result == "lose":
        print("  *** GAME OVER ***")
        print(f"  {player['name']} has fallen. Better luck next time.")
    else:
        print("  You abandoned the dungeon.")
    print("  ===================================\n")


if __name__ == "__main__":
    main()
