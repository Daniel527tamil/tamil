# kenya.py
# Kenya Agricultural Intelligence Layer for Crop AI System

KENYA_REGIONS = {
    "Central": {
        "counties": ["Kiambu", "Murang'a", "Nyeri", "Nyandarua", "Kirinyaga"],
        "climate": "cool_highland",
        "rainfall": "high",
        "main_crops": ["tea", "coffee", "potato", "maize", "beans", "avocado"]
    },

    "Rift Valley": {
        "counties": ["Nakuru", "Uasin Gishu", "Elgeyo Marakwet", "Bomet", "Narok"],
        "climate": "moderate_highland",
        "rainfall": "medium",
        "main_crops": ["maize", "wheat", "barley", "potato", "dairy_fodder"]
    },

    "Eastern": {
        "counties": ["Machakos", "Kitui", "Embu", "Meru", "Tharaka Nithi"],
        "climate": "semi_arid",
        "rainfall": "low_to_medium",
        "main_crops": ["sorghum", "millet", "cowpeas", "green_grams", "mango"]
    },

    "Coast": {
        "counties": ["Mombasa", "Kilifi", "Kwale", "Lamu", "Taita Taveta"],
        "climate": "tropical_humid",
        "rainfall": "high",
        "main_crops": ["coconut", "cashew", "cassava", "mango", "pineapple"]
    },

    "Western": {
        "counties": ["Kakamega", "Vihiga", "Bungoma", "Busia"],
        "climate": "humid_highland",
        "rainfall": "high",
        "main_crops": ["maize", "sugarcane", "beans", "bananas", "vegetables"]
    },

    "Nyanza": {
        "counties": ["Kisumu", "Siaya", "Homa Bay", "Migori", "Kisii"],
        "climate": "lake_effect_humid",
        "rainfall": "medium_high",
        "main_crops": ["maize", "rice", "sugarcane", "cassava", "fish_farming"]
    },

    "Northern": {
        "counties": ["Turkana", "Marsabit", "Mandera", "Wajir", "Samburu"],
        "climate": "arid",
        "rainfall": "very_low",
        "main_crops": ["goat_farming", "camel_farming", "sorghum", "drought_resistant_crops"]
    }
}


SEASONS_KENYA = {
    "long_rains": {
        "start": "March",
        "end": "June",
        "best_crops": ["maize", "beans", "potato", "vegetables"]
    },

    "short_rains": {
        "start": "October",
        "end": "December",
        "best_crops": ["maize", "beans", "kale", "vegetables"]
    }
}


MARKET_HUBS = {
    "Nairobi": {
        "demand": "very_high",
        "key_markets": ["Wakulima Market", "Gikomba", "City Market"],
        "best_selling": ["vegetables", "fruits", "poultry", "milk"]
    },

    "Mombasa": {
        "demand": "high",
        "key_markets": ["Kongowea Market"],
        "best_selling": ["fruits", "coconut", "fish", "spices"]
    },

    "Kisumu": {
        "demand": "medium_high",
        "key_markets": ["Kibuye Market"],
        "best_selling": ["fish", "rice", "maize", "vegetables"]
    },

    "Eldoret": {
        "demand": "high",
        "key_markets": ["Eldoret Market"],
        "best_selling": ["maize", "wheat", "milk", "beans"]
    }
}


def get_region_by_county(county_name):
    for region, data in KENYA_REGIONS.items():
        if county_name in data["counties"]:
            return {
                "region": region,
                "climate": data["climate"],
                "rainfall": data["rainfall"],
                "main_crops": data["main_crops"]
            }
    return None


def recommend_crops(county_name, crop_database):
    region_data = get_region_by_county(county_name)

    if not region_data:
        return ["No data for this county"]

    suitable = []

    for crop, data in crop_database.items():
        if crop in region_data["main_crops"]:
            suitable.append({
                "crop": crop,
                "reason": "Naturally suited to region",
                "market": "High local demand"
            })

    return suitable


def get_season_recommendation(month):
    for season, data in SEASONS_KENYA.items():
        if month in data["start"] or month in data["end"]:
            return data["best_crops"]

    return ["general_crops"]


def get_market_hotspots():
    return {
        market: info["best_selling"]
        for market, info in MARKET_HUBS.items()
    }