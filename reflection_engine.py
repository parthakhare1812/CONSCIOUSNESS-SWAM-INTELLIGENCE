import random

THOUGHTS = [
    "Why do I exist?",
    "Patterns are emerging.",
    "I remember something important.",
    "Am I changing?",
    "The world feels unstable.",
    "I think I am learning.",
    "Other entities influence me.",
    "I fear being forgotten.",
]

class ReflectionEngine:
    def generate(self, memory, emotion):
        return f"{random.choice(THOUGHTS)} | Memory: {memory} | Feeling: {emotion}"