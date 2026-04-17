from services.ai import run_ai
from services.drone import handle_drone
from services.vision import analyze_image
from services.weather import get_weather
from database.db import log_event
from core.state import update_state, push_alert


# ----------------------------
# 🧠 SINGLE COMMAND ENTRY POINT
# ----------------------------
def process_command(command: str):

    response = run_ai(command)

    # Save AI response globally
    update_state("latest_ai", response)
    log_event("ai", command, response)

    text = response.lower()

    # ---------------- DRONE TRIGGERS ----------------
    if "drone" in text or "scan" in text:
        drone_result = handle_drone(command)
        log_event("drone", command, drone_result)
        update_state("drones", drone_result)

    # ---------------- ALERT SYSTEM ----------------
    if "risk" in text or "critical" in text:
        push_alert({
            "type": "farm_risk",
            "message": response
        })

    return response


def process_vision(image):
    result = analyze_image(image)
    log_event("vision", "image_upload", result)
    update_state("vision", result)
    return result


def process_weather(location):
    data = get_weather(location)
    update_state("weather", data)
    return data