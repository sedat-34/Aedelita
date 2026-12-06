from room import Room
def return_rooms():
    rooms = {
        "Spawnpoint" : Room(
            "Spawnpoint", 
            ["PIRATETOKEN","ASHES","ASHES","ASHES","BURNT_WOOD",
             "BURNT_WOOD","BROKEN_HILT","ARROW_HEAD","ARROW_HEAD","ROCK","ROCK","BROKEN_HILT"],
            {"N": "TUNG TOWN",
             "E": "Howling Cavern",
             "S": "Eido"}),
        "TUNG TOWN" : Room(
            "TUNG TOWN",
            ["GOLDEN_TETO", "GOLDEN_TETO", "STICK","STICK"],
            {"S": "Spawnpoint",
             "?": "Tranquil Shore"}
        ),
        "Howling Cavern" : Room(
            "Howling Cavern",
            ["PEBBLE", "PEBBLE", "COPPER","ROCK",],
            {"W": "Spawnpoint",
             "?": "Tranquil Shore"}
                ),
        "Eido": Room(
            "Eido",
            ["COIN", "ROYAL_PASS", "PIRATETOKEN","GOLDEN_DANDELION"],
            {"N": "Spawnpoint",
             "?": "Tranquil Shore"}
                ),
        "Tranquil Shore" : Room(
                    "Tranquill Shore",
                    ["SAND", "SAND", "RED_SAND","BROKEN_OAR"],
                    {"E": "Spawnpoint"}#remove the spawnpoint after
                        )                  
    }
    return rooms