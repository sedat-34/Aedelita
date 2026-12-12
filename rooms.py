from room import Room
def return_rooms():
    rooms = {
        "Spawnpoint" : Room(
            "Spawnpoint", 
            ["PIRATETOKEN",
            "ASHES","PUZZLE","ASHES","ASHES","BURNT WOOD",
             "BURNT WOOD","BROKEN HILT","ARROW HEAD","ARROW HEAD","ROCK","ROCK","BROKEN HILT"],
            {"N": "TUNG TOWN",
             "S": "Howling Cavern",
             "E": "Eido",
             "TEST": "TestRoom"},
             ["Si-a-circil",],#Combati denemek için spawnpointe bir enemy ekledim. Sonra silin. -Sedat 8 Aralık.
             ),
        "TestRoom" : Room(
            "Spawnpoint", 
            ["PIRATETOKEN",
            "ASHES","PUZZLE","ASHES","ASHES","BURNT WOOD",
             "BURNT WOOD","BROKEN HILT","ARROW HEAD","ARROW HEAD","ROCK","ROCK","BROKEN HILT"],
             {"UNTEST": "Spawnpoint"},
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
            "BACK": "TUNG TOWN"},
            ["Tung Knight","Tung Knight","Tung Knight","Tung Knight","Dirk, de Zachte Vuist"]
                        ),
        "Howling Cavern" : Room(
            "Howling Cavern",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK","ARROW HEAD"],
            {"N": "Spawnpoint",
             "S": "South Path",
             "W": "Small Path"}
                ),
        "Eido": Room(
            "Eido",
            ["GOLDEN DANDELION","PEBBLE","ROCK","SPEAR"],
            {"N": "Spawnpoint",
             "SE": "Path Leading To A Town",
             "NE": "Hope Shrine"}
                ),
        "Really Expensive House" : Room(
            "Really Expensive House",
            ["POTION","PUZZLE"],
            {"E": "Shrine Of Celebration",
             "W": "Hope Shrine"},
             ["Futaba","Miku Nakano"]
                ),
        "Affordable House" : Room(
            "Affordable House",
            ["POTION","PUZZLE"],
            {"S": "Jade Shrine",
             "E": "Eido Central Estate"},
             ["Chiyo","Chiyori",""]
                ),
        "Eido Central Estate" : Room(
            "Eido Central Estate",
            ["POTION","SHARD OF MEMORY"],
            {"W": "Affordable House",
             "N": "Shrine Of Celebration",
             "BACK": "Eido"},
             ["Khan Ye, Ruler of Humanity","Chief Estate Butler","Estate Butler"]
                ),
        "Sand Garden" : Room(
            "Sand Garden",
            ["POTION","PUZZLE","SAND","SAND","ROCK"],
            {"N": "Path Leading To A Town",
             "E": "Serpent's Residence"},
             ["Estate Butler","Estate Butler","Serpent of the Si"]
                ),
        "Serpent's Residence" : Room(
            "Serpent's Residence",
            ["POTION","PUZZLE","VENOM","VENOM","POTION"],
            {"W": "Sand Garden",
             "E": "Jade Shrine"},
             ["Si-a-circil","Fang of the Si","Serpent of the Si"]
                ),
        "Path Leading To A Town" : Room(
            "Path Leading To A Town",
            ["POTION","GOLDEN DANDELION","COIN","ROCK"],
            {"NW": "Eido",
             "S": "Sand Garden"},
             ["Sashimi Master","Poor Fisherman","Poor Fisherman"]
                ),
        "Jade Shrine" : Room(
            "Jade Shrine",
            ["TALISMAN","PUZZLE","INCENSE","INCENSE","INCENSE"],
            {"N": "Affordable House",
             "W": "Serpent's Residence"},
             ["Poor Fisherman"]
                ),
        "Shrine Of Celebration" : Room(
                    "Shrine Of Celebration",
                    ["TALISMAN","PUZZLE","INCENSE","INCENSE","INCENSE"],
                    {"W": "Really Expensive House",
                     "S": "Eido Central Estate"},
                     ["Sashimi Master","Sashimi Master"]
                        ),
        "Crimson Needleworks" : Room(
            "Crimson Needleworks",
            ["BURNT WOOD","NEEDLE","NEEDLE","ROCK","STRING","STRING","FISH"],
            {"W": "Graveyard of Dead Heroes",
             "NE": "Oscar's Spot",
             "N": "Shrine Smelling Like Burnt Roses"},
            ["Vendetta,The Lonesome Tailor"]
                ),
        "Path With A Flower" : Room(
            "Path With A Flower",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"N": "Fox Shrine",
             "S": "Large Opening"}
                ),
        "Lush Cave" : Room(
            "Lush Cave",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"N": "Small Path",
             "S": "Cave With Water Dripping"},
             ["Vinelad, The Overgrown"]
                ),
        "South Path" : Room(
            "South Path",
            ["COPPER", "PEBBLE", "COPPER","ROCK",],
            {"N": "Howling Cavern",
             "S": "Shrine Smelling Like Burnt Roses"},
             ["Stone Man","Lonesome Cave Diver","Lonesome Cave Diver"]
                ),
        "Large Opening" : Room(
            "Large Opening",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"E": "Cave With Water Dripping",
             "N": "Path With A Flower"},
             ["Rock Golem","Rock Golem","Rock Golem"]
                ),
        "Small Path" : Room(
                    "Small Path",
                    ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
                    {"E": "Howling Cavern",
                     "W": "Fox Shrine",
                     "S": "Lush Cave"}
                        ),
        "Hope Shrine" : Room(
                    "Hope Shrine",
                    ["TALISMAN","INCENSE","PUZZLE","INCENSE","INCENSE"],
                    {"WS": "Eido",
                     "E": "Really Expensive House"}
                        ),
        "Cave With Water Dripping" : Room(
            "Cave With Water Dripping",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"W": "Large Opening",
             "N": "Lush Cave",
             "S": "Graveyard of Dead Heroes",
             "E": "Shrine Smelling Like Burnt Roses"}
                ),
        "Oscar's Spot" : Room(
            "Oscar's Spot",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"W": "Shrine Smelling Like Burnt Roses",
             "SW":"Crimson Needleworks"},
             ["Sir Oscar the III"]
                ),
        "Graveyard Of Dead Heroes" : Room(
                    "Graveyard Of Dead Heroes",
                    ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
                    {"E": "Crimson Needleworks",
                     "N": "Cave With Water Dripping"},
                    ["Wara Wayami, Osoroshimono"]
                        ),
        "Shrine Smelling Like Burnt Roses" : Room(
                    "Shrine Smelling Like Burnt Roses",
                    ["TALISMAN","INCENSE","INCENSE","INCENSE",
                     "PUZZLE","ASHES","ASHES","PUZZLE"],
                    {"N": "South Path",
                     "S": "Crimson Needleworks",
                     "W": "Cave With Water Dripping",
                     "E":"Oscar's Spot"},
                     ["Mountain GOAT","Stone Man"]
                        ),
        "Fox Shrine" : Room(
                    "Fox Shrine",
                    ["TALISMAN","INCENSE","INCENSE","INCENSE",
                     "PUZZLE"],
                    {"S": "Path With A Flower",
                     "E": "Small Path"}
                        ),
        "Tranquil Shore" : Room(
                    "Tranquil Shore",
                    ["SAND", "SAND","ASHES", "SAND","BROKEN OAR","SHARD OF MEMORY"],
                    {"E": "Spawnpoint"},
                    ["Dawn, Shadow of Oneself"]#remove the spawnpoint after
                        )                  
    }
    return rooms