# escrow_engine.py

from datetime import datetime
import uuid

ESCROW = {}


# ----------------------------
# CREATE ESCROW HOLD
# ----------------------------

def hold_funds(order_id, buyer, amount):

    ESCROW[order_id] = {
        "id": order_id,
        "buyer": buyer,
        "amount": amount,
        "status": "HELD",
        "created_at": datetime.now().isoformat()
    }

    return ESCROW[order_id]


# ----------------------------
# RELEASE TO SELLER
# ----------------------------

def release_funds(order_id, seller, wallet, fee_percent=5):

    escrow = ESCROW.get(order_id)

    if not escrow:
        return {"error": "Escrow not found"}

    amount = escrow["amount"]

    fee = amount * (fee_percent / 100)
    payout = amount - fee

    # credit seller wallet
    wallet.credit(seller, payout, "escrow_release")

    escrow["status"] = "RELEASED"
    escrow["fee"] = fee
    escrow["released_at"] = datetime.now().isoformat()

    return {
        "message": "Funds released",
        "seller_paid": payout,
        "platform_fee": fee
    }


# ----------------------------
# REFUND BUYER
# ----------------------------

def refund(order_id, wallet):

    escrow = ESCROW.get(order_id)

    if not escrow:
        return {"error": "Escrow not found"}

    wallet.credit(escrow["buyer"], escrow["amount"], "refund")

    escrow["status"] = "REFUNDED"

    return {
        "message": "Refund completed"
    }


# ----------------------------
# GET ESCROW
# ----------------------------

def get_escrow(order_id):

    return ESCROW.get(order_id)