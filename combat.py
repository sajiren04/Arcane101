# combat.py - Turn-based combat

import random
from items   import item_label
from monster import try_skill, roll_loot
from player  import show_skills


def show_status(player, monster):
    print(f"\n  {monster['name']} [{monster['type']}]  HP: {monster['hp']}/{monster['max_hp']}")
    print(f"  {player['name']}  HP: {player['hp']}/{player['max_hp']}  ATK:{player['atk']}  DEF:{player['def']}")
    print()


def run_combat(player, monster):
    print(f"\n  *** {monster['name']} appears! ***")
    print(f"  {monster['desc']}\n")
    if monster["type"] == "BOSS":
        input("  [ BOSS FIGHT - Press Enter ]")

    stunned_player  = False
    stunned_monster = False
    temp_atk        = 0

    def tick_cds():
        for s in player["skills"]:
            if s["cur_cd"] > 0:
                s["cur_cd"] -= 1

    while player["hp"] > 0 and monster["hp"] > 0:
        tick_cds()
        show_status(player, monster)

        # --- Player turn ---
        if stunned_player:
            print("  You are stunned! You lose your action.")
            stunned_player = False
        else:
            print("  1. Attack   2. Defend   3. Use Item   4. Skills   5. Escape")
            action = input("  > ").strip()

            if action == "1":
                base = player["atk"] + temp_atk
                dmg  = max(1, random.randint(base - 2, base + 2) - monster["def"] // 3)
                monster["hp"] -= dmg
                temp_atk = 0
                print(f"  You hit {monster['name']} for {dmg} damage!")

            elif action == "2":
                enemy_dmg = max(1, monster["atk"] - player["def"] * 2)
                player["hp"] -= enemy_dmg
                print(f"  You defend. {monster['name']} deals only {enemy_dmg} damage!")
                if player["hp"] <= 0:
                    break
                continue  # skip enemy turn

            elif action == "3":
                consumables = [i for i in player["inventory"] if i["type"] == "consumable"]
                if not consumables:
                    print("  No consumables in bag!")
                    continue
                for i, it in enumerate(consumables, 1):
                    print(f"  {i}. {item_label(it)}")
                try:
                    pick = int(input("  Choose (0=cancel): ")) - 1
                    if pick < 0:
                        continue
                    item = consumables[pick]
                    player["inventory"].remove(item)
                    if "heal" in item:
                        player["hp"] = min(player["max_hp"], player["hp"] + item["heal"])
                        print(f"  Healed {item['heal']} HP! HP: {player['hp']}/{player['max_hp']}")
                    else:
                        temp_atk += item["atk_boost"]
                        print(f"  ATK +{item['atk_boost']} for this turn!")
                except (ValueError, IndexError):
                    print("  Cancelled.")
                    continue

            elif action == "4":
                ready = [s for s in player["skills"] if s["cur_cd"] == 0]
                if not ready:
                    print("  All skills on cooldown!")
                    continue
                show_skills(player)
                for i, s in enumerate(ready, 1):
                    print(f"  {i}. {s['name']}")
                try:
                    pick = int(input("  Choose (0=cancel): ")) - 1
                    if pick < 0:
                        continue
                    skill = ready[pick]
                except (ValueError, IndexError):
                    continue

                skill["cur_cd"] = skill["cd"]
                eff = skill["effect"]

                if eff == "dmg":
                    dmg = max(1, int((player["atk"] + temp_atk) * skill["mult"]) - monster["def"] // 3)
                    monster["hp"] -= dmg
                    temp_atk = 0
                    print(f"  {skill['name']}! {dmg} damage!")
                elif eff == "pierce":
                    dmg = max(1, int((player["atk"] + temp_atk) * skill["mult"]))
                    monster["hp"] -= dmg
                    temp_atk = 0
                    print(f"  {skill['name']}! {dmg} damage (ignores armor)!")
                elif eff == "stun":
                    dmg = max(1, player["atk"] - monster["def"] // 3)
                    monster["hp"] -= dmg
                    stunned_monster = True
                    print(f"  {skill['name']}! {dmg} damage and enemy is stunned!")
                elif eff == "shield":
                    print(f"  {skill['name']}! You take only 20% damage this turn.")
                    enemy_dmg = max(1, int((monster["atk"] - player["def"] // 2) * 0.2))
                    player["hp"] -= enemy_dmg
                    print(f"  {monster['name']} deals {enemy_dmg} damage (reduced).")
                    if player["hp"] <= 0:
                        break
                    continue
                elif eff == "dodge":
                    print(f"  {skill['name']}! You dodge the enemy's attack entirely!")
                    if monster["hp"] <= 0:
                        break
                    continue
                elif eff == "escape":
                    print(f"  Smoke bomb! You vanish from the fight.")
                    return "escaped"

            elif action == "5":
                if random.randint(1, 3) == 1:
                    print("  You flee!")
                    return "escaped"
                else:
                    print("  Escape failed!")
            else:
                print("  Unknown action.")

        if monster["hp"] <= 0:
            break

        # --- Enemy turn ---
        if stunned_monster:
            print(f"  {monster['name']} is stunned and skips their turn!")
            stunned_monster = False
        else:
            sk = try_skill(monster)
            if sk:
                print(f"  {monster['name']} uses {sk['name']}!")
                eff = sk["effect"]
                if eff == "bonus_dmg":
                    dmg = max(1, monster["atk"] + sk["bonus"] - player["def"] // 2)
                    player["hp"] -= dmg
                    print(f"  Deals {dmg} damage!")
                elif eff == "atk_boost":
                    monster["atk"] += sk["boost"]
                    print(f"  ATK raised to {monster['atk']}!")
                elif eff == "def_boost":
                    monster["def"] += sk["boost"]
                    print(f"  DEF raised to {monster['def']}!")
                elif eff == "mult_dmg":
                    dmg = max(1, int(monster["atk"] * sk["mult"]) - player["def"] // 2)
                    player["hp"] -= dmg
                    print(f"  Deals {dmg} damage!")
                elif eff == "pierce_dmg":
                    dmg = max(1, int(monster["atk"] * sk["mult"]))
                    player["hp"] -= dmg
                    print(f"  Pierces armor! {dmg} damage!")
                elif eff == "stun":
                    dmg = max(1, monster["atk"] - player["def"] // 2)
                    player["hp"] -= dmg
                    stunned_player = True
                    print(f"  You are frozen! {dmg} damage and lose next action!")
                elif eff == "self_heal":
                    heal = min(sk["heal"], monster["max_hp"] - monster["hp"])
                    monster["hp"] += heal
                    print(f"  Heals {heal} HP! ({monster['hp']}/{monster['max_hp']})")
            else:
                dmg = max(1, monster["atk"] - player["def"] // 2)
                player["hp"] -= dmg
                print(f"  {monster['name']} attacks for {dmg} damage!")

        if player["hp"] <= 0:
            break

    # --- Result ---
    if monster["hp"] <= 0:
        print(f"\n  You defeated {monster['name']}! +{monster['gold']} gold")
        player["gold"] += monster["gold"]
        if monster["type"] == "BOSS":
            player["bosses_killed"] += 1
        drops = roll_loot(monster)
        if drops:
            print("  Loot dropped:")
            for item in drops:
                print(f"  + {item_label(item)}")
                player["inventory"].append(item)
        input("\n  [ Press Enter to continue ]")
        return "win"
    else:
        print(f"\n  You were defeated by {monster['name']}...")
        return "lose"