ITEMS = {
    "ASHES" : {
        "str": 1,
        "int": 3
    },
    "BAT" : {
        "str": 3,
        "agi": 1
    },
    "BURNT WOOD" : {
        "agi": 1,
        "int": 1
    },
    "BROKEN HILT" : {
        "str": 1,
    },
    "ARROW HEAD" : {
        "str": 1,
    },
    "ROCK" : {
        "str": 1,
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
        "str": 1,
        "int": 3
    },
    "INCENSE" : {
        "str": 1,
        "int": 1,
        "agi": 1,
        "vit": 1,
    },
    "WOODEN SWORD" : {
        "str": 2,
    },
    "GI" : {#Bu ne bilmiyorum Berke, lütfen statını uygun bir şey yap. -Sedat, 11 Aralık.
        "str": 1,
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
    "PEBBLE" : {
        "str": 1,
    },
}

def applyStat(player, item):
    if item not in ITEMS:
        print("You tried to absorb the item...\nBut it was not defined.")
    else:
        for stat in ITEMS[item]:
            player.battlestats[stat] += ITEMS[item][stat]
        print(f"Absorbed the {item}!\nCheck your upgraded STATS.")
    player.inventory.remove(item)

def useItem(player, item):
    if item == "CHEST":
        print("We didn't quite add CHESTs yet.")
        player.inventory.remove("CHEST")
    elif item == "PUZZLE":
        print("This PUZZLE shouldn't be in your inventory.")
    else:
        applyStat(player, item)