BLACKLIST = {}


# ----------------------------
# ADD USER TO BLACKLIST
# ----------------------------
def blacklist_user(user_id, reason, score):

    BLACKLIST[user_id] = {
        "user_id": user_id,
        "reason": reason,
        "fraud_score": score,
        "status": "banned",
        "timestamp": None
    }

    return BLACKLIST[user_id]


# ----------------------------
# CHECK IF BANNED
# ----------------------------
def is_banned(user_id):

    user = BLACKLIST.get(user_id)

    if not user:
        return False

    return user["status"] == "banned"


# ----------------------------
# GET ALL BANNED USERS
# ----------------------------
def get_blacklist():
    return BLACKLIST