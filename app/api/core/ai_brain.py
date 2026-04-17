# ai_brain.py
# Central decision engine for Farm AI system

import weather
import pest
import disease
import profit
import market
import database
import orders

# ----------------------------
# CORE DECISION ENGINE
# ----------------------------

def analyze_farm(crop, acreage, location):
    """
    Main AI brain function:
    combines all modules into one decision
    """

    # 1. WEATHER ANALYSIS
    w = weather.get_current_weather(location)
    weather_risk = weather.weather_risk_assessment(w, crop)

    # 2. MARKET PRICE SIGNAL
    listings = market.get_listings()
    avg_price = calculate_avg_market_price(listings, crop)

    # 3. PROFIT SIMULATION
    profit_data = profit.calculate_profit(
        crop=crop,
        acreage=acreage,
        yield_per_acre=estimate_yield(crop),
        market_price=avg_price
    )

    # 4. RISK SCORING
    risk_score = 0

    if weather_risk["risk_level"] in ["high", "very_high"]:
        risk_score += 40

    pest_risk = pest.detect_pest(crop, ["general"])
    if pest_risk.get("risk") == "high":
        risk_score += 30

    disease_risk = disease.detect_crop_disease(crop, ["general"])
    if disease_risk.get("risk") == "high":
        risk_score += 30

    # 5. FINAL DECISION LOGIC
    decision = ""

    if profit_data["profit_kes"] < 0:
        decision = "❌ DO NOT PLANT — expected loss"
    elif risk_score > 60:
        decision = "⚠️ HIGH RISK — plant only with intervention (spray, irrigation, monitoring)"
    elif profit_data["profit_kes"] > 50000 and risk_score < 40:
        decision = "✅ HIGHLY RECOMMENDED — strong profit + low risk"
    else:
        decision = "🟡 MODERATE — proceed with caution"

    return {
        "crop": crop,
        "location": location,
        "weather_risk": weather_risk,
        "market_price": avg_price,
        "profit_estimate": profit_data,
        "risk_score": risk_score,
        "decision": decision
    }


# ----------------------------
# MARKET ANALYSIS HELPERS
# ----------------------------

def calculate_avg_market_price(listings, crop):
    prices = [l[4] for l in listings if l[2] == crop]  # price column

    if not prices:
        return 50  # fallback default price

    return sum(prices) / len(prices)

def analyze_market_power(crop):
    all_orders = orders.get_orders()

    crop_orders = [o for o in all_orders if o["product"] == crop]

    total_volume = sum(o["quantity"] for o in crop_orders)

    avg_price = 0
    if crop_orders:
        avg_price = sum(o["total_price"] for o in crop_orders) / len(crop_orders)

    return {
        "crop": crop,
        "demand_volume": total_volume,
        "avg_market_price": avg_price,
        "market_strength": "high" if total_volume > 1000 else "low"
    }


# ----------------------------
# YIELD ESTIMATION (BASIC MODEL)
# ----------------------------

def estimate_yield(crop):
    base_yields = {
        "tomato": 8000,
        "maize": 4000,
        "beans": 1200,
        "potato": 10000,
        "onion": 9000
    }

    return base_yields.get(crop, 3000)


# ----------------------------
# SYSTEM TEST FUNCTION
# ----------------------------

def run_brain_test():
    result = analyze_farm(
        crop="tomato",
        acreage=1,
        location="Nairobi"
    )

    print("\n=== FARM AI BRAIN OUTPUT ===")
    for k, v in result.items():
        print(f"{k}: {v}")


# ----------------------------
# RUN TEST
# ----------------------------

if __name__ == "__main__":
    run_brain_test()