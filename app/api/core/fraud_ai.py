# fraud_ai.py

from datetime import datetime
import uuid

# ----------------------------
# STORAGE
# ----------------------------

FRAUD_LOGS = []
BLOCKED_USERS = set()


# ----------------------------
# CORE RISK ENGINE
# ----------------------------

def assess_risk(user_id, amount, context="transaction", metadata=None):

    """
    Central fraud decision engine.
    Used by ALL financial modules.
    """

    metadata = metadata or {}

    risk_score = 0

    # ----------------------------
    # AMOUNT RISK
    # ----------------------------
    if amount >= 100000:
        risk_score += 40
    elif amount >= 50000:
        risk_score += 25
    elif amount >= 10000:
        risk_score += 10


    # ----------------------------
    # CONTEXT RISK
    # ----------------------------
    context_weights = {
        "withdrawal": 15,
        "escrow": 10,
        "loan": 20,
        "wallet_transfer": 10,
        "coop": 8,
        "transaction": 5
    }

    risk_score += context_weights.get(context, 5)


    # ----------------------------
    # BEHAVIOR SIGNALS (BASIC RULES)
    # ----------------------------
    if metadata.get("failed_attempts", 0) > 3:
        risk_score += 25

    if metadata.get("new_user", False):
        risk_score += 15

    if metadata.get("rapid_transactions", False):
        risk_score += 20

    if metadata.get("blacklisted_device", False):
        risk_score += 40


    # ----------------------------
    # FINAL DECISION
    # ----------------------------
    status = "SAFE"

    if risk_score >= 80:
        status = "BLOCK"
        BLOCKED_USERS.add(user_id)

    elif risk_score >= 50:
        status = "REVIEW"


    result = {
        "id": str(uuid.uuid4()),
        "user_id": user_id,
        "risk_score": risk_score,
        "status": status,
        "context": context,
        "timestamp": datetime.now().isoformat(),
        "metadata": metadata
    }

    FRAUD_LOGS.append(result)

    return result


# ----------------------------
# USER BLOCK CHECK
# ----------------------------

def is_blocked(user_id):

    return user_id in BLOCKED_USERS


# ----------------------------
# AUTO ENFORCEMENT WRAPPER
# ----------------------------

def enforce_risk(user_id, amount, context="transaction", metadata=None):

    """
    Use this instead of assess_risk when you want automatic blocking.
    """

    risk = assess_risk(user_id, amount, context, metadata)

    if risk["status"] == "BLOCK":
        return {
            "allowed": False,
            "reason": "High fraud risk",
            "risk": risk
        }

    return {
        "allowed": True,
        "risk": risk
    }


# ----------------------------
# FRAUD ANALYTICS
# ----------------------------

def get_user_risk_history(user_id):

    return [
        r for r in FRAUD_LOGS
        if r["user_id"] == user_id
    ]


def get_fraud_logs(limit=100):

    return FRAUD_LOGS[-limit:]


# ----------------------------
# SIMPLE DEVICE / PATTERN SCORING (HOOK FOR FUTURE AI)
# ----------------------------

def behavior_score(user_id, wallet_balance=0, tx_count=0, disputes=0):

    score = 100

    score -= disputes * 20
    score -= tx_count * 2

    if wallet_balance > 200000:
        score -= 5

    return {
        "user_id": user_id,
        "behavior_score": max(0, min(100, score))
    }