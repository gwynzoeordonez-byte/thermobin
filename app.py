from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)
DB_FILE = "thermobin_final_data.json"

# Initialize DB if not exists
def init_db():
    if not os.path.exists(DB_FILE):
        initial_data = {
            "Naga City People's Market Bin": {"temp": 30, "moist": 50, "n": 10, "p": 10, "k": 10, "status": "Available/Empty"},
            "Plaza Rizal Bin": {"temp": 30, "moist": 50, "n": 10, "p": 10, "k": 10, "status": "Available/Empty"},
            "ADNU Bin": {"temp": 30, "moist": 50, "n": 10, "p": 10, "k": 10, "status": "Available/Empty"}
        }
        with open(DB_FILE, "w") as f:
            json.dump(initial_data, f)

@app.route('/update', methods=['POST'])
def update_data():
    content = request.json
    location = content.get("location")
    
    with open(DB_FILE, "r") as f:
        data = json.load(f)

    if location in data:
        # Update existing fields with new sensor data
        for key in content:
            if key != "location":
                data[location][key] = content[key]
        
        with open(DB_FILE, "w") as f:
            json.dump(data, f)
        return jsonify({"status": "success"}), 200
    return jsonify({"status": "error", "message": "Location not found"}), 400

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)