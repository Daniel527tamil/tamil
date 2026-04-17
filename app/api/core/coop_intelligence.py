# coop_intelligence.py

from datetime import datetime
import uuid

import whatsapp  # optional integration

# ----------------------------
# STORAGE
# ----------------------------

CREDIT_PROFILES = {}
LOAN_HISTORY = []
RISK_LOGS = []


# ----------------------------
# 1️⃣ CREDIT SCORE ENGINE
# ----------------------------

def calculate_credit_score(user_id, coop_data):

    contributions = coop_data.get("contributions", [])
    loans = coop_data.get("loans", [])

    total_contributed = sum(c["amount"] for c in contributions if c["user_id"] == user_id)
    loan_count = len([l for l in loans if l["user_id"] == user_id])
    defaulted = len([l for l in loans if l.get("status") == "defaulted"])

    score = 50  # base score

    # positive behavior
    score += total_contributed * 0.01

    # loan discipline
    score -= loan_count * 5
    score -= defaulted * 20

    score = max(0, min(100, score))

    CREDIT_PROFILES[user_id] = {
        "score": score,
        "updated_at": datetime.now().isoformat()
    }

    return CREDIT_PROFILES[user_id]


# ----------------------------
# 2️⃣ LOAN RISK ANALYSIS
# ----------------------------

def evaluate_loan_risk(user_id, amount, coop_balance, credit_score):

    risk = 0

    # credit factor
    if credit_score < 40:
        risk += 40
    elif credit_score < 60:
        risk += 20

    # exposure factor
    if amount > coop_balance * 0.3:
        risk += 30

    # extreme borrower
    if amount > coop_balance * 0.5:
        risk += 40

    risk = min(100, risk)

    decision = "APPROVE" if risk < 50 else "REJECT"

    risk_report = {
        "user_id": user_id,
        "risk_score": risk,
        "decision": decision,
        "timestamp": datetime.now().isoformat()
    }

    RISK_LOGS.append(risk_report)

    return risk_report


# ----------------------------
# 3️⃣ INTEREST / PROFIT SHARING
# ----------------------------

def calculate_dividends(coop_balance, contribution_share):

    return coop_balance * contribution_share


def apply_interest(loan_amount, rate=0.05):

    return loan_amount * (1 + rate)


# ----------------------------
# 4️⃣ LOAN PROCESSOR (FULL LOGIC)
# ----------------------------

def process_loan(coop, user_id, amount):

    credit = calculate_credit_score(user_id, coop)

    risk = evaluate_loan_risk(
        user_id,
        amount,
        coop["balance"],
        credit["score"]
    )

    if risk["decision"] == "REJECT":

        # optional WhatsApp alert
        try:
            whatsapp.send_whatsapp(
                coop.get("admin_phone", ""),
                f"Loan rejected for {user_id}. Risk: {risk['risk_score']}"
            )
        except:
            pass

        return {
            "status": "rejected",
            "risk": risk
        }

    loan = {
        "id": str(uuid.uuid4()),
        "user_id": user_id,
        "amount": amount,
        "status": "approved",
        "interest_rate": 0.05,
        "repayable": apply_interest(amount),
        "created_at": datetime.now().isoformat()
    }

    LOAN_HISTORY.append(loan)

    coop["balance"] -= amount

    return {
        "status": "approved",
        "loan": loan,
        "remaining_balance": coop["balance"]
    }


# ----------------------------
# 5️⃣ USER FINANCIAL PROFILE
# ----------------------------

def get_user_profile(user_id):

    return {
        "credit": CREDIT_PROFILES.get(user_id, {"score": 50}),
        "loans": [
            l for l in LOAN_HISTORY if l["user_id"] == user_id
        ],
        "risk_events": [
            r for r in RISK_LOGS if r["user_id"] == user_id
        ]
    }