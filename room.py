class Room: #Oyun dünyasında dolaşırken bulunabilen herhangi bir oda (Miniboss 1 odası, ara yol vs.)
    def __init__(self, name = "", contents = {}, exits = None):
        self.name = name#Key of the room in RoomManager.rooms dict.
        self.contents = contents #List of anything you can interact with (chests, mirrors, etc.). Strings values.
        if not exits:
            self.exits = [self.name]
        else:
            self.exits = exits #Format: en fazla 4 ögeli bir array.
    
    def walk(self):
        for object in self.contents:
            print(object.upper())