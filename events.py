class StoryReader:
    def __init__(self):
        self.storyArray = [""]
        self.storylineEvents = {
            "Spawnpoint": {"start": 0, "end": 9},
            "Crimson Needleworks": {"start":12, "end": 13},
            "Maru Shrine":{"start":36,"end": 37},
            "Eido Central Estate":{"start":18, "end": 19},
            "Serpent's Residence":{"start":15, "end": 16},
            "Oscar's Spot":{"start":30, "end": 31},
            "Lush Cave":{"start":27, "end": 28},
            "Busy Dojo":{"start":33, "end": 34},
            "Chieftain's Office":{"start":24, "end":25},
            "Graveyard Of Dead Heroes":{"start":21, "end":22},
            "Eido":{"start":50, "end":52},
            "TUNG TOWN":{"start":54, "end":56},
            "Howling Cavern":{"start":58, "end":60},
            "Tranquil Shore":{"start":62, "end":68}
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