from random import randint

ITEM_SCALE = 0.4#Every item gives 40% of its listed stats. Relative item values are unchanged.

ITEMS = {
    "ASHES" : {
        "str": 1,
        "int": -1,
        "vit": -1
    },
    "BAT" : {
        "str": 2,
        "agi": 1
    },
    "BURNT WOOD" : {
        "agi": 1,
        "str": 1,
        "vit": -2
    },
    "BROKEN HILT" : {
        "str": 1,
        "vit": -1
    },
    "ARROW HEAD" : {
        "str": 1,
        "vit":-1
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
        "str": 1,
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
        "agi": 1,
        "vit":-1
    },
    "VENOM" : {
        "vit": -2,
        "str" : 2
    },
    "GOLDEN DANDELION" : {
        "vit": 4,
        "str": -1,
        "int": 1
    },
    "FRESH GRASS" : {
        "agi": 1
    },
    "FILES": {
        "int": 1
    },
    "SAND" : {
        "agi": 1,
        "int": -1
    },
    "BROKEN OAR" : {
        "str": 1,
        "vit": -1
    },
    "PEBBLE" : {
        "str": 1,
    },
    "DUALITY": {
            "vit": 2,
            "str": -2
        },
    "VERITY": {
        "int": 8,
        "vit":4
    },
    "CLOTHING":{
        "vit": 1
    },
    "CLOTH":{
        "vit":1
    },
    "IRON ARMOR":{
        "vit":2
    },
    "TRUE KNIFE":{
        "str":2
    },
    "HEART LOCKET":{
        "vit":2
    },
    "ACTUAL HEART":{
    "vit": 2,
    "agi":-1,
    "str":-1
    },
    "GREAT HAMMER":{
        "str":2
    },
    "NAIL":{
        "str": 1,
        "vit":-1
    },
    "COIN":{
        "int":1,
        "agi":-1
    },
    "COUGHING BABY":{
        "str":-1,
        "vit":-1
    },
    "RIDICULOUS GRIT":{
        "str":1,
        "vit":1
    },
    "PIECE OF CRIMSON CLOTHING":{
        "str":2,
        "vit":2
    },
    "CLAWS":{
        "str":4
    },
    "DAWNBREAK":{
        "str":8,
        "vit":8
        },
    "SUNDOWN":{
        "str":-8,
        "vit":-8
    },
    "PENUMBRA":{
        "str": -6,
        "vit": -4,
        "int": 8
    },
    "VAMPIRE MASK":{
        "vit":5,
        "str":3,
        "agi":-5
    },
    "GUN":{
        "str": 6,
        "agi": -2,
        "int":-2
    }
}

def applyStat(player, item):
    if item not in ITEMS:
        print("You tried to absorb the item...\nBut it was not defined.")
    else:
        for stat in ITEMS[item]:
            player.battlestats[stat] += ITEMS[item][stat] * ITEM_SCALE
            player.battlestats[stat] = round(max(player.battlestats[stat], 0), 2)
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