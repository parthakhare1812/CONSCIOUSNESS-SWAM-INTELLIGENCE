import random

class DreamEngine:
    def generate_dream(self, memories):
        if not memories:
            return "Empty dream."

        sample = random.sample(memories, min(2, len(memories)))
        return "Dream replay: " + " + ".join(sample)