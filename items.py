ITEMS = {
    "ASHES" : {
        "str": 1,
        "int": 3
    }
}

def applyStat(player, item):
    if item not in ITEMS:
        print("You tried to use the item...\nBut it was not defined.")
    else:
        for stat in ITEMS[item]:
            player.battlestats[stat] += ITEMS[item][stat]
        print(f"Used the {item}!\nCheck your upgraded STATS.")
    player.inventory.remove(item)

def useItem(player, item):
    if item == "CHEST":
        print("We didn't quite add CHESTs yet.")
        player.inventory.remove("CHEST")
    else:
        applyStat(player, item)