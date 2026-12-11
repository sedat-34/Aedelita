import rooms
import random
import combat
from items import useItem
class Parser: #Oyuncunun bulunduğu odayla etkileşimi, 
    def __init__(self, playerchar, currentRoomKey = "Spawnpoint"):
        self.rooms = rooms.return_rooms()
        self.currentRoomKey = currentRoomKey
        self.player = playerchar

    def parseCommand(self, command):
        currentRoom = self.rooms[self.currentRoomKey]
        if command.split() != []:
            command_list = command.upper().strip().split()#Komutu listeye ayır ve büyük harf yap.
            command = command_list[0]#Listenin ilk elemanı işlenen komut (GO, WALK vs.)
            match command:
                case "WALK":
                    print(f"You walked around in {currentRoom.name}!")
                    print("You saw the following:")
                    currentRoom.walk()
                    #Rastgele encounter mekaniği.
                    if len(currentRoom.enemies) > 0:#Enemy varsa
                        rand = random.randint(1,5)#%20 encounter ihtimali
                        if rand >= 5:
                            enemy = currentRoom.enemies[random.randint(0, len(currentRoom.enemies) - 1)]
                            success = combat.start_fight(self.player, combat.return_enemy(enemy))
                            if success == "VICTORY":
                                currentRoom.enemies.remove(enemy)

                case "SCOUT":
                    print(f"You scouted {currentRoom.name} for enemies...")
                    print("You saw the following:")
                    currentRoom.scout()
                
                case "SOLVE":
                    if "PUZZLE" in currentRoom.contents:
                        while "PUZZLE" in currentRoom.contents:#Account for cases where someone may have added extra puzzle items, restricts to 1 puzzle per room.
                            currentRoom.contents.remove("PUZZLE")
                        print("You attempt to solve the puzzle...")
                        puzzlescore = self.player.roll("int")
                        if puzzlescore >= 10: #Fair roll. Needs the multiplier to land on 2 for a 5/5/5/5 balanced build.
                            print("Success! You felt a new CHEST in your INVENTORY.")
                            self.player.inventory.append("CHEST")
                        else:
                            print("Failure. You cannot attempt to solve the puzzle again.")
                    else:
                        print("You attempt to solve a puzzle...\nBut there is no puzzle in this room.")
            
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
                        if itemname in currentRoom.contents:
                            if itemname == "PUZZLE":
                                print("Don't GET PUZZLEs, SOLVE them.")
                            else:
                                self.player.inventory.append(itemname)
                                currentRoom.contents.remove(itemname)
                                print(f"Got the {itemname}! Check your INVENTORY.")
                        else:
                            print(f"You tried getting the {itemname}...\nBut it wasn't in this room.")
                
                case "USE":
                    itemname = ""
                    for i in range(len(command_list) - 1):
                        if (i == 0) or (i == len(command_list) - 2):
                            itemname += command_list[i+1]
                    if itemname in self.player.inventory:
                        print(f"Using the {itemname}!")
                        useItem(self.player, itemname)

                    else:
                        print("That item is not in your INVENTORY.")
                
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
                        if exit in currentRoom.exits.keys():
                            self.currentRoomKey = currentRoom.exits[exit]
                            print(f"You are now in {self.currentRoomKey}")
                        else:
                            print("You can't go that way.\nTry using GO without a direction.")
                    else:
                        print("You look for exits and see the following:")
                        for direction, room in currentRoom.exits.items():
                            print(f"{direction}: {room}")
                    

                case "HELP":
                    print(f"""
You are currently in {currentRoom.name}

COMMANDS:
WALK - Walk around the area you're currently in. Lists objects to GET. You may encounter an enemy.
SCOUT - SCOUTs for enemies in the room. Lists all enemies you may encounter on a WALK.
SOLVE - If you find a PUZZLE on a WALK, 
GET [OBJECTNAME] - GET OBJECTNAME from the room in your inventory.
USE [ITEM] - USE the named ITEM from your inventory. If it's a chest, get a random item. Otherwise, you get a stat boost.
STATS - Display your battle stats (vitality, strength etc.)
INVENTORY - Display your items
GO [Optional: DIRECTION] - Go to the room in the given direction. If no direction is given, your available rooms will be listed. as Direction: Room
HELP - Display this list of commands
                    """)
                
                case _:
                    print("Invalid command.\nTry HELP.")
        else:
            print("Please input a command to interact.\n(Try HELP)")