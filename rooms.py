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
            ["GOLDEN TETO", "GOLDEN TETO", "Stick","Stick"],
            {"S": "Spawnpoint",
             "N": "Dirt Path",
             "NE": "Grass Path"}
        ),
        "Small Hut" : Room(
            "Small Hut",
            ["Bat", "Bat", "Fish", "Fish", "Spear", "Stick"],
            {"S": "Dirt Path",
             "E": "Maru Shrine"}
                ),
        "Maru Shrine" : Room(
            "Maru Shrine",
            ["Talisman", "Incense", "Incense", "Incense"],
            {"W": "Small Hut",
             "E": "Big Hut"}
                ),
                "Grass Path" : Room(
            "Grass Path",
            ["Fresh Grass", "Fresh Grass", "Paper"],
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
            ["ROCK"],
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
            ["Talisman","Incense","Incense","Incense","PIRATETOKEN"],
            {"SE": "Grass Path"}
                ),
        "Chieftain's Office" : Room(
                    "Chieftain's Office",
                    ["Files","Files","Files","Book","Book","Book",],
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
        "Tranquil Shore" : Room(
                    "Tranquil Shore",
                    ["SAND", "SAND", "RED SAND","BROKEN OAR"],
                    {"E": "Spawnpoint"}#remove the spawnpoint after
                        )                  
    }
    return rooms