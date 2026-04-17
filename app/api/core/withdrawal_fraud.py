from datetime import datetime, timedelta

WITHDRAWAL_LOGS = []


# ----------------------------
# FRAUD SCORING ENGINE
# ----------------------------
def analyze_withdrawal(user_id, amount, wallet_history, reputation_score):

    score = 0
    reasons = []

    now = datetime.now()

    # ----------------------------
    # 1. TOO MANY WITHDRAWALS (24H)
    # ----------------------------
    recent = [
        w for w in wallet_history
        if datetime.fromisoformat(w["created_at"]) > now - timedelta(hours=24)
    ]

    if len(recent) >= 3:
        score += 35
        reasons.append("Too many withdrawals in 24h")


    # ----------------------------
    # 2. HIGH AMOUNT ANOMALY
    # ----------------------------
    avg = sum(w["amount"] for w in wallet_history) / len(wallet_history) if wallet_history else amount

    if amount > avg * 3:
        score += 30
        reasons.append("Amount unusually high compared to history")


    # ----------------------------
    # 3. LOW REPUTATION RISK
    # ----------------------------
    if reputation_score < 50:
        score += 25
        reasons.append("Low user reputation score")


    # ----------------------------
    # 4. FIRST TIME WITHDRAWAL HIGH VALUE
    # ----------------------------
    if len(wallet_history) == 0 and amount > 5000:
        score += 20
        reasons.append("High first-time withdrawal")


    # ----------------------------
    # FINAL RISK CLASSIFICATION
    # ----------------------------
    if score >= 70:
        risk = "HIGH"
    elif score >= 40:
        risk = "MEDIUM"
    else:
        risk = "LOW"


    result = {
        "risk_score": score,
        "risk_level": risk,
        "reasons": reasons,
        "timestamp": now.isoformat()
    }

    WITHDRAWAL_LOGS.append(result)

    return result