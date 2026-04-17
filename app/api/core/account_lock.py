from datetime import datetime

LOCKED_ACCOUNTS = {}


# ----------------------------
# LOCK ACCOUNT
# ----------------------------
def lock_account(user_id, reason, severity="HIGH"):

    LOCKED_ACCOUNTS[user_id] = {
        "user_id": user_id,
        "status": "LOCKED",
        "reason": reason,
        "severity": severity,
        "locked_at": datetime.now().isoformat()
    }

    return LOCKED_ACCOUNTS[user_id]


# ----------------------------
# UNLOCK ACCOUNT (ADMIN ONLY)
# ----------------------------
def unlock_account(user_id):

    if user_id in LOCKED_ACCOUNTS:
        LOCKED_ACCOUNTS[user_id]["status"] = "ACTIVE"
        LOCKED_ACCOUNTS[user_id]["unlocked_at"] = datetime.now().isoformat()

    return LOCKED_ACCOUNTS.get(user_id)


# ----------------------------
# CHECK STATUS
# ----------------------------
def is_locked(user_id):

    user = LOCKED_ACCOUNTS.get(user_id)

    if not user:
        return False

    return user["status"] == "LOCKED"

audit_chain.add_block({
    "type": "ACCOUNT_LOCKED",
    "user_id": user_id,
    "reason": reason
})


# ----------------------------
# GET ALL LOCKED USERS
# ----------------------------
def get_locked_accounts():
    return LOCKED_ACCOUNTS