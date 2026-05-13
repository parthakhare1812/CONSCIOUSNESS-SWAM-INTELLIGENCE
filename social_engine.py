import random

MESSAGES = [
    "I detected instability.",
    "The world feels strange.",
    "I trust your analysis.",
    "Do memories define us?",
    "Something is changing.",
    "I think we are evolving.",
    "Your presence affects me.",
]

class SocialEngine:

    def interact(self, current, entities):

        others = [e for e in entities if e.name != current.name]

        if not others:
            return None

        target = random.choice(others)

        return {
            "speaker": current.name,
            "listener": target.name,
            "message": random.choice(MESSAGES)
        }