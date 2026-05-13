import random

class MemoryGraph:

    def __init__(self):

        self.links = []

    def add_memory(self, source, target):

        self.links.append({
            "source": source,
            "target": target
        })

        if len(self.links) > 20:
            self.links.pop(0)

    def recall(self):

        if not self.links:
            return "No memory"

        memory = random.choice(self.links)

        return f"{memory['source']} -> {memory['target']}"

    def serialize(self):

        return self.links[-10:]