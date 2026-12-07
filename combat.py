import random

FINAL_BOSS = {"name": "Dawn, Shadow of Oneself", "hp": 35, "atk": 6}

ROOM_BOSSES = {
    "Eido": {"name": "Khan Ye, Ruler of Humanity", "hp": 22, "atk": 4},
    "Howling Cavern": {"name": "Wora Woyomi, Osoroshimono", "hp": 25, "atk": 5},
    "TUNG TOWN": {"name": "Dirk, de Zachte Vuist", "hp": 28, "atk": 5}
}

ROOM_ENEMIES = {
    "Eido": [
        {"name": "Si-a-circil", "hp": 10, "atk": 2},
        {"name": "Chiyo", "hp": 12, "atk": 3},
        {"name": "Vault-urr", "hp": 11, "atk": 2},
        {"name": "Futaba", "hp": 9, "atk": 3}
    ],
    "Howling Cavern": [
        {"name": "Stone Man", "hp": 15, "atk": 3},
        {"name": "Sir Oscar the III", "hp": 14, "atk": 4}
    ],
    "TUNG TOWN": [
        {"name": "Menzai, the Teacher", "hp": 14, "atk": 4},
        {"name": "Miku Nakano", "hp": 12, "atk": 3}
    ]
}

def start_fight(playerchar, enemy):
    enemy_hp=enemy["hp"]
    player_hp=20+playerchar.battlestats["vit"]*3 #vit * 3 mantikli geldi

    print("\nENCOUNTER:",enemy["name"],"(HP:",enemy_hp,")")

    while enemy_hp > 0 and player_hp > 0:
        print("\n"+playerchar.name+" HP:",player_hp," |",enemy["name"],"HP:",enemy_hp)
        action = input("Choose your action (ATTACK, INVENTORY, HEAL, RUN): ").strip().upper()

        if action== "ATTACK":
            dmg = random.randint(1, 20) + playerchar.battlestats["str"]
            enemy_hp = enemy_hp - dmg
            print("You dealt", dmg, "damage to", enemy["name"] + "!")

            if enemy_hp > 0:
                edmg = random.randint(1, 15) + enemy["atk"]
                player_hp = player_hp - edmg
                print(enemy["name"],"dealt",edmg, "damage to you!")
        elif action == "INVENTORY":
            playerchar.print_inventory()

        elif action == "HEAL":
            if "POTION" in playerchar.inventory:
                playerchar.inventory.remove("POTION")
                player_hp = player_hp + 5
                print("You used a POTION your HP is now", player_hp)

                edmg = random.randint(1, enemy["atk"])
                player_hp = player_hp - edmg
                print(enemy["name"],"attacked while you healed for",edmg, "damage!")
        elif action == "RUN":
            escape 
            break