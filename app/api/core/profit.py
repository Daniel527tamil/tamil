# profit.py
# Profit prediction + decision simulation engine

from datetime import datetime


# ----------------------------
# BASIC COST ESTIMATES (KES)
# ----------------------------

DEFAULT_COSTS = {
    "maize": 25000,
    "tomato": 60000,
    "potato": 40000,
    "onion": 70000,
    "cabbage": 50000,
    "beans": 20000
}


# ----------------------------
# PROFIT CALCULATOR
# ----------------------------

def calculate_profit(crop, acreage, yield_per_acre, market_price_per_kg, cost=None):
    if cost is None:
        cost = DEFAULT_COSTS.get(crop, 50000)

    total_yield = yield_per_acre * acreage
    revenue = total_yield * market_price_per_kg
    profit = revenue - cost

    return {
        "crop": crop,
        "acreage": acreage,
        "total_yield_kg": total_yield,
        "revenue_kes": revenue,
        "cost_kes": cost,
        "profit_kes": profit,
        "timestamp": datetime.now().isoformat()
    }


# ----------------------------
# LIVESTOCK PROFIT MODEL
# ----------------------------

def livestock_profit(animal, count, unit_profit):
    revenue = count * unit_profit

    return {
        "animal": animal,
        "count": count,
        "revenue_kes": revenue,
        "timestamp": datetime.now().isoformat()
    }


# ----------------------------
# WHAT-IF SIMULATOR
# ----------------------------

def compare_crops(crop_a, crop_b):
    """
    Simple comparison model (placeholder intelligence layer)
    """

    crops = {
        "tomato": {"profit_index": 0.85},
        "maize": {"profit_index": 0.45},
        "onion": {"profit_index": 0.75},
        "cabbage": {"profit_index": 0.65},
        "potato": {"profit_index": 0.70}
    }

    a = crops.get(crop_a, {"profit_index": 0.5})["profit_index"]
    b = crops.get(crop_b, {"profit_index": 0.5})["profit_index"]

    better = crop_a if a > b else crop_b

    return {
        "crop_a": crop_a,
        "crop_b": crop_b,
        "better_option": better,
        "difference": abs(a - b)
    }


# ----------------------------
# SEASON PROFIT FORECAST
# ----------------------------

def season_forecast(crop, region_risk_factor, yield_estimate, price_forecast):
    adjusted_yield = yield_estimate * (1 - region_risk_factor)

    revenue = adjusted_yield * price_forecast

    return {
        "crop": crop,
        "adjusted_yield": adjusted_yield,
        "price_forecast": price_forecast,
        "revenue": revenue,
        "risk_factor": region_risk_factor
    }


# ----------------------------
# BREAK-EVEN ANALYSIS
# ----------------------------

def break_even_analysis(cost, yield_per_acre, price_per_kg):
    if yield_per_acre == 0:
        return {"error": "Invalid yield"}

    break_even_price = cost / yield_per_acre

    status = "profitable" if price_per_kg > break_even_price else "loss"

    return {
        "break_even_price": break_even_price,
        "market_price": price_per_kg,
        "status": status
    }