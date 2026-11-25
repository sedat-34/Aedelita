class RoomManager: #Oyuncunun bulunduğu odayla etkileşimi, 
    def __init__(self, rooms = []):
        self.rooms = rooms

    def parseCommand(self, command, player):
        command = command.upper() #Hepsini büyük harf yap. "insPEcT sIgn" -> "INSPECT SIGN"
        command = command.split() #Girdiyi komut ve argümana ayır. "INSPECT SIGN" -> ["INSPECT", "SIGN"]
        #TODO: Komutlar kesinleşince tam akışı al.
        match command[0]:
            case "WALK":
                print("You walked around the test room!")
                #Rastgele encounter mekaniği ekle?
            
            case "INTERACT":
                if len(command) > 1:
                    print(f"You interacted with the {command[1]}...")
                    print("But it was not defined!")
                else:
                    print("But what did you interact with?")
                #Oyuncunun olduğu odada command[1]'deki eşyaya bak (odanın içindeki bir fonksiyondan interact sonucu returnle)
                #Odanın bir fonksiyonu içinde eşyanın durumuna göre (mesela sandıksa açılmış mı, yemekse yenmiş mi gibi) metin oluştur.
            
            case "STATS":
                player.print_stats()

            case "HELP":
                print("""
Interacting with this world:

COMMANDS:
WALK - Walk around the are you're currently in
INTERACT [OBJECTNAME] - Interact with the named object: Must contain no spaces within [OBJECTNAME].
STATS - Display your battle stats (vitality, strength etc.)
HELP - Display this list of commands

                    """)
            
            case _:
                print("What? You didn't do that?")