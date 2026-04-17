import africastalking

USERNAME = "sandbox"
API_KEY = "YOUR_API_KEY"

africastalking.initialize(USERNAME, API_KEY)

sms = africastalking.SMS


# ----------------------------
# SEND SMS
# ----------------------------

def send_sms(phone, message):
    try:
        response = sms.send(message, [phone])
        return {"status": "sent", "response": response}
    except Exception as e:
        return {"status": "error", "message": str(e)}