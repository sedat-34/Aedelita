import rooms
class RoomManager: #Oyuncunun bulunduğu odayla etkileşimi, 
    def __init__(self, playerchar, currentRoomKey = "Spawnpoint"):
        self.rooms = rooms.return_rooms()
        self.currentRoomKey = currentRoomKey
        self.player = playerchar

    def parseCommand(self, command):
        if command.split() != []:
            command = command.upper() #Hepsini büyük harf yap. "insPEcT sIgn" -> "INSPECT SIGN"
            command = command.split() #Girdiyi komut ve argümana ayır. "INSPECT SIGN" -> ["INSPECT", "SIGN"]
            #TODO: Komutlar kesinleşince tam akışı al.
            match command[0]:
                case "WALK":
                    #TODO: When enemy definitions are done, add a chance for an encounter.
                    print(f"You walked around in {self.rooms[self.currentRoomKey].name}!")
                    print(f"You saw the following:")
                    self.rooms[self.currentRoomKey].walk()
                    #Rastgele encounter mekaniği ekle?
                
                case "GET":
                    if len(command) < 2:
                        print("Usage: GET [OBJECTNAME]")
                    else:
                        if command[1] in self.rooms[self.currentRoomKey].contents:
                            self.player.inventory.append(command[1])
                            self.rooms[self.currentRoomKey].contents.remove(command[1])
                            print(f"Got the {command[1]}! Check your INVENTORY.")
                        else:
                            print(f"You tried acquiring with the {command[1]}...\nBut it wasn't in this room.")
                
                case "STATS":
                    self.player.print_stats()

                case "INVENTORY":
                    self.player.print_inventory()

                case "GO":
                    if len(command) > 1:
                        if command[1] in self.rooms[self.currentRoomKey].exits.keys():
                            self.currentRoomKey = self.rooms[self.currentRoomKey].exits[command[1]]
                            print(f"You are now in {self.currentRoomKey}")
                        else:
                            print("You can't go that way.\nTry using GO without a direction.")
                    else:
                        print("You look for exits and see the following:")
                        for direction, room in self.rooms[self.currentRoomKey].exits.items():
                            print(f"{direction}: {room}")
                    

                case "HELP":
                    print(f"""
You are currently in {self.rooms[self.currentRoomKey].name}

COMMANDS:
WALK - Walk around the area you're currently in. Lists objects to ACQUIRE.
GET [OBJECTNAME] - GET the named object and it put in your inventory. No spaces in names.
STATS - Display your battle stats (vitality, strength etc.)
INVENTORY - Display your items
GO [Optional: DIRECTION] - Go to the room in the given direction. If no direction is given, your available rooms will be listed.
HELP - Display this list of commands
                    """)
                
                case _:
                    print("Invalid command.\nTry HELP.")
        else:
            print("Please input a command to interact.\n(Try HELP)")