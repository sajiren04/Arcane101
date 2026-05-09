
import random
import copy
from items import get_item

MSKILLS = {
    "venom_bite":     {"name": "Venom Bite",          "chance": 0.25, "effect": "bonus_dmg",  "bonus": 5},
    "war_cry":        {"name": "War Cry",              "chance": 0.20, "effect": "atk_boost",  "boost": 4},
    "bone_shield":    {"name": "Bone Shield",          "chance": 0.20, "effect": "def_boost",  "boost": 5},
    "fireball":       {"name": "Fireball",             "chance": 0.30, "effect": "mult_dmg",   "mult": 1.5},
    "shadow_strike":  {"name": "Shadow Strike",        "chance": 0.25, "effect": "pierce_dmg", "mult": 1.2},
    "terrify":        {"name": "Terrifying Roar",      "chance": 0.20, "effect": "stun"},
    "dragon_breath":  {"name": "Dragon Breath",        "chance": 0.25, "effect": "mult_dmg",   "mult": 2.2},
    "regen":          {"name": "Infernal Regeneration","chance": 0.20, "effect": "self_heal",  "heal": 20},
}

MONSTERS = {
    "goblin":       {"name": "Goblin",                  "type": "Common", "hp": 30,  "atk": 6,  "def": 1,  "gold": 15, "desc": "A hunched green creature with a rusty blade.",                      "skills": ["venom_bite"],                      "loot": [("rusty_sword", 0.35), ("health_potion", 0.40)]},
    "skeleton":     {"name": "Skeleton Warrior",        "type": "Undead", "hp": 50,  "atk": 10, "def": 3,  "gold": 25, "desc": "An animated skeleton in corroded armor.",                           "skills": ["bone_shield"],                     "loot": [("leather_vest", 0.25), ("health_potion", 0.50)]},
    "orc":          {"name": "Orc Berserker",           "type": "Elite",  "hp": 80,  "atk": 14, "def": 4,  "gold": 40, "desc": "A massive orc with a battle axe as big as you.",                   "skills": ["war_cry"],                         "loot": [("battle_axe", 0.30), ("chainmail", 0.20), ("health_potion", 0.60)]},
    "dark_mage":    {"name": "Dark Mage",               "type": "Elite",  "hp": 65,  "atk": 16, "def": 2,  "gold": 50, "desc": "A robed figure with eyes burning violet.",                          "skills": ["fireball", "shadow_strike"],       "loot": [("staff_of_embers", 0.25), ("arcane_robes", 0.30), ("elixir_of_strength", 0.40)]},
    "shadow_beast": {"name": "Shadow Beast",            "type": "Elite",  "hp": 90,  "atk": 17, "def": 5,  "gold": 55, "desc": "A creature made of living shadow.",                                 "skills": ["shadow_strike", "terrify"],        "loot": [("shadow_dagger", 0.30), ("shadow_cloak", 0.25), ("greater_health_potion", 0.50)]},
    "dungeon_lord": {"name": "Dungeon Lord Malachar",   "type": "BOSS",   "hp": 180, "atk": 20, "def": 8,  "gold": 120,"desc": "A warlord in black armor with an aura of dread.\n  Lore: A general who made a pact with a demon for eternal power.", "skills": ["war_cry", "shadow_strike", "terrify"],  "loot": [("dragonbone_sword", 0.60), ("iron_plate", 0.50), ("greater_health_potion", 1.0)]},
    "ancient_dragon":{"name": "Ancient Dragon Vyrathos","type": "BOSS",   "hp": 250, "atk": 26, "def": 12, "gold": 200,"desc": "A colossal dragon with midnight scales and ember eyes.\n  Lore: Slumbering for a thousand years. Never once defeated.", "skills": ["dragon_breath", "regen", "terrify"],   "loot": [("dragonscale_armor", 0.70), ("dragonbone_sword", 0.60), ("greater_health_potion", 1.0)]},
}


def get_monster(mid):
    m = copy.deepcopy(MONSTERS[mid])
    m["max_hp"] = m["hp"]
    return m


def roll_loot(monster):
    drops = []
    for item_id, chance in monster["loot"]:
        if random.random() <= chance:
            drops.append(get_item(item_id))
    return drops


def try_skill(monster):
    for sid in monster["skills"]:
        sk = MSKILLS[sid]
        if random.random() < sk["chance"]:
            return sk
    return None
