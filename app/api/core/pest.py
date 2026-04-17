# pest.py
# Pest & Disease Intelligence Engine for Farm AI System

PEST_DB = {
    "maize": {
        "fall_armyworm": {
            "symptoms": ["holes in leaves", "chewed whorls", "frass"],
            "severity": "high",
            "treatment": {
                "chemical": ["Emamectin benzoate", "Lambda-cyhalothrin"],
                "organic": ["Neem extract", "ash application"]
            },
            "prevention": ["early planting", "crop scouting every 3 days"]
        },

        "maize_streak_virus": {
            "symptoms": ["yellow streaks", "stunted growth"],
            "severity": "high",
            "treatment": {
                "chemical": [],
                "organic": ["remove infected plants", "resistant varieties"]
            },
            "prevention": ["control leaf hoppers", "use certified seed"]
        }
    },

    "tomato": {
        "late_blight": {
            "symptoms": ["brown spots", "rotting fruits", "leaf collapse"],
            "severity": "very_high",
            "treatment": {
                "chemical": ["Mancozeb", "Chlorothalonil"],
                "organic": ["copper spray", "remove infected leaves"]
            },
            "prevention": ["avoid overhead irrigation", "spacing plants well"]
        },

        "tuta_absoluta": {
            "symptoms": ["leaf mines", "fruit holes", "webbing"],
            "severity": "very_high",
            "treatment": {
                "chemical": ["Spinosad", "Abamectin"],
                "organic": ["pheromone traps", "neem oil"]
            },
            "prevention": ["field sanitation", "regular scouting"]
        }
    },

    "potato": {
        "early_blight": {
            "symptoms": ["brown concentric spots", "yellowing leaves"],
            "severity": "medium",
            "treatment": {
                "chemical": ["Mancozeb", "Copper oxychloride"],
                "organic": ["remove infected leaves"]
            },
            "prevention": ["crop rotation", "proper spacing"]
        }
    }
}

# ----------------------------
# DETECTION ENGINE
# ----------------------------

def detect_pest(crop, symptoms_list):
    if crop not in PEST_DB:
        return {"result": "No data for crop"}

    possible = []

    for pest, data in PEST_DB[crop].items():
        match_score = len(set(symptoms_list) & set(data["symptoms"])) / len(data["symptoms"])

        if match_score > 0:
            possible.append({
                "pest": pest,
                "match_score": round(match_score, 2),
                "severity": data["severity"],
                "treatment": data["treatment"],
                "prevention": data["prevention"]
            })

    return sorted(possible, key=lambda x: x["match_score"], reverse=True)


# ----------------------------
# RISK ENGINE
# ----------------------------

def pest_risk_assessment(weather_rainfall, humidity, crop):
    risk = 0

    if humidity > 70:
        risk += 30
    if weather_rainfall == "high":
        risk += 30
    if crop in ["tomato", "maize", "potato"]:
        risk += 20

    level = "low"

    if risk > 70:
        level = "very_high"
    elif risk > 50:
        level = "high"
    elif risk > 30:
        level = "medium"

    return {
        "crop": crop,
        "risk_score": risk,
        "risk_level": level,
        "advice": "Increase scouting frequency and preventive spraying"
    }


# ----------------------------
# OUTBREAK SIMULATOR
# ----------------------------

def outbreak_warning(region, crop, season):
    high_risk_regions = ["Western", "Rift Valley", "Central"]

    risk = 0

    if region in high_risk_regions:
        risk += 40

    if season == "long_rains":
        risk += 30

    if crop in ["maize", "tomato"]:
        risk += 20

    return {
        "region": region,
        "crop": crop,
        "outbreak_risk": risk,
        "status": "danger" if risk > 60 else "moderate"
    }