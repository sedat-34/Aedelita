from room import Room
def return_rooms():
    rooms = {
        "Spawnpoint" : Room(
            "Spawnpoint", 
            ["PIRATETOKEN",
            "ASHES","PUZZLE","ASHES","ASHES","BURNT WOOD",
             "BURNT WOOD","BROKEN HILT","ARROW HEAD","ARROW HEAD","ROCK","ROCK","BROKEN HILT"],
            {"N": "TUNG TOWN",
             "E": "Howling Cavern",
             "S": "Eido",
             "?": "Tranquil Shore",
             "A": "A"},#delete option to go to tranquil shore after testing!!! -Berke 10 Aralık.
             ["Si-a-circil",],#Combati denemek için spawnpointe bir enemy ekledim. Sonra silin. -Sedat 8 Aralık.
             ),
        "TUNG TOWN" : Room(
            "TUNG TOWN",
            ["GOLDEN TETO", "GOLDEN TETO", "STICK","STICK"],
            {"S": "Spawnpoint",
             "N": "Dirt Path",
             "NE": "Grass Path"},
             
        ),
        "Small Hut" : Room(
            "Small Hut",
            ["BAT", "BAT", "FISH", "FISH", "SPEAR", "STICK"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"},
             ["Student With Integrity"]
                ),
        "Maru Shrine" : Room(
            "Maru Shrine",
            ["TALISMAN", "INCENSE", "INCENSE", "PUZZLE", "INCENSE"],
            {"W": "Small Hut",
             "E": "Big Hut"},
             ["Student With Depression"]
                ),
                "Grass Path" : Room(
            "Grass Path",
            ["FRESH GRASS", "FRESH GRASS", "CHEST"],
            {"NW": "Tung Shrine",
             "SW": "TUNG TOWN",
             "NE": "Busy Dojo"},
             ["Student With Integrity","Determined Student"]
                ),
        "Busy Dojo" : Room(
            "Busy Dojo",
            ["WOODEN SWORD","GI"],
            {"SW": "Grass Path",
             "N": "Big Hut"},
             ["Student With Integrity","Determined Student","Determined Student","Menzai, the Teacher"]
                ),
        "Dirt Path" : Room(
            "Dirt Path",
            ["CHEST", "ROCK","ROCK"],
            {"S": "TUNG TOWN",
             "N": "Small Hut"},
             ["Student With Depression"]
                ),
        "Big Hut" : Room(
            "Big Hut",
            ["ROCK"],
            {"S": "Busy Dojo",
             "SE": "Chieftain's Office",
             "W": "Maru Shrine"},
             ["Student With Passion","Student With Passion","Student With Integrity"]
                ),
        "Tung Shrine" : Room(
            "Tung Shrine",
            ["TALISMAN","INCENSE","PUZZLE","INCENSE","INCENSE","PIRATETOKEN"],
            {"SE": "Grass Path"},
            ["Tung Bishop","Tung Bishop","Tung Knight"]
                ),
        "Chieftain's Office" : Room(
            "Chieftain's Office",
            ["FILES","FILES","SHARD OF MEMORY","BOOK","BOOK","PUZZLE"],
            {"NW": "Big Hut",
            "?": "Tranquil Shore",
            "BACK": "Tung Town"},
            ["Tung Knight","Tung Knight","Tung Knight","Tung Knight","Dirk, de Zachte Vuist"]
                        ),
        "Howling Cavern" : Room(
            "Howling Cavern",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"W": "Spawnpoint",
             "?": "Tranquil Shore"}
                ),
        "Eido": Room(
            "Eido",
            ["COIN", "ROYAL PASS", "PIRATETOKEN","GOLDEN DANDELION"],
            {"N": "Spawnpoint",
             "SE": "Path Leading To A Town",
             "WS": "Hope Shrine"}
                ),
        "Really Expensive House" : Room(
            "Really Expensive House",
            ["POTION"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Affordable House" : Room(
            "Small Hut",
            ["POTION"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Eido Central Estate" : Room(
            "Small Hut",
            ["POTION","SHARD OF MEMORY"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Sand Garden" : Room(
            "Small Hut",
            ["POTION","PUZZLE","SAND","SAND","ROCK"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Serpent's Residence" : Room(
            "Serpent's Residence",
            ["POTION","PUZZLE","VENOM","VENOM","POTION"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"},
             ["Si-a-circil"]
                ),
        "Path Leading To A Town" : Room(
            "Path Leading To A Town",
            ["POTION","GOLDEN DANDELION","COIN","ROCK"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Jade Shrine" : Room(
            "Jade Shrine",
            ["TALISMAN","PUZZLE","INCENSE","INCENSE","INCENSE"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Shrine Of Celebration" : Room(
                    "Shrine Of Celebration",
                    ["TALISMAN","PUZZLE","INCENSE","INCENSE","INCENSE"],
                    {"S": "Dirt Path",
                     "E": "Maru Shrine"}
                        ),
        "Howling Cavern" : Room(
            "Howling Cavern",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"W": "Spawnpoint"}
                ),
        "Path With A Flower" : Room(
            "Path With A Flower",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"W": "Spawnpoint"}
                ),
        "Lush Cave" : Room(
            "Lush Cave",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"W": "Spawnpoint"}
                ),
        "East Path" : Room(
            "East Path",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"W": "Spawnpoint"}
                ),
        "North Path" : Room(
            "North Path",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"W": "Spawnpoint"}
                ),
        "Large Opening" : Room(
            "Large Opening",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"W": "Spawnpoint"}
                ),
        "Small Path" : Room(
                    "Small Path",
                    ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
                    {"B": "Spawnpoint"}
                        ),
        "Hope Shrine" : Room(
                    "Hope Shrine",
                    ["TALISMAN","INCENSE","PUZZLE","INCENSE","INCENSE"],
                    {"NE": "Eido"}
                        ),
        "Cave With Water Dripping" : Room(
            "Cave With Water Dripping",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"W": "Spawnpoint"}
                ),
        "Oscar's Spot" : Room(
            "Oscar's Spot",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"W": "Spawnpoint"}
                ),
        "Graveyard Of Dead Heros" : Room(
                    "Graveyard Of Dead Heros",
                    ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
                    {"W": "Spawnpoint"}
                        ),
        "Shrine Smelling Like Burnt Roses" : Room(
                    "Shrine Smelling Like Burnt Roses",
                    ["TALISMAN","INCENSE","INCENSE","INCENSE",
                     "PUZZLE","ASHES","ASHES","CHEST"],
                    {"W": "Spawnpoint"}
                        ),
        "Fox Shrine" : Room(
                    "Fox Shrine",
                    ["TALISMAN","INCENSE","INCENSE","INCENSE",
                     "PUZZLE"],
                    {"W": "Spawnpoint"}
                        ),
        "Tranquil Shore" : Room(
                    "Tranquil Shore",
                    ["SAND", "SAND", "RED SAND","BROKEN OAR","SHARD OF MEMORY"],
                    {"E": "Spawnpoint"},
                    ["Dawn, Shadow of Oneself"]#remove the spawnpoint after
                        )                  
    }
    return rooms