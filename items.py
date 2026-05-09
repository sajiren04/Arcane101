# items.py - Item data and helpers

import copy

# type: weapon -> atk bonus, armor -> def bonus, consumable -> heal or atk_boost
ITEMS = {
    "rusty_sword":           {"name": "Rusty Sword",           "type": "weapon",     "atk": 3,  "value": 5},
    "longsword":             {"name": "Longsword",             "type": "weapon",     "atk": 7,  "value": 20},
    "battle_axe":            {"name": "Battle Axe",            "type": "weapon",     "atk": 11, "value": 35},
    "elven_bow":             {"name": "Elven Bow",             "type": "weapon",     "atk": 9,  "value": 30},
    "staff_of_embers":       {"name": "Staff of Embers",       "type": "weapon",     "atk": 13, "value": 40},
    "shadow_dagger":         {"name": "Shadow Dagger",         "type": "weapon",     "atk": 8,  "value": 25},
    "dragonbone_sword":      {"name": "Dragonbone Sword",      "type": "weapon",     "atk": 18, "value": 100},
    "leather_vest":          {"name": "Leather Vest",          "type": "armor",      "def": 3,  "value": 10},
    "chainmail":             {"name": "Chainmail",             "type": "armor",      "def": 7,  "value": 30},
    "iron_plate":            {"name": "Iron Plate",            "type": "armor",      "def": 12, "value": 55},
    "shadow_cloak":          {"name": "Shadow Cloak",          "type": "armor",      "def": 5,  "value": 20},
    "arcane_robes":          {"name": "Arcane Robes",          "type": "armor",      "def": 4,  "value": 22},
    "dragonscale_armor":     {"name": "Dragonscale Armor",     "type": "armor",      "def": 18, "value": 120},
    "health_potion":         {"name": "Health Potion",         "type": "consumable", "heal": 30, "value": 10},
    "greater_health_potion": {"name": "Greater Health Potion", "type": "consumable", "heal": 60, "value": 20},
    "elixir_of_strength":    {"name": "Elixir of Strength",    "type": "consumable", "atk_boost": 5, "value": 25},
}


def get_item(item_id):
    return copy.copy(ITEMS[item_id]) if item_id in ITEMS else None


def item_label(item):
    if item["type"] == "weapon":
        return f"{item['name']} (+{item['atk']} ATK)"
    if item["type"] == "armor":
        return f"{item['name']} (+{item['def']} DEF)"
    if "heal" in item:
        return f"{item['name']} (Heal {item['heal']} HP)"
    return f"{item['name']} (+{item['atk_boost']} ATK boost)"
