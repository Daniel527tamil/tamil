# payments.py
# Unified payment gateway for Farm AI system

import uuid
from datetime import datetime

# ----------------------------
# IN-MEMORY PAYMENT STORE (replace with DB later)
# ----------------------------

PAYMENTS = []


# ----------------------------
# INITIATE PAYMENT
# ----------------------------

def initiate_payment(method, amount, payer, reference="farm_ai"):
    payment_id = str(uuid.uuid4())

    payment = {
        "payment_id": payment_id,
        "method": method,
        "amount": amount,
        "payer": payer,
        "reference": reference,
        "status": "pending",
        "created_at": datetime.now().isoformat()
    }

    PAYMENTS.append(payment)

    # Route to provider simulation
    if method == "mpesa":
        return mpesa_simulation(payment)
    elif method == "card":
        return card_simulation(payment)
    elif method == "crypto":
        return crypto_simulation(payment)
    elif method == "bank":
        return bank_simulation(payment)

    return {"error": "Unsupported payment method"}


# ----------------------------
# M-PESA SIMULATION
# ----------------------------

def mpesa_simulation(payment):
    return {
        "message": "STK Push sent to phone (simulated)",
        "payment": payment,
        "instructions": "User confirms payment on phone"
    }


# ----------------------------
# CARD PAYMENT SIMULATION
# ----------------------------

def card_simulation(payment):
    return {
        "message": "Redirect to card gateway (Stripe/Flutterwave)",
        "payment": payment
    }


# ----------------------------
# CRYPTO PAYMENT SIMULATION
# ----------------------------

def crypto_simulation(payment):
    wallet_address = "0xFARM_AI_WALLET_001"

    return {
        "message": "Send crypto to wallet address",
        "wallet": wallet_address,
        "currency": "USDT / BTC",
        "payment": payment
    }


# ----------------------------
# BANK TRANSFER SIMULATION
# ----------------------------

def bank_simulation(payment):
    return {
        "message": "Send money to virtual bank account",
        "account_number": "FARM-001-XYZ",
        "bank": "Agriculture Trust Bank (Simulated)",
        "payment": payment
    }


# ----------------------------
# GET ALL PAYMENTS
# ----------------------------

def get_payments():
    return PAYMENTS