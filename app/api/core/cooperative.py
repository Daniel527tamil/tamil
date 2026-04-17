# cooperative.py

import uuid
from datetime import datetime

# ----------------------------
# STORAGE
# ----------------------------

COOPS = {}
CONTRIBUTIONS = []
LOANS = []


# ----------------------------
# CREATE COOPERATIVE
# ----------------------------

def create_coop(name, members):

    coop_id = str(uuid.uuid4())

    COOPS[coop_id] = {
        "id": coop_id,
        "name": name,
        "members": members,
        "balance": 0,
        "created_at": datetime.now().isoformat()
    }

    return COOPS[coop_id]


# ----------------------------
# CONTRIBUTE FUNDS
# ----------------------------

def contribute(coop_id, user_id, amount):

    if coop_id not in COOPS:
        return {"error": "Cooperative not found"}

    COOPS[coop_id]["balance"] += amount

    record = {
        "coop_id": coop_id,
        "user_id": user_id,
        "amount": amount,
        "timestamp": datetime.now().isoformat()
    }

    CONTRIBUTIONS.append(record)

    return {
        "message": "Contribution successful",
        "balance": COOPS[coop_id]["balance"],
        "record": record
    }


# ----------------------------
# REQUEST LOAN
# ----------------------------

def request_loan(coop_id, user_id, amount):

    coop = COOPS.get(coop_id)

    if not coop:
        return {"error": "Cooperative not found"}

    if amount > coop["balance"] * 0.3:
        return {"error": "Loan exceeds allowed limit (30% of pool)"}

    loan = {
        "id": str(uuid.uuid4()),
        "coop_id": coop_id,
        "user_id": user_id,
        "amount": amount,
        "status": "pending",
        "created_at": datetime.now().isoformat()
    }

    LOANS.append(loan)

    return loan


# ----------------------------
# APPROVE LOAN
# ----------------------------

def approve_loan(loan_id):

    for loan in LOANS:

        if loan["id"] == loan_id:

            coop = COOPS[loan["coop_id"]]

            if loan["amount"] > coop["balance"]:
                return {"error": "Insufficient funds"}

            coop["balance"] -= loan["amount"]
            loan["status"] = "approved"

            return {
                "message": "Loan approved",
                "loan": loan,
                "remaining_balance": coop["balance"]
            }

    return {"error": "Loan not found"}


# ----------------------------
# GET COOPERATIVE STATUS
# ----------------------------

def get_coop(coop_id):

    return {
        "coop": COOPS.get(coop_id),
        "contributions": [
            c for c in CONTRIBUTIONS if c["coop_id"] == coop_id
        ],
        "loans": [
            l for l in LOANS if l["coop_id"] == coop_id
        ]
    }