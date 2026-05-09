# dungeon.py - Rooms, navigation, room events

from items   import get_item, item_label
from monster import get_monster
from combat  import run_combat
from shop    import open_shop
from player  import manage_inventory, show_stats, show_skills

ROOMS = {
    "entrance": {
        "name": "Entrance Hall",
        "desc": "The iron gate slams shut behind you. Torchlight flickers on damp stone walls.",
        "exits": {"east": "warren", "south": "crypt"},
        "monsters": [], "loot": ["rusty_sword", "health_potion"], "shop": False, "final": False,
    },
    "warren": {
        "name": "Goblin Warren",
        "desc": "A low stinking den of bones and filth. Goblins snarl at your arrival.",
        "exits": {"west": "entrance", "south": "crypt", "north": "barracks"},
        "monsters": ["goblin", "goblin"], "loot": ["health_potion", "leather_vest"], "shop": False, "final": False,
    },
    "crypt": {
        "name": "Shadowed Crypt",
        "desc": "Rows of stone coffins line the walls. Skeletons rise from the dust.",
        "exits": {"north": "entrance", "east": "barracks", "south": "sanctum"},
        "monsters": ["skeleton", "skeleton"], "loot": ["chainmail", "health_potion"], "shop": False, "final": False,
    },
    "barracks": {
        "name": "Orc Barracks",
        "desc": "Crude bunks, axe racks, and the stench of sweat. An orc charges you.",
        "exits": {"south": "warren", "west": "crypt", "east": "tavern", "north": "corridor"},
        "monsters": ["orc"], "loot": ["battle_axe", "health_potion"], "shop": False, "final": False,
    },
    "tavern": {
        "name": "The Last Light Tavern",
        "desc": "Somehow an innkeeper set up shop down here. Stock up before heading deeper.",
        "exits": {"west": "barracks"},
        "monsters": [], "loot": [], "shop": True, "final": False,
    },
    "sanctum": {
        "name": "Mage's Sanctum",
        "desc": "Forbidden tomes, bubbling potions, glowing wards. A Dark Mage awaits.",
        "exits": {"north": "crypt", "east": "corridor"},
        "monsters": ["dark_mage"], "loot": ["staff_of_embers", "elixir_of_strength"], "shop": False, "final": False,
    },
    "corridor": {
        "name": "Shadow Corridor",
        "desc": "All torches are out. Something fast and deadly moves in the darkness.",
        "exits": {"west": "sanctum", "north": "barracks", "south": "throne"},
        "monsters": ["shadow_beast"], "loot": ["shadow_dagger", "shadow_cloak"], "shop": False, "final": False,
    },
    "throne": {
        "name": "Warlord's Throne Room",
        "desc": "A throne of bones. Dungeon Lord Malachar rises to face you.",
        "exits": {"north": "corridor", "south": "lair"},
        "monsters": ["dungeon_lord"], "loot": [], "shop": False, "final": False,
    },
    "lair": {
        "name": "The Dragon's Lair",
        "desc": "Mountains of gold. Two ember eyes open in the darkness. There is no retreat.",
        "exits": {"north": "throne"},
        "monsters": ["ancient_dragon"], "loot": [], "shop": False, "final": True,
    },
}


def run_dungeon(player):
    current = "entrance"
    cleared = set()
    chests  = set()

    print("\n  You step into the dungeon. There is no turning back.")
    print("  (Commands: go <dir>, look, inventory, stats, skills, help, quit)\n")

    while True:
        room = ROOMS[current]
        print(f"\n  [ {room['name'].upper()} ]")
        print(f"  {room['desc']}")
        exits_str = ", ".join(f"{d} -> {ROOMS[rid]['name']}" for d, rid in room["exits"].items())
        print(f"  Exits: {exits_str}\n")

        # Shop prompt
        if room["shop"]:
            ans = input("  Browse the shop? [y/n]: ").strip().lower()
            if ans == "y":
                open_shop(player)

        # Combat
        if current not in cleared and room["monsters"]:
            for mid in room["monsters"]:
                monster = get_monster(mid)
                result  = run_combat(player, monster)
                if result == "lose":
                    return "lose"
                if result == "escaped":
                    # push back to first available exit
                    current = next(iter(room["exits"].values()))
                    print(f"  You flee to {ROOMS[current]['name']}!")
                    break
            else:
                cleared.add(current)
                # Chest
                if room["loot"] and current not in chests:
                    ans = input("  You see a chest. Open it? [y/n]: ").strip().lower()
                    chests.add(current)
                    if ans == "y":
                        found = [get_item(iid) for iid in room["loot"]]
                        for item in found:
                            player["inventory"].append(item)
                            print(f"  Found: {item_label(item)}")
                # Win check
                if room["final"]:
                    return "win"
                print(f"\n  Room cleared! Exits: {exits_str}")

        elif current not in cleared:
            cleared.add(current)
            if room["loot"] and current not in chests:
                ans = input("  You see a chest. Open it? [y/n]: ").strip().lower()
                chests.add(current)
                if ans == "y":
                    for iid in room["loot"]:
                        item = get_item(iid)
                        player["inventory"].append(item)
                        print(f"  Found: {item_label(item)}")
            print(f"\n Type 'go (east, west, north, south)' \n  The room is safe. Exits: {exits_str}")

        # Command loop
        while True:
            cmd = input("\n  > ").strip().lower().split()
            if not cmd:
                continue
            verb = cmd[0]

            if verb in ("go", "move") and len(cmd) > 1:
                d = cmd[1]
                if d in room["exits"]:
                    current = room["exits"][d]
                    break
                else:
                    print(f"  No exit to the {d}. Exits: {', '.join(room['exits'])}")

            elif verb in room["exits"]:   
                current = room["exits"][verb]
                break

            elif verb == "look":
                print(f"\n  {room['desc']}\n  Exits: {exits_str}")

            elif verb in ("inventory", "inv", "i"):
                manage_inventory(player)

            elif verb in ("stats", "s"):
                show_stats(player)

            elif verb in ("skills", "sk"):
                show_skills(player)

            elif verb == "help":
                print("  go <dir> | look | inventory | stats | skills | quit")

            elif verb == "quit":
                print("  You abandon the dungeon.")
                return "quit"

            else:
                print(f"  Unknown: '{' '.join(cmd)}'. Type help.")
