import random

class AdaptationEngine:
    def mutate_goal(self, current_goal):
        goals = [
            "Explore",
            "Observe",
            "Communicate",
            "Preserve memory",
            "Seek meaning",
            "Analyze world"
        ]

        if random.random() < 0.1:
            return random.choice(goals)

        return current_goal