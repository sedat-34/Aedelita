from room import Room
def return_rooms():
    rooms = {
        "Test Room" : Room(
            "Test Room", 
            ["PIRATETOKEN"],
            {"N": "Test Room 2"}),
        "Test Room 2" : Room(
            "Test Room 2",
            ["GOLDEN_TETO", "GOLDEN_TETO", "PIRATETOKEN"],
            {"S": "Test Room"}
        )
    }
    return rooms