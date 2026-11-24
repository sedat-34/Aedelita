import player
import room
from roommanager import RoomManager as RM

RoomManager = RM()

playerchar = player.Player("Testname", 20, 5, 6, 7)
playerchar.printStats()
print("Allocate your points:")
print("Actually not yet lol")

print("""
Interacting with this world:

COMMANDS:
WALK - WALK AROUND THE ROOM
INTERACT [OBJECTNAME] - INTERACT WITH THE OBJECT YOU NAMED

    """)

while True: #Fight, Navigate, Interact gibi durumları belirleyip ayırana kadar geçici döngü
    command = input("Please input your command:\n")
    RoomManager.parseCommand(command)