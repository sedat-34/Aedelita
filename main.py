import player
import room
from roommanager import RoomManager as RM
import Stats

RoomManager = RM()

playerchar = player.Player("Testname", 0, 0, 0, 0)
playerchar.printStats()

print("""
Interacting with this world:

COMMANDS:
WALK - WALK AROUND THE ROOM
INTERACT [OBJECTNAME] - INTERACT WITH THE OBJECT YOU NAMED

    """)

print("Allocate your points:")

while True:
    basestats = playerchar.battlestats.copy() #Keep a copy of how it was when all stats were zero
    Stats.allocate_points(playerchar.battlestats, 20)
    done = input("Are you satisfied with your allocation? (y/n):\n")
    if done.lower() == "y":
        break
    else:
        playerchar.battlestats = basestats.copy()

while True: #Fight, Navigate, Interact gibi durumları belirleyip ayırana kadar geçici döngü
    command = input("Please input your command:\n")
    RoomManager.parseCommand(command)