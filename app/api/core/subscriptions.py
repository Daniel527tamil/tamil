from datetime import datetime, timedelta
from notifications import send_sms
import whatsapp

SUBSCRIPTIONS = {}


# ----------------------------
# CREATE / RENEW SUBSCRIPTION
# ----------------------------
def create_subscription(phone):
    now = datetime.now()

    if phone in SUBSCRIPTIONS and SUBSCRIPTIONS[phone]["status"] == "active":
        # extend subscription
        expiry = datetime.fromisoformat(SUBSCRIPTIONS[phone]["expiry_date"])
        expiry = expiry + timedelta(days=30)
    else:
        expiry = now + timedelta(days=30)

    SUBSCRIPTIONS[phone] = {
        "phone": phone,
        "amount": 72,
        "status": "active",
        "start_date": now.isoformat(),
        "expiry_date": expiry.isoformat(),
        "total_paid": SUBSCRIPTIONS.get(phone, {}).get("total_paid", 0) + 72
    }

    return SUBSCRIPTIONS[phone]


# ----------------------------
# CHECK STATUS
# ----------------------------
def check_status(phone):

    sub = SUBSCRIPTIONS.get(phone)

    if not sub:
        return {"active": False, "reason": "no_subscription"}

    expiry = datetime.fromisoformat(sub["expiry_date"])
    now = datetime.now()

    days_left = (expiry - now).days

    # expired
    if now > expiry:
        sub["status"] = "expired"
        return {
            "active": False,
            "reason": "expired",
            "days_left": days_left
        }

    return {
        "active": True,
        "days_left": days_left
    }

def is_premium(phone):
    sub = SUBSCRIPTIONS.get(phone)

    if not sub:
        return False

    if sub["status"] != "active":
        return False

    return True

def should_auto_release(phone):
    return subscriptions.is_premium(phone)

# ----------------------------
# GET ALL SUBSCRIPTIONS
# ----------------------------
def get_all():
    return SUBSCRIPTIONS