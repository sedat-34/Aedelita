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

ROOM_SCALE = {
    #room: (HP multiplier, STR multiplier). Every enemy in a room gets the same multipliers,
    #so enemies keep their original strength relative to each other inside each room.
    "Dirt Path": (1.8, 1.4),
    "Grass Path": (1.8, 1.4),
    "Path Leading To A Town": (1.8, 1.4),
    "Small Path": (1.8, 1.4),
    "South Path": (1.8, 1.4),
    "Busy Dojo": (1.85, 1.47),
    "Lush Cave": (2.02, 1.53),
    "Really Expensive House": (2.2, 1.6),
    "Sand Garden": (2.2, 1.6),
    "Shrine Smelling Like Burnt Roses": (2.2, 1.6),
    "Small Hut": (2.2, 1.6),
    "Tung Shrine": (2.2, 1.6),
    "Big Hut": (2.6, 1.8),
    "Cave With Water Dripping": (2.6, 1.8),
    "Crimson Needleworks": (2.18, 1.65),
    "Maru Shrine": (2.6, 1.8),
    "Oscar's Spot": (2.52, 1.77),
    "Path With A Flower": (2.6, 1.8),
    "Serpent's Residence": (1.79, 1.5),
    "Shrine Of Celebration": (2.6, 1.8),
    "Chieftain's Office": (2.73, 1.91),
    "Eido Central Estate": (1.5, 1.41),
    "Graveyard Of Dead Heroes": (2.04, 1.65),
    "Jade Shrine": (3.0, 2.0),
    "Large Opening": (3.0, 2.0),
    "Affordable House": (3.4, 2.2),
    "Tranquil Shore": (3.71, 2.3),
}

def hit(strength):
    return round(random.randint(1,5) * strength, 1)

HEAL_FRACTION = 0.25#A POTION heals 25% of max HP (the original +5 HP was 25% of the 20 HP base)

def return_enemy(name, room_key=None):
    ENEMIES = {
        #Final Boss
        "Dawn, Shadow of Oneself": {"hp": 60, "str": 8},

        #Bosses
        "Khan Ye, Ruler of Humanity": {"hp": 50, "str": 6},#Eido Boss
        "Wara Wayami, Osoroshimono": {"hp": 50, "str": 6},#Howling Cavern Boss
        "Dirk, de Zachte Vuist": {"hp": 50, "str": 4},#Tung Town Boss

        #Eido regular enemies
        "Si-a-circil": {"hp": 40 , "str": 5},
        "Chiyo": {"hp": 28, "str": 3},
        "Vault-urr": {"hp": 21, "str": 2},
        "Futaba": {"hp": 100, "str": 0},
        "Poor Fisherman":{"hp": 10, "str": 1},
        "Sashimi Master": {"hp": 18, "str": 3},
        "Estate Butler": {"hp": 20,"str": 2},
        "Chief Estate Butler": {"hp": 23,"str": 4},
        "Serpent of the Si": {"hp": 28,"str": 2},
        "Fang of the Si": {"hp": 25,"str": 3},
        "Miku Nakano": {"hp": 26, "str": 3},
        "Chiyori": {"hp": 24, "str": 3},

        
        #Howling Cavern regular enemies
        "Stone Man": {"hp": 22, "str": 3},
        "Sir Oscar the III": {"hp": 40, "str": 5},
        "Rock Golem": {"hp": 17, "str": 3},
        "Lonesome Cave Diver": {"hp": 13, "str": 1},
        "Mountain GOAT": {"hp": 24,"str": 3},
        "Vendetta,The Lonesome Tailor": {"hp":40, "str": 5},
        "Oboromaru, The Master": {"hp":38, "str": 5},
        "Ox Of The Crimson Moon":{"hp":30, "str":3},
        

        #Tung Town regular enemies
        "Menzai, the Teacher": {"hp": 45, "str": 5},
        "Tung Bishop": {"hp": 24, "str": 2},
        "Student With Passion": {"hp": 17, "str": 2},
        "Student With Integrity": {"hp": 15, "str": 2},
        "Determined Student": {"hp": 20, "str": 3},
        "Student With Depression": {"hp": 10, "str": 1},
        "Tung Knight": {"hp":28, "str": 3.5}
        #Regular enemyler adı geçen final mekanlara giden yolda encounterlanabilen enemyler.
    }

    hp_m, str_m = ROOM_SCALE.get(room_key, (1, 1))
    return {"name": name, "hp": round(ENEMIES[name]["hp"] * hp_m), "str": round(ENEMIES[name]["str"] * str_m, 1)}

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
            enemy_hp = round(enemy_hp - dmg, 1)
            print(f"You dealt {dmg} damage to {enemy["name"]} !")

            if enemy_hp > 0:
                edmg = hit(enemy["str"])
                player_hp = round(player_hp - edmg, 1)
                print(f"{enemy["name"]} dealt {edmg} damage to you!")
        elif action == "INVENTORY":
            playerchar.print_inventory()

        elif action == "HEAL":
            if "POTION" in playerchar.inventory:
                playerchar.inventory.remove("POTION")
                player_hp = round(player_hp + base_hp * HEAL_FRACTION, 1)
                if player_hp > base_hp:
                    player_hp = base_hp
                print(f"You used a POTION your HP is now {player_hp}")

                edmg = hit(enemy["str"])
                player_hp = round(player_hp - edmg, 1)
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
                    edmg = hit(enemy["str"])
                    player_hp = round(player_hp - edmg, 1)
                    print(f"You failed to escape and {enemy["name"]} dealt {edmg} damage to you!")

        else:
            print("Invalid action. Please choose ATTACK, INVENTORY, HEAL, or RUN")

        if player_hp <= 0:
            print(f"You have been defeated by {enemy["name"]}!")
            if enemy["name"] == "Dawn, Shadow of Oneself":
                input("Hah, if I would've known all the others before me were this weak... ")
                input("I might've gone easy on you.")
            exit()
    print(f"You defeated {enemy["name"]}!")
    if enemy["name"] == "Dawn, Shadow of Oneself":
        input("If I'm defeated then...")
        input("I have failed as the last protector of humanity...")
        input("Thus the world was covered in darkness...")
        input("GAME OVER: YOU WIN!")
        input("See README.md for feature credits")     
        exit()
    return "VICTORY"