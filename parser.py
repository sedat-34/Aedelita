import random
import rooms
import combat

from items import useItem

from events import StoryReader, BossEvents
StoryReaderObj = StoryReader()
BossEventsObj = BossEvents()

StoryReaderObj.storylineEvents.pop("Spawnpoint")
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
                        print(itemname+"yeah")
                        if itemname == "ALL":
                            roomHasPuzzle = False
                            if "PUZZLE" in currentRoom.contents:
                                roomHasPuzzle = True
                            if len(currentRoom.contents) > 0:
                                self.player.inventory = self.player.inventory + currentRoom.contents
                                currentRoom.contents = []
                                if roomHasPuzzle:
                                    self.player.inventory.remove("PUZZLE")
                                    currentRoom.contents = ["PUZZLE"]
                                print("Got all items! Check your INVENTORY")
                            elif (roomHasPuzzle and (len(currentRoom.contents) == 1)) or (len(currentRoom.contents) == 0):
                                print("You tried getting everything...\nBut there was nothing to get.")
                        elif itemname in currentRoom.contents:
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
                    for i in range(len(command_list)-1):
                        if i == 0:
                            itemname += command_list[i+1]
                        else:
                            itemname += f" {command_list[i+1]}"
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
                            self.currentRoom = self.rooms[self.currentRoomKey]
                            print(f"You are now in {self.currentRoomKey}")
                            #Storyline Check is handled internally in the StoryLineObj as it is static
                            StoryReaderObj.printStory(self.currentRoomKey)
                            #Bossroom Check is handled explicitly in the parser due to its more dynamic nature and dependency on combat.
                            if BossEventsObj.checkBossroom(self.currentRoomKey):#Check if the current room is a boss room).
                                dictatedEnemy = BossEventsObj.bossroomDict[self.currentRoomKey] #Boss' name as a string
                                if dictatedEnemy in self.currentRoom.enemies:
                                    success = combat.start_fight(self.player, combat.return_enemy(dictatedEnemy))
                                    if success == "VICTORY" or success == "ESCAPED":
                                        self.currentRoom.enemies.remove(dictatedEnemy)
                                        BossEventsObj.bossroomDict.pop(self.currentRoomKey)
                                else:
                                    print("A bossfight is registered for this room in BossEventsObj...\nBut the specified boss creature was not found in the current Room()!")
                                    
                        else:
                            print("You can't go that way.\nTry using GO without a direction.")
                    else:
                        print("You look for exits and see the following:")
                        for direction, room in currentRoom.exits.items():
                            print(f"{direction}: {room}")
                    

                case "HELP":
                    if len(command_list) < 2:
                        print(f"""
You are currently in {currentRoom.name}
Enter "HELP [COMMANDNAME]" for more info on each command.
COMMAND NAMES: WALK, SCOUT, SOLVE, GET, USE, INVENTORY, GO, HELP

WALK - Walk around the area you're currently in.
SCOUT - SCOUTs for enemies in the room.
SOLVE - If you find a PUZZLE on a WALK, SOLVE it with this for a reward.
GET [ITEM/ALL] - GET the named ITEM or ALL of the items from the room in your inventory.
USE [ITEM] - USE the named ITEM from your inventory.
STATS - Display your battle stats (vitality, strength etc.)
INVENTORY - Display your items
GO [Optional: DIRECTION] - GO to the room in the given direction.
HELP - Display this list of commands
                        """)
                    else:
                        match command_list[1]:
                            case "HELP":
                                print("HELP - Displays general command info.")
                            case "WALK":
                                print("WALK - WALK in the room you're currently in.")
                            case "SCOUT":
                                print("SCOUT - Prints how many there are of each enemy in your current room.")
                            case "SOLVE":
                                print("SOLVE - If there's a PUZZLE in your room, SOLVEs it")
                            case "GET":
                                print("GET [ITEM/ALL] - GET the named ITEM from the room in your inventory. If it's GET ALL, all the items in the room are transferred to the player inventory.")
                            case "USE":
                                print("USE [ITEM] - USE the named ITEM for a stat boost. If it's a chest, get a random new item instead.")
                            case "STATS":
                                print("STATS - Prints out your strength, vitality, intelligence and agility stats; in that order.")
                            case "INVENTORY":
                                print("INVENTORY - Prints how many there are of each item in your inventory.")
                            case "GO":
                                print("GO [OPTIONAL: DIRECTION] - GO to the named direction. If no direction is given, all directions are printed out as \"Direction: Destination}\"")
                            case _:
                                print("Invalid command.\nTry using just HELP.")

                case _:
                    print("Invalid command.\nTry HELP.")
        else:
            print("Please input a command to interact.\n(Try HELP)")