import random

class NeuralState:
    def __init__(self):
        self.self_awareness = random.randint(20, 70)
        self.cognitive_load = random.randint(10, 40)

    def evolve(self):
        self.self_awareness += random.randint(-2, 4)
        self.cognitive_load += random.randint(-3, 3)

        self.self_awareness = max(0, min(100, self.self_awareness))
        self.cognitive_load = max(0, min(100, self.cognitive_load))

    def serialize(self):
        return {
            "self_awareness": self.self_awareness,
            "cognitive_load": self.cognitive_load
        }