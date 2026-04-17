from datetime import datetime

REPUTATION = {}

# ----------------------------
# INIT USER
# ----------------------------
def init_user(user_id):

    if user_id not in REPUTATION:
        REPUTATION[user_id] = {
            "user_id": user_id,
            "score": 50,  # start neutral
            "total_orders": 0,
            "successful_orders": 0,
            "failed_orders": 0,
            "late_deliveries": 0,
            "fraud_flags": 0,
            "last_updated": datetime.now().isoformat()
        }

    return REPUTATION[user_id]


# ----------------------------
# POSITIVE EVENT
# ----------------------------
def reward_success(user_id):

    u = init_user(user_id)

    u["score"] += 5
    u["successful_orders"] += 1
    u["total_orders"] += 1
    u["last_updated"] = datetime.now().isoformat()

    return u


# ----------------------------
# NEGATIVE EVENT
# ----------------------------
def punish_failure(user_id, reason="failure"):

    u = init_user(user_id)

    u["score"] -= 10
    u["failed_orders"] += 1
    u["total_orders"] += 1

    if reason == "late":
        u["late_deliveries"] += 1
        u["score"] -= 5

    if reason == "fraud":
        u["fraud_flags"] += 1
        u["score"] -= 25

    u["last_updated"] = datetime.now().isoformat()

    return u


# ----------------------------
# GET SCORE
# ----------------------------
def get_score(user_id):

    u = init_user(user_id)
    return u["score"]


# ----------------------------
# USER LEVEL CLASSIFICATION
# ----------------------------
def get_level(user_id):

    score = get_score(user_id)

    if score >= 80:
        return "PLATINUM"
    elif score >= 65:
        return "GOLD"
    elif score >= 50:
        return "SILVER"
    else:
        return "RISK"