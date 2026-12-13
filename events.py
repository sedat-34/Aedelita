class StoryReader:
    def __init__(self):
        self.storyArray = [""]
        self.storylineEvents = {
            "Spawnpoint": {"start": 0, "end": 9},
            "Crimson Needleworks": {"start":14, "end": 15},
            "Maru Shrine":{"start":38,"end": 39},
            "Eido Central Estate":{"start":20, "end": 21},
            "Serpent's Residence":{"start":17, "end": 18},
            "Oscar's Spot":{"start":32, "end": 33},
            "Lush Cave":{"start":29, "end": 30},
            "Busy Dojo":{"start":35, "end": 36},
            "Chieftain's Office":{"start":26, "end":27},
            "Graveyard Of Dead Heroes":{"start":23, "end":24},
            "Eido":{"start":52, "end":54},
            "TUNG TOWN":{"start":56, "end":58},
            "Howling Cavern":{"start":60, "end":62},
            "Tranquil Shore":{"start":64, "end":70}
        }
        with open("storyline.txt") as f:
            self.storyArray = f.read().strip().splitlines()
    
    def printStory(self, key):
        if key in list(self.storylineEvents.keys()):
            event = self.storylineEvents[key]
            start = event["start"]
            end = event["end"]
            for i in range(start, end+1):
                input(self.storyArray[i])
            self.storylineEvents.pop(key)

class BossEvents:
    def __init__(self):
        self.bossroomDict = {
            "Crimson Needleworks": "Vendetta,The Lonesome Tailor",
            "Maru Shrine":"Student With Depression",
            "Eido Central Estate":"Khan Ye, Ruler of Humanity",
            "Serpent's Residence": "Si-a-circil",
            "Oscar's Spot":"Sir Oscar the III",
            "Lush Cave":"Oboromaru, The Master",
            "Busy Dojo":"Menzai, the Teacher",
            "Chieftain's Office":"Dirk, de Zachte Vuist",
            "Graveyard Of Dead Heroes":"Wara Wayami, Osoroshimono",
            "Tranquil Shore": "Dawn, Shadow of Oneself"
        }
    def checkBossroom(self, key):
        if key in list(self.bossroomDict.keys()):
            return True
        else:
            return False