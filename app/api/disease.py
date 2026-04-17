# disease.py
# Disease detection and treatment intelligence system

from datetime import datetime


# ----------------------------
# DISEASE DATABASE (CROPS)
# ----------------------------

CROP_DISEASES = {
    "maize": {
        "maize_streak_virus": {
            "symptoms": ["yellow streaks", "stunted growth", "thin leaves"],
            "severity": "high",
            "cause": "virus",
            "treatment": {
                "chemical": [],
                "organic": ["remove infected plants", "use resistant seeds"]
            },
            "prevention": ["control leaf hoppers", "early planting"]
        },

        "gray_leaf_spot": {
            "symptoms": ["gray lesions", "leaf drying"],
            "severity": "medium",
            "cause": "fungus",
            "treatment": {
                "chemical": ["Triazoles", "Mancozeb"],
                "organic": ["crop rotation", "field sanitation"]
            },
            "prevention": ["avoid dense planting"]
        }
    },

    "tomato": {
        "late_blight": {
            "symptoms": ["dark spots on leaves", "fruit rot", "rapid wilting"],
            "severity": "very_high",
            "cause": "fungus",
            "treatment": {
                "chemical": ["Chlorothalonil", "Mancozeb"],
                "organic": ["copper spray", "remove infected parts"]
            },
            "prevention": ["avoid overhead irrigation", "good spacing"]
        },

        "bacterial_wilt": {
            "symptoms": ["sudden wilting", "stem browning"],
            "severity": "high",
            "cause": "bacteria",
            "treatment": {
                "chemical": [],
                "organic": ["remove infected plants", "soil sterilization"]
            },
            "prevention": ["crop rotation", "clean tools"]
        }
    },

    "potato": {
        "late_blight": {
            "symptoms": ["brown patches", "leaf collapse"],
            "severity": "very_high",
            "cause": "fungus",
            "treatment": {
                "chemical": ["Metalaxyl", "Mancozeb"],
                "organic": ["remove infected plants"]
            },
            "prevention": ["hilling soil", "proper spacing"]
        }
    }
}


# ----------------------------
# LIVESTOCK DISEASES
# ----------------------------

LIVESTOCK_DISEASES = {
    "cattle": {
        "foot_and_mouth": {
            "symptoms": ["blisters in mouth", "drooling", "lameness"],
            "severity": "very_high",
            "treatment": {
                "chemical": ["antibiotics (secondary infections)"],
                "organic": ["isolation", "supportive care"]
            },
            "prevention": ["vaccination", "quarantine new animals"]
        }
    },

    "poultry": {
        "newcastle_disease": {
            "symptoms": ["sudden death", "twisted neck", "respiratory distress"],
            "severity": "very_high",
            "treatment": {
                "chemical": [],
                "organic": ["isolation", "heat support"]
            },
            "prevention": ["vaccination", "biosecurity"]
        }
    }
}


# ----------------------------
# DISEASE DETECTION ENGINE
# ----------------------------

def detect_crop_disease(crop, symptoms):
    if crop not in CROP_DISEASES:
        return {"result": "No crop data available"}

    matches = []

    for disease, data in CROP_DISEASES[crop].items():
        score = len(set(symptoms) & set(data["symptoms"])) / len(data["symptoms"])

        if score > 0:
            matches.append({
                "disease": disease,
                "match_score": round(score, 2),
                "severity": data["severity"],
                "cause": data["cause"],
                "treatment": data["treatment"],
                "prevention": data["prevention"]
            })

    return sorted(matches, key=lambda x: x["match_score"], reverse=True)


# ----------------------------
# LIVESTOCK DISEASE DETECTION
# ----------------------------

def detect_livestock_disease(animal_type, symptoms):
    if animal_type not in LIVESTOCK_DISEASES:
        return {"result": "No livestock data available"}

    matches = []

    for disease, data in LIVESTOCK_DISEASES[animal_type].items():
        score = len(set(symptoms) & set(data["symptoms"])) / len(data["symptoms"])

        if score > 0:
            matches.append({
                "disease": disease,
                "match_score": round(score, 2),
                "severity": data["severity"],
                "treatment": data["treatment"],
                "prevention": data["prevention"]
            })

    return sorted(matches, key=lambda x: x["match_score"], reverse=True)


# ----------------------------
# RISK ANALYSIS ENGINE
# ----------------------------

def disease_risk(crop, humidity, rainfall, density):
    risk = 0

    if humidity > 70:
        risk += 30
    if rainfall == "high":
        risk += 30
    if density == "high":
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
        "advice": "Increase scouting + preventive spraying"
    }


# ----------------------------
# PREVENTION ADVISOR
# ----------------------------

def prevention_plan(crop_or_animal):
    return {
        "target": crop_or_animal,
        "general_advice": [
            "Maintain field hygiene",
            "Use certified seeds/stock",
            "Rotate crops",
            "Monitor weekly for symptoms"
        ],
        "biosecurity": "Keep infected plants/animals isolated immediately"
    }