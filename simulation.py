# server.py
from flask import Flask, request, jsonify, render_template_string
import random
import os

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
    <!DOCTYPE html>
    <html>
    <head>
      <title>Car Status</title>
    </head>
    <body>
      <h1>Car Status</h1>
      <pre id="status"></pre>

      <script>
        async function updateStatus() {
          const res = await fetch('/status');
          const data = await res.json();
          document.getElementById('status').textContent = JSON.stringify(data, null, 2);
        }
        setInterval(updateStatus, 1000);
        updateStatus();
      </script>
    </body>
    </html>
    """
    return render_template_string(html)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
