import random

class MemoryEngine:
    def __init__(self):
        self.short_term = []
        self.long_term = []

    def remember(self, event):
        self.short_term.append(event)

        if len(self.short_term) > 5:
            promoted = self.short_term.pop(0)
            self.long_term.append(promoted)

    def recall(self):
        memories = self.short_term + self.long_term
        if memories:
            return random.choice(memories)
        return "nothing"

    def serialize(self):
        return {
            "short_term": self.short_term[-5:],
            "long_term": self.long_term[-10:]
        }