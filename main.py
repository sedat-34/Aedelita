from player import Player
from roommanager import RoomManager as RM
import stats

print("In this land, everyone bears a name.\nWhat is yours?")
while True:
    name = input()
    confirm = input(f"Is {name} truly your name?\n(y/n)")
    if confirm.lower() == "y":
        playerchar = Player(name)
        break
    else:
        print("Then, what is your true name?")

RoomManager = RM(playerchar)

print("Allocate your points:\n")

while True:
    basestats = playerchar.battlestats.copy() #Keep a copy of how it was when all stats were zero
    stats.allocate_points(playerchar.battlestats, 20)
    RoomManager.parseCommand("stats") #Instantly display stats
    done = input("Are you satisfied with your allocation? (y/n):\n")
    if done.lower() == "y":
        break
    else:
        playerchar.battlestats = basestats.copy()

RoomManager.parseCommand("help") #Instantly display help screen

while True: #Fight, Navigate, Interact gibi durumları belirleyip ayırana kadar geçici döngü
    command = input("Please input your command:\n")
    RoomManager.parseCommand(command)