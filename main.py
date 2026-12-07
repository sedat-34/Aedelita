from player import Player
from parser import Parser as PARSER
import stats

with open("storyline.txt", "r") as storyfile:
    story = storyfile.read()
    story = [y for y in (x.strip() for x in story.splitlines()) if y ]
    for i in range(0,8):
        input(story[i])


print("Care to elaborate on what your new alias will be:")
while True:
    name = input()
    confirm = input(f"So you would like to be called {name}? (y/n)")
    if confirm.lower() == "y":
        playerchar = Player(name)
        print("Very well, you new alias is indeed... interesting.")
        break
    else:
        print("Then, what is your true name?")

Parser = PARSER(playerchar)

print("Now what about your stats?\n")

while True:
    basestats = playerchar.battlestats.copy() #Keep a copy of how it was when all stats were zero
    stats.allocate_points(playerchar.battlestats, 20)
    Parser.parseCommand("stats") #Instantly display stats
    done = input("Hmm, I see. Are you satisfied on your stats? (y/n):\n")
    if done.lower() == "y":
        print("Excellent. Every story must start from one point. And for this one you start in...")
        break
    else:
        playerchar.battlestats = basestats.copy()

Parser.parseCommand("help") #Instantly display help screen

while True: #Fight, Navigate, Interact gibi durumları belirleyip ayırana kadar geçici döngü
    command = input("Please input your command:\n")
    Parser.parseCommand(command)