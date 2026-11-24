class Room: #Oyun dünyasında dolaşırken bulunabilen herhangi bir oda (Miniboss 1 odası, ara yol vs.)
    def __init__(self, name, contents, exits):
        self.name = name
        self.contents = contents
        self.exits = exits #Format: en fazla 4 girdili, 0-3'e keyli bir array. Value'lar çıkılan odaların adları.