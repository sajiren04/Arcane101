# shop.py - Dungeon Tavern shop

from items import get_item, item_label

STOCK = [
    ("health_potion",         10),
    ("greater_health_potion", 20),
    ("elixir_of_strength",    25),
    ("longsword",             20),
    ("battle_axe",            35),
    ("elven_bow",             30),
    ("chainmail",             30),
    ("iron_plate",            55),
    ("shadow_cloak",          20),
]


def open_shop(player):
    print("\n  === THE DUNGEON TAVERN ===")
    while True:
        print(f"\n  Gold: {player['gold']}gp\n")
        for i, (item_id, price) in enumerate(STOCK, 1):
            print(f"  {i}. {item_label(get_item(item_id)):<38} {price}gp")
        print("  L. Leave")
        choice = input("\n  > ").strip().upper()
        if choice == "L":
            break
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(STOCK):
                item_id, price = STOCK[idx]
                if player["gold"] >= price:
                    player["gold"] -= price
                    item = get_item(item_id)
                    player["inventory"].append(item)
                    print(f"  Bought {item['name']}!")
                else:
                    print(f"  Need {price}gp (you have {player['gold']}gp).")
