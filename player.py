class Player:
    def __init__(self, name, hp, charisma, intelligence, sneakiness): #Örnek argümanlar. Hikaye netleştikten sonra sil.
        self.name = name
        self.hp = hp
        self.charisma = charisma
        self.intelligence = intelligence
        self.sneakiness = sneakiness

    def printStats(self):
        print(f"Stats of player {self.name}:\nHP {self.hp}\nCHARISMA {self.charisma}\nINTELL. {self.intelligence}\nSNEAK {self.sneakiness}")
