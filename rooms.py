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