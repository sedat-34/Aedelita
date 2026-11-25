import random

class Player:
    def __init__(self, name, hp, charisma, intelligence, sneakiness): #Örnek argümanlar. Hikaye netleştikten sonra sil.
        self.name = name

        self.battlestats = {
            "vit": hp,
            "str": charisma,
            "int": intelligence,
            "agi": sneakiness
        }

    def print_stats(self):
        print(f"Stats of player {self.name}:\nVITALITY {self.battlestats["vit"]}\nSTRENGTH {self.battlestats["str"]}\nINTELL. {self.battlestats["int"]}\nAGILITY {self.battlestats["agi"]}")

    def roll(self, type):
        multiplier = random.randint(0, 5)
        return multiplier * self.battlestats[type]