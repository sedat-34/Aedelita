class StoryReader:
    def __init__(self):
        self.storyArray = [""]
        self.storylineEvents = {
            "Spawnpoint": {"start": 0, "end": 7},
            "Crimson Needleworks": {"start":12, "end": 13},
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
            "TestRoom": "Si-a-circil",
            "Crimson Needleworks": "Vendetta,The Lonesome Tailor"
        }
    def checkBossroom(self, key):
        if key in list(self.bossroomDict.keys()):
            return True
        else:
            return False