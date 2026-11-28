from room import Room
import rooms
class RoomManager: #Oyuncunun bulunduğu odayla etkileşimi, 
    def __init__(self, playerchar, currentRoomKey = "Test Room"):
        self.rooms = rooms.return_rooms()
        self.currentRoomKey = currentRoomKey
        self.player = playerchar

    def parseCommand(self, command):
        if command != "":
            command = command.upper() #Hepsini büyük harf yap. "insPEcT sIgn" -> "INSPECT SIGN"
            command = command.split() #Girdiyi komut ve argümana ayır. "INSPECT SIGN" -> ["INSPECT", "SIGN"]
            #TODO: Komutlar kesinleşince tam akışı al.
            match command[0]:
                case "WALK":
                    print(f"You walked around in {self.rooms[self.currentRoomKey].name}!")
                    print(f"You saw the following:")
                    self.rooms[self.currentRoomKey].walk()
                    #Rastgele encounter mekaniği ekle?
                
                case "INTERACT":
                    if len(command) < 2:
                        print("Usage: INTERACT [OBJECTNAME]")
                    else:
                        interactionText = self.rooms[self.currentRoomKey].interact(command[1])
                        print(interactionText)
                
                case "STATS":
                    self.player.print_stats()

                case "HELP":
                    print(f"""
You are currently in {self.rooms[self.currentRoomKey].name}

COMMANDS:
WALK - Walk around the area you're currently in. Lists objects to interact with.
INTERACT [OBJECTNAME] - Interact with the named object: Must contain no spaces within [OBJECTNAME].
STATS - Display your battle stats (vitality, strength etc.)
HELP - Display this list of commands
                    """)
                
                case _:
                    print("What? You didn't do that?")
        else:
            print("Please input a command to interact. (Try HELP)")