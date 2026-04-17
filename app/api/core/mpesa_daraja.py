import requests
import 
import suscriptions
import mpesa_daraja

from datetime import datetime

CONSUMER_KEY = "YOUR_CONSUMER_KEY"
CONSUMER_SECRET = "YOUR_CONSUMER_SECRET"
PASSKEY = "YOUR_PASSKEY"
BUSINESS_SHORTCODE = "174379"  # Sandbox default

BASE_URL = "https://sandbox.safaricom.co.ke"


# ----------------------------
# GET ACCESS TOKEN
# ----------------------------

def get_access_token():
    url = f"{BASE_URL}/oauth/v1/generate?grant_type=client_credentials"

    response = requests.get(url, auth=(CONSUMER_KEY, CONSUMER_SECRET))
    data = response.json()

    return data["access_token"]


# ----------------------------
# GENERATE STK PUSH
# ----------------------------

def stk_push(phone, amount, callback_url):
    access_token = get_access_token()

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

    password = base64.b64encode(
        (BUSINESS_SHORTCODE + PASSKEY + timestamp).encode()
    ).decode()

    payload = {
        "BusinessShortCode": BUSINESS_SHORTCODE,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": amount,
        "PartyA": phone,
        "PartyB": BUSINESS_SHORTCODE,
        "PhoneNumber": phone,
        "CallBackURL": callback_url,
        "AccountReference": "FARM_AI",
        "TransactionDesc": "Farm payment"
    }

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    url = f"{BASE_URL}/mpesa/stkpush/v1/processrequest"

    response = requests.post(url, json=payload, headers=headers)

    return response.json()

@app.post("/subscribe/pay")
def subscribe(data: dict):

    phone = data["phone"]

    response = mpesa_daraja.stk_push(
        phone=phone,
        amount=72,
        callback_url="https://your-domain.com/subscription/callback"
    )

    return response

@app.post("/subscription/callback")
async def subscription_callback(request: Request):

    data = await request.json()

    try:
        result = data["Body"]["stkCallback"]

        if result["ResultCode"] == 0:

            metadata = result["CallbackMetadata"]["Item"]

            phone = None

            for item in metadata:
                if item["Name"] == "PhoneNumber":
                    phone = str(item["Value"])

            if phone:
                sub = subscriptions.create_subscription(phone)

                return {
                    "status": "success",
                    "message": "Subscription activated",
                    "subscription": sub
                }

    except:
        pass

    return {"status": "failed"}