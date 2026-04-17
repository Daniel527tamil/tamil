# notebook.py
# Farm Notebook System - Memory, Records, and Tracking Layer

from datetime import datetime

FARM_NOTEBOOK = {
    "crops": [],
    "livestock": [],
    "expenses": [],
    "income": [],
    "decisions": [],
    "season_reports": []
}


def add_crop_record(crop_name, acreage, inputs, expected_yield):
    entry = {
        "type": "crop",
        "crop": crop_name,
        "acreage": acreage,
        "inputs": inputs,
        "expected_yield": expected_yield,
        "timestamp": datetime.now().isoformat()
    }
    FARM_NOTEBOOK["crops"].append(entry)
    return entry


def add_livestock_record(animal, count, cost, notes=""):
    entry = {
        "type": "livestock",
        "animal": animal,
        "count": count,
        "cost": cost,
        "notes": notes,
        "timestamp": datetime.now().isoformat()
    }
    FARM_NOTEBOOK["livestock"].append(entry)
    return entry


def add_expense(category, amount, description):
    entry = {
        "type": "expense",
        "category": category,
        "amount": amount,
        "description": description,
        "timestamp": datetime.now().isoformat()
    }
    FARM_NOTEBOOK["expenses"].append(entry)
    return entry


def add_income(source, amount, description):
    entry = {
        "type": "income",
        "source": source,
        "amount": amount,
        "description": description,
        "timestamp": datetime.now().isoformat()
    }
    FARM_NOTEBOOK["income"].append(entry)
    return entry


def log_decision(decision_type, detail, result=None):
    entry = {
        "type": "decision",
        "decision": decision_type,
        "detail": detail,
        "result": result,
        "timestamp": datetime.now().isoformat()
    }
    FARM_NOTEBOOK["decisions"].append(entry)
    return entry


def generate_season_report():
    total_income = sum(i["amount"] for i in FARM_NOTEBOOK["income"])
    total_expense = sum(e["amount"] for e in FARM_NOTEBOOK["expenses"])

    crops = len(FARM_NOTEBOOK["crops"])
    livestock = len(FARM_NOTEBOOK["livestock"])

    report = {
        "total_income": total_income,
        "total_expense": total_expense,
        "profit": total_income - total_expense,
        "crops_recorded": crops,
        "livestock_records": livestock,
        "timestamp": datetime.now().isoformat()
    }

    FARM_NOTEBOOK["season_reports"].append(report)
    return report


def get_crop_history(crop_name):
    return [c for c in FARM_NOTEBOOK["crops"] if c["crop"] == crop_name]


def get_best_performing_crops():
    performance = {}

    for crop in FARM_NOTEBOOK["crops"]:
        name = crop["crop"]
        if name not in performance:
            performance[name] = 0
        performance[name] += crop.get("expected_yield", 0)

    return sorted(performance.items(), key=lambda x: x[1], reverse=True)


def get_farm_summary():
    return {
        "total_crops": len(FARM_NOTEBOOK["crops"]),
        "total_livestock": len(FARM_NOTEBOOK["livestock"]),
        "total_income": sum(i["amount"] for i in FARM_NOTEBOOK["income"]),
        "total_expense": sum(e["amount"] for e in FARM_NOTEBOOK["expenses"]),
        "net_profit": sum(i["amount"] for i in FARM_NOTEBOOK["income"]) -
                      sum(e["amount"] for e in FARM_NOTEBOOK["expenses"])
    }