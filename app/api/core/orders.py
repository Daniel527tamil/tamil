# orders.py
# Order + Escrow system for Farm AI marketplace
import database
import uuid
from datetime import datetime

ORDERS = []


# ----------------------------
# CREATE ORDER (ESCROW HOLD)
# ----------------------------
def create_order(buyer, farmer, product, quantity, price_per_unit):
    order_id = str(uuid.uuid4())
    total = quantity * price_per_unit

    order = {
        "order_id": order_id,
        "buyer": buyer,
        "farmer": farmer,
        "product": product,
        "quantity": quantity,
        "total_price": total,
        "status": "pending_payment",
        "escrow_status": "holding",
        "created_at": datetime.now().isoformat()
    }

    ORDERS.append(order)

    # 💾 SAVE TO DATABASE
    database.save_order(order)

    return {
        "message": "Order created + stored in database",
        "order": order
    }

    

    ORDERS.append(order)

    return {
        "message": "Order created. Payment required to activate escrow.",
        "order": order
    }


# ----------------------------
# CONFIRM PAYMENT (ESCROW ACTIVATED)
# ----------------------------

def confirm_payment(order_id):
    for order in ORDERS:
        if order["order_id"] == order_id:
            order["status"] = "paid"
            order["escrow_status"] = "locked"
            return {
                "message": "Payment confirmed. Funds held in escrow.",
                "order": order
            }

    return {"error": "Order not found"}


# ----------------------------
# MARK AS SHIPPED
# ----------------------------

def mark_shipped(order_id):
    for order in ORDERS:
        if order["order_id"] == order_id:
            order["status"] = "shipped"
            return {
                "message": "Order marked as shipped.",
                "order": order
            }

    return {"error": "Order not found"}


# ----------------------------
# CONFIRM DELIVERY (RELEASE ESCROW)
# ----------------------------

def confirm_delivery(order_id):
    for order in ORDERS:
        if order["order_id"] == order_id:
            order["status"] = "delivered"
            order["escrow_status"] = "released"

            return {
                "message": "Delivery confirmed. Funds released to farmer.",
                "order": order
            }

    return {"error": "Order not found"}


# ----------------------------
# GET ALL ORDERS
# ----------------------------

def get_orders():
    return ORDERS

if account_lock.is_locked(user_id):
    return {
        "status": "blocked",
        "message": "Account locked"
    }