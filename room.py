class Room: #Oyun dünyasında dolaşırken bulunabilen herhangi bir oda (Miniboss 1 odası, ara yol vs.)
    def __init__(self, name = "", contents = {}, exits = None):
        self.name = name#Key of the room in RoomManager.rooms dict.
        self.contents = contents #List of anything you can interact with (chests, mirrors, etc.). Strings values.
        if not exits:
            self.exits = [self.name]
        else:
            self.exits = exits #Format: en fazla 4 ögeli bir dict. Keyler N, E, S, W (Kuzey Güney Doğu ve Batı için)
    
    def walk(self):
        if len(self.contents) > 0:
            count = {}
            for item in self.contents:
                if item in count.keys():
                    count[item] += 1
                else:
                    count[item] = 1
            for trueitem in count:
                print(f"{trueitem} x{count[trueitem]}")
        else:
            print("There are no items in the room.")