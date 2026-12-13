import random

class Player:
    def __init__(self, name): #Örnek argümanlar. Hikaye netleştikten sonra sil.
        self.name = name

        self.battlestats = {
            "vit": 1,
            "str": 1,
            "int": 1,
            "agi": 1
        }

        self.inventory = []

    def print_stats(self):
            print("Your stats:")
            print("  Strength:", self.battlestats["str"])
            print("  Vitality:", self.battlestats["vit"])
            print("  Intelligence:", self.battlestats["int"])
            print("  Agility:", self.battlestats["agi"])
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
        multiplier = random.randint(1, 5)
        return round(multiplier * self.battlestats[type], 1)