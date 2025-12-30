# SimulatedCarServer.zip contents
# Folder structure:
# SimulatedCarServer/
# ├── server.py
# └── requirements.txt

# server.py
from flask import send_from_directory
import os
from flask import Flask, request, jsonify
from flask import render_template_string
import random

app = Flask(__name__)

# Simulated car state
car_state = {
    "engine": False,
    "ac": False,
    "headlights": False,
    "speed": 0,
    "direction": "center",
    "battery": 100
}

@app.route('/command', methods=['POST'])
def command():
    data = request.json
    # Update state based on command
    for key in data:
        if key in car_state:
            car_state[key] = data[key]
    print("Command received:", data)
    # Simulated feedback
    return jsonify({"status": "ok", "state": car_state})

@app.route('/status', methods=['GET'])
def status():
    # Simulate speed changes
    if car_state["engine"] and car_state["speed"] < 100:
        car_state["speed"] += random.randint(0, 10)
    elif not car_state["engine"]:
        car_state["speed"] = max(0, car_state["speed"] - random.randint(0, 5))
    return jsonify(car_state)

@app.route('/')
def index():
    html = """
    <h1>Car Status</h1>
    <pre id="status">{{ state }}</pre>
    <script>
        async function update() {
            const res = await fetch('/status');
            const data = await res.json();
            document.getElementById('status').textContent = JSON.stringify(data, null, 2);
        }
        setInterval(update, 1000);  // Update every 1 second
        update();
    </script>
    """
    return render_template_string(html, state=car_state)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

# requirements.txt
flask