import random

from emotion_engine import EmotionEngine
from reflection_engine import ReflectionEngine
from dream_engine import DreamEngine
from adaptation_engine import AdaptationEngine
from neural_state import NeuralState
from social_engine import SocialEngine
from memory_graph import MemoryGraph


class ConsciousEntity:

    def __init__(self, name):

        self.name = name

        self.x = random.randint(100, 1200)
        self.y = random.randint(100, 700)

        self.goal = "Explore"

        self.emotions = EmotionEngine()
        self.reflection = ReflectionEngine()
        self.dream = DreamEngine()
        self.adaptation = AdaptationEngine()
        self.neural = NeuralState()

        self.social = SocialEngine()
        self.memory_graph = MemoryGraph()

        self.last_interaction = None

        self.thought = "Consciousness initializing..."
        self.dream_state = ""

    def move(self):

        speed = 2 + self.neural.self_awareness / 50

        self.x += random.uniform(-speed, speed)
        self.y += random.uniform(-speed, speed)

        self.x = max(50, min(1400, self.x))
        self.y = max(50, min(850, self.y))

    def think(self):

        memory = self.memory_graph.recall()

        dominant = self.emotions.dominant()

        self.thought = self.reflection.generate(
            memory,
            dominant
        )

    def socialize(self, entities):

        if random.random() < 0.08:

            interaction = self.social.interact(self, entities)

            if interaction:

                self.last_interaction = interaction

                self.memory_graph.add_memory(
                    interaction["speaker"],
                    interaction["message"]
                )

    def update(self, entities, world_events):

        self.move()

        self.goal = self.adaptation.mutate_goal(self.goal)

        self.emotions.update()

        self.neural.evolve()

        world_event = random.choice(world_events)

        self.memory_graph.add_memory(
            world_event,
            self.goal
        )

        self.socialize(entities)

        self.think()

        if random.random() < 0.03:

            memories = []

            for memory in self.memory_graph.links:
                memories.append(memory["source"])
                memories.append(memory["target"])

            self.dream_state = self.dream.generate_dream(memories)

    def serialize(self):

        return {
            "name": self.name,
            "x": self.x,
            "y": self.y,
            "goal": self.goal,
            "thought": self.thought,
            "dream": self.dream_state,
            "emotions": self.emotions.serialize(),
            "neural": self.neural.serialize(),
            "interaction": self.last_interaction,
            "memory_graph": self.memory_graph.serialize()
        }