WORLD_EVENTS = [
    "Signal Distortion",
    "Energy Pulse",
    "Neural Fluctuation",
    "Temporal Echo",
    "Environmental Shift",
    "Unknown Presence",
    "Cognitive Surge"
]


class World:

    def __init__(self):

        self.entities = []

    def add_entity(self, entity):

        self.entities.append(entity)

    def update(self):

        for entity in self.entities:

            entity.update(
                self.entities,
                WORLD_EVENTS
            )

    def serialize(self):

        return {
            "entities": [
                entity.serialize()
                for entity in self.entities
            ]
        }