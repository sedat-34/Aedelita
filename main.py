import player
from room import Room
from roommanager import RoomManager as RM
import Stats

testRoom = Room("Test Room", ["PIRATETOKEN"])
rooms = {
    "Test Room": testRoom
    }
RoomManager = RM(rooms)

playerchar = player.Player("Testname", 0, 0, 0, 0)

print("Allocate your points:\n")

while True:
    basestats = playerchar.battlestats.copy() #Keep a copy of how it was when all stats were zero
    Stats.allocate_points(playerchar.battlestats, 20)
    done = input("Are you satisfied with your allocation? (y/n):\n")
    if done.lower() == "y":
        break
    else:
        playerchar.battlestats = basestats.copy()

RoomManager.parseCommand("help", playerchar) #Instantly display help screen

while True: #Fight, Navigate, Interact gibi durumları belirleyip ayırana kadar geçici döngü
    command = input("Please input your command:\n")
    RoomManager.parseCommand(command, playerchar)