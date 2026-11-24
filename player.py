import random

class Player:
    def __init__(self, name, hp, charisma, intelligence, sneakiness): #Örnek argümanlar. Hikaye netleştikten sonra sil.
        self.name = name

        self.battlestats = {
            "hp": hp,
            "charisma": charisma,
            "intelligence": intelligence,
            "sneakiness": sneakiness
        }

    def printStats(self):
        print(f"Stats of player {self.name}:\nHP {self.hp}\nCHARISMA {self.charisma}\nINTELL. {self.intelligence}\nSNEAK {self.sneakiness}")

    def roll(self, type):
        multiplier = random.randint(0, 5)
        return multiplier * self.battlestats[type]