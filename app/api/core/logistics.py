import uuid
from datetime import datetime
import random
import escrow
import subscriptions
import froud_ai
import blacklist
import reputation
import blacklist
import account_lock
import security_engine

DELIVERIES = []


# ----------------------------
# FAKE GPS GENERATOR (NYERI/NBO RANGE)
# ----------------------------
def generate_fake_coords():
    return {
        "lat": -1.286389 + random.uniform(-0.08, 0.08),
        "lng": 36.817223 + random.uniform(-0.08, 0.08)
    }


# ----------------------------
# CREATE DELIVERY
# ----------------------------
def create_delivery(order_id, driver, pickup, dropoff, customer_phone=None):

    delivery_id = str(uuid.uuid4())

    delivery = {
        "delivery_id": delivery_id,
        "order_id": order_id,
        "driver": driver,
        "pickup": pickup,
        "dropoff": dropoff,
        "customer_phone": customer_phone,
        "status": "assigned",
        "location": generate_fake_coords(),
        "created_at": datetime.now().isoformat()
    }

    DELIVERIES.append(delivery)

    return {
        "message": "Delivery created",
        "delivery": delivery
    }


# ----------------------------
# UPDATE DELIVERY STATUS
# ----------------------------
if status == "delivered":

    order_id = d["order_id"]
    if status == "delivered":

    order_id = d["order_id"]
    user_id = d.get("customer_phone")

    # ----------------------------
    # REWARD GOOD USERS
    # ----------------------------
    reputation.reward_success(user_id)


    # fake placeholders (replace with DB later)
    order = {"amount": 5000}
    subscription = subscriptions.SUBSCRIPTIONS.get(d.get("customer_phone"))

    fraud_result = fraud_ai.analyze_transaction(order, d, subscription)

    d["fraud_check"] = fraud_result

    # BLOCK HIGH RISK
    if fraud_result["risk_level"] == "HIGH":
        return {
            "status": "blocked",
            "message": "Fraud detected - escrow frozen",
            "fraud": fraud_result
        }
if fraud_result["risk_level"] == "HIGH":

    reputation.punish_failure(user_id, reason="fraud")
    # SAFE → proceed to escrow release
    escrow.release_escrow(order_id)

# ----------------------------
# GET ALL DELIVERIES
# ----------------------------
def get_deliveries():
    return DELIVERIES

def create_delivery(order_id, driver, pickup, dropoff, customer_phone=None):

    # ----------------------------
    # BLOCK BLACKLISTED USERS
    # ----------------------------
    if blacklist.is_banned(customer_phone):
        return {
            "status": "blocked",
            "message": "User is blacklisted and cannot create deliveries"
        }

    ...

if blacklist.is_banned(user_id):
    return {
        "status": "blocked",
        "message": "Account suspended due to fraud risk"
    }

# ----------------------------
# GET SINGLE DELIVERY
# ----------------------------
def get_delivery(delivery_id):

    for d in DELIVERIES:
        if d["delivery_id"] == delivery_id:
            return d

    return None

if account_lock.is_locked(user_phone):
    return {
        "status": "blocked",
        "message": "Account locked due to suspicious activity"
    }