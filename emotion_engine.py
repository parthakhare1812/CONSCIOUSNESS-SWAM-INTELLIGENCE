import random

class EmotionEngine:
    def __init__(self):
        self.emotions = {
            "curiosity": 50,
            "fear": 20,
            "joy": 50,
            "loneliness": 30
        }

    def update(self):
        for k in self.emotions:
            self.emotions[k] += random.randint(-3, 3)
            self.emotions[k] = max(0, min(100, self.emotions[k]))

    def dominant(self):
        return max(self.emotions, key=self.emotions.get)

    def serialize(self):
        return self.emotions