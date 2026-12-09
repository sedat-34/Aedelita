from room import Room
def return_rooms():
    rooms = {
        "Spawnpoint" : Room(
            "Spawnpoint", 
            ["PIRATETOKEN","ASHES","ASHES","ASHES","BURNT WOOD",
             "BURNT WOOD","BROKEN HILT","ARROW HEAD","ARROW HEAD","ROCK","ROCK","BROKEN HILT"],
            {"N": "TUNG TOWN",
             "E": "Howling Cavern",
             "S": "Eido"},
             ["Si-a-circil"],#Combati denemek için spawnpointe bir enemy ekledim. Sonra silin. -Sedat 8 Aralık.
             ),
        "TUNG TOWN" : Room(
            "TUNG TOWN",
            ["GOLDEN TETO", "GOLDEN TETO", "STICK","STICK"],
            {"S": "Spawnpoint",
             "N": "Dirt Path",
             "NE": "Grass Path"},
             ["Si-a-circil"],
        ),
        "Small Hut" : Room(
            "Small Hut",
            ["BAT", "BAT", "FISH", "FISH", "SPEAR", "STICK"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Maru Shrine" : Room(
            "Maru Shrine",
            ["TALISMAN", "INCENSE", "INCENSE", "INCENSE"],
            {"W": "Small Hut",
             "E": "Big Hut"}
                ),
                "Grass Path" : Room(
            "Grass Path",
            ["FRESH GRASS", "Fresh Grass", "CHEST"],
            {"NW": "Tung Shrine",
             "SW": "TUNG TOWN",
             "NE": "Busy Dojo"}
                ),
        "Busy Dojo" : Room(
            "Busy Dojo",
            ["Wooden Sword","Gi"],
            {"SW": "Grass Path",
             "N": "Big Hut"}
                ),
        "Dirt Path" : Room(
            "Dirt Path",
            ["CHEST", "ROCK","ROCK"],
            {"S": "TUNG TOWN",
             "N": "Small Hut"}
                ),
        "Big Hut" : Room(
            "Big Hut",
            ["ROCK"],
            {"S": "Busy Dojo",
             "SE": "Chieftain's Office",
             "W": "Maru Shrine"}
                ),
        "Tung Shrine" : Room(
            "Tung Shrine",
            ["TALISMAN","INCENSE","INCENSE","INCENSE","PIRATETOKEN"],
            {"SE": "Grass Path"}
                ),
        "Chieftain's Office" : Room(
                    "Chieftain's Office",
                    ["FILES","FILES","FILES","BOOK","BOOK","BOOK",],
                    {"NW": "Big Hut",
                     "?": "Tranquil Shore",
                     "BACK": "Tung Town"}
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
             "?": "Tranquil Shore"}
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
            ["POTION"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Sand Garden" : Room(
            "Small Hut",
            ["POTION"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Serpent's Residence" : Room(
            "Serpent's Residence",
            ["POTION"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Path Leading To A Town" : Room(
            "Path Leading To A Town",
            ["POTION"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Jade Shrine" : Room(
            "Jade Shrine",
            ["TALISMAN","INCENSE","INCENSE","INCENSE"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Shrine Of Celebration" : Room(
                    "Shrine Of Celebration",
                    ["TALISMAN","INCENSE","INCENSE","INCENSE"],
                    {"S": "Dirt Path",
                     "E": "Maru Shrine"}
                        ),
        "Hope Shrine" : Room(
                    "Hope Shrine",
                    ["TALISMAN","INCENSE","INCENSE","INCENSE"],
                    {"S": "Dirt Path",
                     "E": "Maru Shrine"}
                        ),
        "Tranquil Shore" : Room(
                    "Tranquil Shore",
                    ["SAND", "SAND", "RED SAND","BROKEN OAR"],
                    {"E": "Spawnpoint"}#remove the spawnpoint after
                        )                  
    }
    return rooms