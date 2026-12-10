import rooms
import random
import combat
class Parser: #Oyuncunun bulunduğu odayla etkileşimi, 
    def __init__(self, playerchar, currentRoomKey = "Spawnpoint"):
        self.rooms = rooms.return_rooms()
        self.currentRoomKey = currentRoomKey
        self.player = playerchar

    def parseCommand(self, command):
        if command.split() != []:
            command_list = command.upper().strip().split()#Komutu listeye ayır ve büyük harf yap.
            command = command_list[0]#Listenin ilk elemanı işlenen komut (GO, WALK vs.)
            match command:
                case "WALK":
                    print(f"You walked around in {self.rooms[self.currentRoomKey].name}!")
                    print("You saw the following:")
                    self.rooms[self.currentRoomKey].walk()
                    #Rastgele encounter mekaniği.
                    if len(self.rooms[self.currentRoomKey].enemies) > 0:#Enemy varsa
                        rand = random.randint(1,5)#%20 encounter ihtimali
                        if rand >= 5:
                            enemy = self.rooms[self.currentRoomKey].enemies[random.randint(0, len(self.rooms[self.currentRoomKey].enemies) - 1)]
                            success = combat.start_fight(self.player, combat.return_enemy(enemy))
                            if success == "VICTORY":
                                self.rooms[self.currentRoomKey].enemies.remove(enemy)

                
                case "SCOUT":
                    print(f"You scouted {self.rooms[self.currentRoomKey].name} for enemies...")
                    print("You saw the following:")
                    self.rooms[self.currentRoomKey].scout()
                
                case "GET":
                    if len(command_list) < 2:
                        print("Usage: GET [OBJECTNAME]")
                    else:
                        itemname = ""
                        for i in range(len(command_list)-1):
                            if i == 0:
                                itemname += command_list[i+1]
                            else:
                                itemname += f" {command_list[i+1]}"
                        if itemname in self.rooms[self.currentRoomKey].contents:
                            self.player.inventory.append(itemname)
                            self.rooms[self.currentRoomKey].contents.remove(itemname)
                            print(f"Got the {itemname}! Check your INVENTORY.")
                        else:
                            print(f"You tried getting the {itemname}...\nBut it wasn't in this room.")
                
                case "STATS":
                    self.player.print_stats()

                case "INVENTORY":
                    self.player.print_inventory()

                case "GO":
                    if len(command_list) > 1:
                        exit = ""
                        for i in range(len(command_list)-1):
                            if i == 0:
                                exit += command_list[i+1]
                            else:
                                exit += f" {command_list[i+1]}"
                        if exit in self.rooms[self.currentRoomKey].exits.keys():
                            self.currentRoomKey = self.rooms[self.currentRoomKey].exits[exit]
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
WALK - Walk around the area you're currently in. Lists objects to GET. You may encounter an enemy.
SCOUT - SCOUTs for enemies in the room. Lists all enemies you may encounter on a WALK.
SOLVE - If you find a PUZZLE on a WALK, 
GET [OBJECTNAME] - GET the named object and it put in your inventory.
STATS - Display your battle stats (vitality, strength etc.)
INVENTORY - Display your items
GO [Optional: DIRECTION] - Go to the room in the given direction. If no direction is given, your available rooms will be listed. as Direction: Room
HELP - Display this list of commands
                    """)
                
                case _:
                    print("Invalid command.\nTry HELP.")
        else:
            print("Please input a command to interact.\n(Try HELP)")