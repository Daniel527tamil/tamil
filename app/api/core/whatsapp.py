import requests

ACCESS_TOKEN = "YOUR_META_TOKEN"
PHONE_NUMBER_ID = "YOUR_PHONE_ID"


def send_whatsapp(phone, message):

    url = f"https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/messages"

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "messaging_product": "whatsapp",
        "to": phone,
        "type": "text",
        "text": {"body": message}
    }

    res = requests.post(url, json=payload, headers=headers)

    return res.json()