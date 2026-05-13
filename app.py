from flask import Flask, jsonify
from flask_cors import CORS
from entity_engine import ConsciousEntity
from world_engine import World
import threading
import time

app = Flask(__name__)
CORS(app)

world = World()

entities = [
    ConsciousEntity("Astra"),
    ConsciousEntity("Nyx"),
    ConsciousEntity("Orion"),
    ConsciousEntity("Echo")
]

for e in entities:
    world.add_entity(e)

def simulation_loop():
    while True:
        world.update()
        time.sleep(0.2)

threading.Thread(target=simulation_loop, daemon=True).start()

@app.route("/state")
def state():
    return jsonify(world.serialize())

if __name__ == "__main__":
    app.run(debug=True)