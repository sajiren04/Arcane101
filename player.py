# player.py - Player creation, stats, inventory, skills

from items import get_item, item_label

CLASSES = {
    "1": {"name": "Warrior", "hp": 130, "atk": 12, "def": 8,  "weapon": "longsword",       "armor": "chainmail",    "skills": ["power_strike", "shield_bash"],  "desc": "High HP and solid defense."},
    "2": {"name": "Mage",    "hp": 85,  "atk": 20, "def": 3,  "weapon": "staff_of_embers", "armor": "arcane_robes", "skills": ["fireball", "mana_shield"],      "desc": "Devastating magic, low HP."},
    "3": {"name": "Archer",  "hp": 110, "atk": 15, "def": 5,  "weapon": "elven_bow",       "armor": "leather_vest", "skills": ["precise_shot", "evade"],        "desc": "Balanced offense and mobility."},
    "4": {"name": "Rogue",   "hp": 100, "atk": 17, "def": 4,  "weapon": "shadow_dagger",   "armor": "shadow_cloak", "skills": ["backstab", "smoke_bomb"],       "desc": "Fast strikes and guaranteed escape."},
}

SKILLS = {
    "power_strike":  {"name": "Power Strike",  "desc": "Deal 150% ATK damage.",              "cd": 3, "effect": "dmg",    "mult": 1.5},
    "shield_bash":   {"name": "Shield Bash",   "desc": "Deal damage and stun the enemy.",    "cd": 4, "effect": "stun"},
    "fireball":      {"name": "Fireball",       "desc": "Deal 200% ATK damage.",              "cd": 3, "effect": "dmg",    "mult": 2.0},
    "mana_shield":   {"name": "Mana Shield",    "desc": "Take only 20% damage this turn.",   "cd": 5, "effect": "shield"},
    "precise_shot":  {"name": "Precise Shot",   "desc": "175% ATK, ignores enemy defense.",  "cd": 3, "effect": "pierce", "mult": 1.75},
    "evade":         {"name": "Evade",          "desc": "Dodge all damage this turn.",        "cd": 4, "effect": "dodge"},
    "backstab":      {"name": "Backstab",       "desc": "Deal 200% ATK damage.",              "cd": 3, "effect": "dmg",    "mult": 2.0},
    "smoke_bomb":    {"name": "Smoke Bomb",     "desc": "Guaranteed escape from battle.",     "cd": 6, "effect": "escape"},
}


def create_player(name, choice):
    cls = CLASSES.get(choice, CLASSES["1"])
    weapon = get_item(cls["weapon"])
    armor  = get_item(cls["armor"])
    skills = []
    for sid in cls["skills"]:
        s = dict(SKILLS[sid])
        s["id"] = sid
        s["cur_cd"] = 0
        skills.append(s)
    return {
        "name": name, "class": cls["name"],
        "hp": cls["hp"], "max_hp": cls["hp"],
        "base_atk": cls["atk"], "base_def": cls["def"],
        "atk": cls["atk"] + weapon["atk"],
        "def": cls["def"] + armor["def"],
        "gold": 30,
        "weapon": weapon, "armor": armor,
        "inventory": [get_item("health_potion"), get_item("health_potion")],
        "skills": skills,
        "bosses_killed": 0,
    }


def recalc(player):
    player["atk"] = player["base_atk"] + player["weapon"]["atk"]
    player["def"] = player["base_def"] + player["armor"]["def"]


def equip(player, item):
    slot = "weapon" if item["type"] == "weapon" else "armor"
    player["inventory"].append(player[slot])  # return old gear to bag
    player[slot] = item
    recalc(player)


def show_stats(player):
    print(f"\n  {player['name']} the {player['class']}")
    print(f"  HP: {player['hp']}/{player['max_hp']}  ATK: {player['atk']}  DEF: {player['def']}  Gold: {player['gold']}gp")
    print(f"  Weapon: {item_label(player['weapon'])}   Armor: {item_label(player['armor'])}\n")


def show_skills(player):
    print()
    for s in player["skills"]:
        status = "READY" if s["cur_cd"] == 0 else f"CD:{s['cur_cd']}"
        print(f"  {s['name']:<16} [{status}]  {s['desc']}")
    print()


def show_inventory(player):
    print()
    if not player["inventory"]:
        print("  Bag is empty.")
    else:
        for i, item in enumerate(player["inventory"], 1):
            print(f"  {i}. {item_label(item)}")
    print()


def manage_inventory(player):
    while True:
        show_inventory(player)
        print("  [E] Equip item  [D] Discard item  [B] Back")
        cmd = input("  > ").strip().upper()
        if cmd == "B":
            break
        if cmd in ("E", "D") and player["inventory"]:
            try:
                n = int(input("  Item number: ")) - 1
                item = player["inventory"][n]
            except (ValueError, IndexError):
                print("  Invalid number.")
                continue
            if cmd == "E":
                if item["type"] in ("weapon", "armor"):
                    player["inventory"].pop(n)
                    equip(player, item)
                    print(f"  Equipped {item['name']}!")
                else:
                    print("  Use consumables during combat (option 3).")
            else:
                player["inventory"].pop(n)
                print(f"  Discarded {item['name']}.")
