SYSTEM_STATE = {
    "drones": {},
    "farms": {},
    "latest_ai": None,
    "alerts": [],
    "vision": [],
    "weather": {},
}


def update_state(key, value):
    SYSTEM_STATE[key] = value


def get_state():
    return SYSTEM_STATE


def push_alert(alert):
    SYSTEM_STATE["alerts"].append(alert)