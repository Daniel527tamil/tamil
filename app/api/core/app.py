import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

# Core services (we will build next files)
from services.tamil_ai import process_command
from services.drone_ai import drone_command_handler
from services.vision_ai import analyze_crop_image
from services.weather_api import get_weather_data

from database import init_db

# Load environment variables (cloud-ready)
load_dotenv()

app = Flask(__name__)

# Initialize database (PostgreSQL ready structure)
init_db()


# ----------------------------
# 🌍 DASHBOARD ENTRY
# ----------------------------
@app.route("/")
def dashboard():
    return render_template("dashboard.html")


# ----------------------------
# 🤖 AI COMMAND CORE
# Natural language → system actions
# ----------------------------
@app.route("/api/command", methods=["POST"])
def command():
    data = request.json
    cmd = data.get("command", "")

    response = process_command(cmd)

    return jsonify({
        "status": "success",
        "input": cmd,
        "response": response
    })


# ----------------------------
# 🚁 DRONE CONTROL SYSTEM
# ----------------------------
@app.route("/api/drones", methods=["POST"])
def drones():
    data = request.json
    action = data.get("action", "")

    result = drone_command_handler(action)

    return jsonify({
        "status": "success",
        "result": result
    })


# ----------------------------
# 🌾 CROP VISION AI
# Image-based disease detection entry point
# ----------------------------
@app.route("/api/vision", methods=["POST"])
def vision():
    file = request.files["image"]

    result = analyze_crop_image(file)

    return jsonify({
        "status": "success",
        "vision_result": result
    })


# ----------------------------
# 🌦️ WEATHER INTELLIGENCE API
# ----------------------------
@app.route("/api/weather", methods=["GET"])
def weather():
    location = request.args.get("location", "Nairobi")

    data = get_weather_data(location)

    return jsonify({
        "status": "success",
        "weather": data
    })


# ----------------------------
# 🩺 SYSTEM HEALTH CHECK (CLOUD DEPLOYMENT READY)
# ----------------------------
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "online",
        "system": "Agri Command Core Active",
        "version": "1.0.0"
    })


# ----------------------------
# 🚀 START SERVER
# ----------------------------
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)