from flask import Blueprint, request, jsonify
from core.engine import process_command, process_vision, process_weather

api = Blueprint("api", __name__)


# ---------------- AI COMMAND ----------------
@api.route("/command", methods=["POST"])
def command():
    data = request.json
    result = process_command(data.get("command"))
    return jsonify({"response": result})


# ---------------- VISION ----------------
@api.route("/vision", methods=["POST"])
def vision():
    file = request.files["image"]
    result = process_vision(file)
    return jsonify({"result": result})


# ---------------- WEATHER ----------------
@api.route("/weather", methods=["GET"])
def weather():
    location = request.args.get("location", "Nairobi")
    result = process_weather(location)
    return jsonify({"weather": result})

from core.state import get_state

@api.route("/state", methods=["GET"])
def state():
    return jsonify(get_state())