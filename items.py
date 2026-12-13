from random import randint

ITEMS = {
    "ASHES" : {
        "str": 1,
        "int": 3,
        "vit": -1
    },
    "BAT" : {
        "str": 2,
        "agi": 1
    },
    "BURNT WOOD" : {
        "agi": -0.5,
        "int": 1,
        "vit": -2
    },
    "BROKEN HILT" : {
        "str": 1,
    },
    "ARROW HEAD" : {
        "str": 1,
    },
    "ROCK" : {
        "str": 1,
        "agi": -1
    },
    "STICK" : {
        "str": 1,
    },
    "FISH" : {
        "vit": 2,
    },
    "SPEAR" : {
        "str": 2,
    },
    "TALISMAN" : {
        "int": 2,
        "vit": 1
    },
    "INCENSE" : {
        "int": 1,
        "vit": 1,
    },
    "WOODEN SWORD" : {
        "str": 2,
    },
    "GI" : {
        "str": 0.6,
        "vit": 1
    },
    "SHARD OF MEMORY" : {
        "str": 2,
        "int": 2,
        "agi": 2,
        "vit": 2,
    },
    "BOOK" : {
        "int": 3
    },
    "STRING" :{
        "vit": 1,
        "str": 1,
        "agi": -1
    },
    "COPPER":{
        "int": 1,
        "agi": 1,
        "str": -1
    },
    "NEEDLE" : {
        "str": 1,
        "agi": 0.2
    },
    "VENOM" : {
        "vit": -0.8,
        "str" : 2
    },
    "GOLDEN DANDELION" : {
        "vit": 4,
        "str": -0.5,
        "int": 0.5
    },
    "FRESH GRASS" : {
        "agi": 1
    },
    "FILES": {
        "int": 1
    },
    "SAND" : {
        "agi": 1,
        "int": -0.1
    },
    "BROKEN OAR" : {
        "str": 0.3,
        "vit": -0.2
    },
    "PEBBLE" : {
        "str": 1,
    },
    "DUALITY": {
            "vit": 1.3,
            "str": -0.5
        },
    "VERITY": {
        "int": 3,
        "vit":-1
    }
}

def applyStat(player, item):
    if item not in ITEMS:
        print("You tried to absorb the item...\nBut it was not defined.")
    else:
        for stat in ITEMS[item]:
            player.battlestats[stat] += ITEMS[item][stat]
            player.battlestats[stat] = max(player.battlestats[stat], 0)
        print(f"Absorbed the {item}!\nCheck your upgraded STATS.")
    player.inventory.remove(item)

def useItem(player, item):
    if item == "CHEST":
        randomId = randint(0, len(ITEMS)-1)
        itemlist = list(ITEMS.keys())
        item = itemlist[randomId]
        player.inventory.append(item)
        player.inventory.remove("CHEST")
        print(f"You found {item}!")
    elif item == "PUZZLE":
        print("This PUZZLE shouldn't be in your inventory.")
        player.inventory.remove("PUZZLE")
    elif item == "POTION":
        print("Potions must be used in fights.")
    else:
        applyStat(player, item)