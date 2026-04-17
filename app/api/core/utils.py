# utils.py
# Core utility functions for farm AI system

from datetime import datetime
import random
import statistics


# ----------------------------
# DATE UTILITIES
# ----------------------------

def today():
    return datetime.now().strftime("%Y-%m-%d")


def days_between(date1, date2):
    d1 = datetime.fromisoformat(date1)
    d2 = datetime.fromisoformat(date2)
    return abs((d2 - d1).days)


# ----------------------------
# FORMATTING HELPERS
# ----------------------------

def format_kes(amount):
    return f"KES {amount:,.2f}"


def format_kg(value):
    return f"{value:,.2f} kg"


# ----------------------------
# SIMULATION ENGINE
# ----------------------------

def simulate_price(base_price, volatility=0.1):
    change = random.uniform(-volatility, volatility)
    return round(base_price * (1 + change), 2)


def simulate_yield(base_yield, risk_factor=0.1):
    loss = random.uniform(0, risk_factor)
    return round(base_yield * (1 - loss), 2)


# ----------------------------
# STATISTICS ENGINE
# ----------------------------

def average(values):
    if not values:
        return 0
    return statistics.mean(values)


def trend(values):
    """
    Simple trend detector:
    returns "up", "down", or "stable"
    """
    if len(values) < 2:
        return "stable"

    if values[-1] > values[0]:
        return "up"
    elif values[-1] < values[0]:
        return "down"
    return "stable"


# ----------------------------
# VALIDATION HELPERS
# ----------------------------

def is_positive_number(value):
    try:
        return float(value) > 0
    except:
        return False


def validate_crop_name(name):
    return isinstance(name, str) and len(name.strip()) > 1


# ----------------------------
# FARM RANDOM GENERATORS (AI SIMULATION LAYER)
# ----------------------------

def generate_market_price(base):
    """
    Simulates real market fluctuation (Kenya-like volatility)
    """
    return simulate_price(base, volatility=0.25)


def generate_weather_risk():
    """
    Simple risk simulation for farming conditions
    """
    return random.choice(["low", "medium", "high"])


# ----------------------------
# LOGGING SYSTEM
# ----------------------------

def log_event(event_type, message):
    return {
        "type": event_type,
        "message": message,
        "timestamp": datetime.now().isoformat()
    }


# ----------------------------
# CONVERSION HELPERS
# ----------------------------

def acres_to_hectares(acres):
    return acres * 0.4047


def hectares_to_acres(hectares):
    return hectares / 0.4047