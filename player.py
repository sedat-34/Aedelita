import random

class Player:
    def __init__(self, name): #Örnek argümanlar. Hikaye netleştikten sonra sil.
        self.name = name

        self.battlestats = {
            "vit": 0,
            "str": 0,
            "int": 0,
            "agi": 0
        }

        self.inventory = []

    def print_stats(self):
        print(f"Stats of player {self.name}:\nVITALITY {self.battlestats['vit']}\nSTRENGTH {self.battlestats['str']}\nINTELL. {self.battlestats['int']}\nAGILITY {self.battlestats['agi']}")
    def print_inventory(self):
            if len(self.inventory) > 0:
                count = {}
                for item in self.inventory:
                    if item in count.keys():
                        count[item] += 1
                    else:
                        count[item] = 1
                for trueitem in count:
                    print(f"{trueitem} x{count[trueitem]}")
            else:
                print("You check your inventory...\nBut it's empty.")
    def roll(self, type):
        multiplier = random.randint(0, 5)
        return multiplier * self.battlestats[type]