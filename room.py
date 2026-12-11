class Room: #Oyun dünyasında dolaşırken bulunabilen herhangi bir oda (Miniboss 1 odası, ara yol vs.)
    def __init__(self, name = None, contents = None, exits = None, enemies = None):
        self.name = name if name is not None else "" #Key of the room in RoomManager.rooms dict.
        self.contents = contents if contents is not None else [] #List of anything you can interact with (chests, mirrors, etc.). Strings
        self.exits = exits if exits is not None else {}
        self.enemies = enemies if enemies is not None else []
    
    def walk(self):
        roomHasPuzzle = False
        if len(self.contents) > 0:
            count = {}
            for item in self.contents:
                if item in count.keys():
                    count[item] += 1
                else:
                    count[item] = 1
            for trueitem in count:
                if trueitem == "PUZZLE":
                    roomHasPuzzle = True
                else:
                    print(f"{trueitem} x{count[trueitem]}")
        else:
            print("There are no items in the room.")
        if roomHasPuzzle:
            print("There seems to be a PUZZLE!\nTry SOLVEing it.")
    
    def scout(self):
        if len(self.enemies) > 0:
            count = {}
            for enemy in self.enemies:
                if enemy in count.keys():
                    count[enemy] += 1
                else:
                    count[enemy] = 1
            for trueenemy in count:
                print(f"{trueenemy} x{count[trueenemy]}")
        else:
            print("There are no enemies in the room.")