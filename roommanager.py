class RoomManager: #Oyuncunun bulunduğu odayla etkileşimini
    def __init__(self, rooms):
        self.rooms = rooms

    def parseCommand(self, command):
        command = command.lower() #Hepsini büyük harf yap. "insPEcT sIgn" -> "INSPECT SIGN"
        command = command.split() #Girdiyi komut ve argümana ayır. "INSPECT SIGN" -> ["INSPECT", "SIGN"]
        #TODO: Komutlar kesinleşince akışı al.