# livestock.py
# Livestock intelligence layer for farm ERP system

LIVESTOCK_DB = {
    "dairy_cow": {
        "type": "cattle",
        "purpose": "milk",
        "gestation_days": 280,
        "maturity_days": 730,
        "daily_feed_kg": 25,
        "milk_yield_liters_per_day": 20,
        "market_price_kes": 90000,
        "milk_price_per_liter": 50,
        "disease_risk": "medium",
        "profitability": "high"
    },

    "beef_cow": {
        "type": "cattle",
        "purpose": "meat",
        "gestation_days": 280,
        "maturity_days": 900,
        "daily_feed_kg": 20,
        "market_price_kes": 80000,
        "carcass_yield_kg": 250,
        "meat_price_per_kg": 450,
        "disease_risk": "medium",
        "profitability": "high"
    },

    "goat": {
        "type": "small_ruminant",
        "purpose": "meat",
        "gestation_days": 150,
        "maturity_days": 240,
        "daily_feed_kg": 3,
        "market_price_kes": 8000,
        "meat_price_per_kg": 500,
        "disease_risk": "low",
        "profitability": "medium"
    },

    "sheep": {
        "type": "small_ruminant",
        "purpose": "meat",
        "gestation_days": 150,
        "maturity_days": 240,
        "daily_feed_kg": 3,
        "market_price_kes": 10000,
        "meat_price_per_kg": 450,
        "disease_risk": "low",
        "profitability": "medium"
    },

    "broiler_chicken": {
        "type": "poultry",
        "purpose": "meat",
        "growth_days": 42,
        "daily_feed_kg": 0.12,
        "market_price_kes": 350,
        "meat_price_per_kg": 250,
        "disease_risk": "high",
        "profitability": "high"
    },

    "layer_chicken": {
        "type": "poultry",
        "purpose": "eggs",
        "maturity_days": 150,
        "daily_feed_kg": 0.13,
        "egg_production_per_day": 1,
        "egg_price_kes": 15,
        "market_price_kes": 700,
        "disease_risk": "medium",
        "profitability": "high"
    },

    "pig": {
        "type": "monogastric",
        "purpose": "meat",
        "gestation_days": 114,
        "maturity_days": 180,
        "daily_feed_kg": 3,
        "market_price_kes": 12000,
        "meat_price_per_kg": 350,
        "disease_risk": "medium",
        "profitability": "high"
    },

    "rabbit": {
        "type": "small_livestock",
        "purpose": "meat",
        "gestation_days": 31,
        "maturity_days": 90,
        "daily_feed_kg": 0.2,
        "market_price_kes": 1200,
        "meat_price_per_kg": 600,
        "disease_risk": "low",
        "profitability": "medium"
    }
}


def calculate_feed_cost(animal, feed_price_per_kg, days):
    if animal not in LIVESTOCK_DB:
        return None

    daily_feed = LIVESTOCK_DB[animal].get("daily_feed_kg", 0)
    return daily_feed * feed_price_per_kg * days


def estimate_profit(animal, selling_price=None):
    data = LIVESTOCK_DB.get(animal)

    if not data:
        return None

    if animal == "dairy_cow":
        revenue = data["milk_yield_liters_per_day"] * data["milk_price_per_liter"] * 30
    elif animal == "layer_chicken":
        revenue = data["egg_production_per_day"] * data["egg_price_kes"] * 30
    else:
        revenue = selling_price or data.get("market_price_kes", 0)

    return {
        "animal": animal,
        "estimated_revenue": revenue,
        "profitability": data["profitability"]
    }


def breeding_cycle(animal):
    if animal not in LIVESTOCK_DB:
        return None

    data = LIVESTOCK_DB[animal]
    return {
        "animal": animal,
        "maturity_days": data.get("maturity_days"),
        "gestation_days": data.get("gestation_days"),
        "production_cycle": "continuous" if animal in ["dairy_cow", "layer_chicken"] else "batch"
    }


def disease_risk_assessment(animal):
    if animal not in LIVESTOCK_DB:
        return None

    return {
        "animal": animal,
        "risk": LIVESTOCK_DB[animal]["disease_risk"],
        "advice": "Vaccination recommended" if LIVESTOCK_DB[animal]["disease_risk"] == "high" else "Standard care"
    }