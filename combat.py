import random

FINAL_BOSS = {"name": "Dawn, Shadow of Oneself", "hp": 35, "str": 6}

ROOM_BOSSES = {
    "Eido": {"name": "Khan Ye, Ruler of Humanity", "hp": 22, "str": 4},
    "Howling Cavern": {"name": "Wara Wayami, Osoroshimono", "hp": 25, "str": 5},
    "TUNG TOWN": {"name": "Dirk, de Zachte Vuist", "hp": 28, "str": 5}
}

ROOM_ENEMIES = {
    "Eido": [
        {"name": "Si-a-circil", "hp": 10, "str": 2},
        {"name": "Chiyo", "hp": 12, "str": 3},
        {"name": "Vault-urr", "hp": 11, "str": 2},
        {"name": "Futaba", "hp": 9, "str": 3}
    ],
    "Howling Cavern": [
        {"name": "Stone Man", "hp": 15, "str": 3},
        {"name": "Sir Oscar the III", "hp": 14, "str": 4}
    ],
    "TUNG TOWN": [
        {"name": "Menzai, the Teacher", "hp": 14, "str": 4},
        {"name": "Miku Nakano", "hp": 12, "str": 3}
    ]
}

def start_fight(playerchar, enemy):
    enemy_hp=enemy["hp"]
    player_hp=20+playerchar.battlestats["vit"]*3 #vit * 3 mantikli geldi
    base_hp = player_hp#Encounter başındaki temel hp

    print(f"\nENCOUNTER: {enemy["name"]} (HP: {enemy_hp})")

    while enemy_hp > 0 and player_hp > 0:
        print(f"\nplayerchar.name HP: {player_hp} | {enemy["name"]} HP: {enemy_hp}")
        action = input("Choose your action (ATTACK, INVENTORY, HEAL, RUN): ").strip().upper()

        if action== "ATTACK":
            dmg = playerchar.roll("str")
            enemy_hp = enemy_hp - dmg
            print(f"You dealt {dmg} damage to {enemy["name"]} !")

            if enemy_hp > 0:
                edmg = random.randint(1,5) * enemy["str"]
                player_hp = player_hp - edmg
                print(f"{enemy["name"]} dealt {edmg} damage to you!")
        elif action == "INVENTORY":
            playerchar.print_inventory()

        elif action == "HEAL":
            if "POTION" in playerchar.inventory:
                playerchar.inventory.remove("POTION")
                player_hp = player_hp + 5
                if player_hp > base_hp:
                    player_hp = base_hp
                print(f"You used a POTION your HP is now {player_hp}")

                edmg = random.randint(1,5) * enemy["str"]
                player_hp = player_hp - edmg
                print(enemy["name"],"attacked while you healed for",edmg, "damage!")
            else:
                print("You appear to be out of POTIONs")
        elif action == "RUN":
            escape = random.randint(1,10) + playerchar.battlestats["agi"]
            if escape >= 10:
                print("You successfully escaped from", enemy["name"] + "!")
                return "ESCAPED"
            else:
                edmg = random.randint(1,5) * enemy["str"]
                player_hp = player_hp - edmg
                print(f"You failed to escape and {enemy["name"]} dealt {edmg} damage to you!")

        else:
            print("Invalid action. Please choose ATTACK, INVENTORY, HEAL, or RUN")

        if player_hp <= 0:
            print(f"You have been defeated by {enemy["name"]}!")
            return "DEFEATED"
        else:
            print(f"You defeated {enemy["name"]} !")        
            return "VICTORY"

