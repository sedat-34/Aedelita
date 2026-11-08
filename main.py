import io
import player

def printImage(imagename):
    with io.open(f"art/{imagename}.txt", "r") as testfile:
        print(testfile.read())

printImage("test")

playerchar = player.Player("Testname", 20, 5, 6, 7)
playerchar.printStats()
print("Hello from main")
print("Hello testv2 peoples")
