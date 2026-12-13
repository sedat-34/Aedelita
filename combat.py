import random

from sys import exit

UNRUNNABLES = [
    "Dawn, Shadow of Oneself", 
    "Khan Ye, Ruler of Humanity",
    "Wara Wayami, Osoroshimono",
    "Dirk, de Zachte Vuist",
    "Si-a-circil",
    "Vendetta,The Lonesome Tailor",
    "Oboromaru, The Master",
    "Sir Oscar the III",
    "Menzai, the Teacher",
]

def return_enemy(name):
    ENEMIES = {
        #Final Boss
        "Dawn, Shadow of Oneself": {"hp": 60, "str": 8},

        #Bosses
        "Khan Ye, Ruler of Humanity": {"hp": 40, "str": 6},#Eido Boss
        "Wara Wayami, Osoroshimono": {"hp": 40, "str": 6},#Howling Cavern Boss
        "Dirk, de Zachte Vuist": {"hp": 40, "str": 4},#Tung Town Boss

        #Eido regular enemies
        "Si-a-circil": {"hp": 30 , "str": 5},
        "Chiyo": {"hp": 12, "str": 3},
        "Vault-urr": {"hp": 11, "str": 2},
        "Futaba": {"hp": 9, "str": 3},
        "Poor Fisherman":{"hp": 10, "str": 1},
        "Sashimi Master": {"hp": 17, "str": 3},
        "Estate Butler": {"hp": 15,"str": 2},
        "Chief Estate Butler": {"hp": 20,"str": 4},
        "Serpent of the Si": {"hp": 18,"str": 2},
        "Fang of the Si": {"hp": 20,"str": 3},
        "Miku Nakano": {"hp": 16, "str": 3},
        "Chiyori": {"hp": 14, "str": 3},

        
        #Howling Cavern regular enemies
        "Stone Man": {"hp": 18, "str": 3},
        "Sir Oscar the III": {"hp": 30, "str": 5},
        "Rock Golem": {"hp": 17, "str": 3},
        "Lonesome Cave Diver": {"hp": 15, "str": 1},
        "Mountain GOAT": {"hp": 24,"str": 3},
        "Vendetta,The Lonesome Tailor": {"hp":35, "str": 5},
        "Oboromaru, The Master": {"hp":32, "str": 3},
        

        #Tung Town regular enemies
        "Menzai, the Teacher": {"hp": 30, "str": 5},
        "Tung Bishop": {"hp": 22, "str": 2},
        "Student With Passion": {"hp": 17, "str": 2},
        "Student With Integrity": {"hp": 15, "str": 2},
        "Determined Student": {"hp": 20, "str": 3},
        "Student With Depression": {"hp": 10, "str": 1},
        "Tung Knight": {"hp":22, "str": 4}
        #Regular enemyler adı geçen final mekanlara giden yolda encounterlanabilen enemyler.
    }

    return {"name": name, "hp": ENEMIES[name]["hp"], "str": ENEMIES[name]["str"]}

def start_fight(playerchar, enemy):
    enemy_hp=enemy["hp"]
    player_hp=20+playerchar.battlestats["vit"]*3 #vit * 3 mantikli geldi
    base_hp = player_hp#Encounter başındaki temel hp

    print(f"\nENCOUNTER: {enemy["name"]} (HP: {enemy_hp})")

    while enemy_hp > 0 and player_hp > 0:
        print(f"\n{playerchar.name} HP: {player_hp} | {enemy["name"]} HP: {enemy_hp}")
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
            if enemy["name"] in UNRUNNABLES:
                if enemy["name"] == "Dawn, Shadow of Oneself":
                    print("Dawn, Shadow of Oneself:\nYou may have run before...\nBut you cannot RUN from your destiny!")
                else:
                    print("You're in a bossfight...\nCan't RUN!")
            else:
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
            if enemy["name"] == "Dawn, Shadow of Oneself":
                input("Hah, if I would've known all the others before me were this weak... ")
                input("I might've gone easy on you.")
                exit()
            print("Game over... YOU LOSE.")
            exit()
    print(f"You defeated {enemy["name"]}!")
    if enemy["name"] == "Dawn, Shadow of Oneself":
        input("If I'm defeated then...")
        input("I have failed as the last protector of humanity...")
        input("Thus the world was covered darkness...")
        print("GAME OVER: YOU WIN!")
        print("See README.md for feature credits")     
    return "VICTORY"