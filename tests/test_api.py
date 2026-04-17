# test_api.py
# Integration tests for full farm AI system

import crops
import livestock
import kenya
import notebook
import pest
import disease
import profit
import market
import weather
import utils


# ----------------------------
# TEST 1: CROP PROFIT ENGINE
# ----------------------------

def test_crop_profit():
    result = profit.calculate_profit(
        crop="tomato",
        acreage=1,
        yield_per_acre=8000,
        market_price_per_kg=60
    )
    print("\n[TEST] Crop Profit:", result)


# ----------------------------
# TEST 2: LIVESTOCK PROFIT
# ----------------------------

def test_livestock():
    result = livestock.estimate_profit("dairy_cow")
    print("\n[TEST] Livestock Profit:", result)


# ----------------------------
# TEST 3: KENYA REGION INTELLIGENCE
# ----------------------------

def test_kenya():
    result = kenya.get_region_by_county("Nyeri")
    print("\n[TEST] Kenya Region:", result)


# ----------------------------
# TEST 4: PEST DETECTION
# ----------------------------

def test_pest():
    result = pest.detect_pest("maize", ["holes in leaves", "frass"])
    print("\n[TEST] Pest Detection:", result)


# ----------------------------
# TEST 5: DISEASE DETECTION
# ----------------------------

def test_disease():
    result = disease.detect_crop_disease("tomato", ["dark spots on leaves", "fruit rot"])
    print("\n[TEST] Disease Detection:", result)


# ----------------------------
# TEST 6: WEATHER ENGINE
# ----------------------------

def test_weather():
    w = weather.get_current_weather("Nairobi")
    risk = weather.weather_risk_assessment(w, "maize")
    print("\n[TEST] Weather:", w)
    print("\n[TEST] Weather Risk:", risk)


# ----------------------------
# TEST 7: MARKET SYSTEM
# ----------------------------

def test_market():
    market.list_produce("John", "tomato", 500, 50, "Nakuru")
    market.post_request("Buyer1", "tomato", 300, 70, "Nairobi")

    matches = market.match_market()
    print("\n[TEST] Market Matches:", matches)


# ----------------------------
# TEST 8: NOTEBOOK MEMORY
# ----------------------------

def test_notebook():
    notebook.add_crop_record("maize", 2, ["DAP", "CAN"], 4000)
    notebook.add_income("tomato sale", 30000, "Sold at Wakulima Market")
    notebook.add_expense("fertilizer", 10000, "DAP purchase")

    summary = notebook.get_farm_summary()
    print("\n[TEST] Notebook Summary:", summary)


# ----------------------------
# TEST 9: UTILS ENGINE
# ----------------------------

def test_utils():
    price = utils.simulate_price(50)
    yield_sim = utils.simulate_yield(1000)
    print("\n[TEST] Utils Price:", price)
    print("\n[TEST] Utils Yield:", yield_sim)


# ----------------------------
# RUN ALL TESTS
# ----------------------------

def run_all_tests():
    print("\n==============================")
    print(" FARM AI SYSTEM TEST START ")
    print("==============================")

    test_crop_profit()
    test_livestock()
    test_kenya()
    test_pest()
    test_disease()
    test_weather()
    test_market()
    test_notebook()
    test_utils()

    print("\n==============================")
    print(" TEST COMPLETE ")
    print("==============================\n")


if __name__ == "__main__":
    run_all_tests()