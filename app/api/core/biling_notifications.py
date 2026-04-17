from subscriptions import SUBSCRIPTIONS
from notifications import send_sms
import whatsapp
from datetime import datetime


# ----------------------------
# SCAN ALL USERS
# ----------------------------
def run_billing_check():

    now = datetime.now()

    for phone, sub in SUBSCRIPTIONS.items():

        expiry = datetime.fromisoformat(sub["expiry_date"])
        days_left = (expiry - now).days

        # ----------------------------
        # 3 DAY WARNING
        # ----------------------------
        if days_left == 3:

            msg = f"""
⚠ Farm AI Subscription Reminder
Your access expires in 3 days.
Renew with 72 KES to continue AI + Market access.
"""

            send_sms(phone, msg)
            whatsapp.send_whatsapp(phone, msg)


        # ----------------------------
        # EXPIRED WARNING
        # ----------------------------
        if days_left < 0:

            msg = f"""
❌ Access Expired
Renew your Farm AI subscription (72 KES/month)
to restore AI + Market access.
"""

            send_sms(phone, msg)
            whatsapp.send_whatsapp(phone, msg)