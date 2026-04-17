# chat.py
# Buyer ↔ Farmer messaging system

import uuid
from datetime import datetime

# ----------------------------
# MESSAGE STORAGE
# ----------------------------

MESSAGES = []


# ----------------------------
# SEND MESSAGE
# ----------------------------

def send_message(sender, receiver, message):

    msg_id = str(uuid.uuid4())

    msg = {
        "id": msg_id,
        "sender": sender,
        "receiver": receiver,
        "message": message,
        "timestamp": datetime.now().isoformat(),
        "status": "sent"
    }

    MESSAGES.append(msg)

    return {
        "status": "success",
        "message": "Message sent",
        "data": msg
    }


# ----------------------------
# GET USER MESSAGES
# ----------------------------

def get_messages(user_id):

    user_msgs = [
        m for m in MESSAGES
        if m["sender"] == user_id
        or m["receiver"] == user_id
    ]

    return {
        "user": user_id,
        "messages": user_msgs
    }


# ----------------------------
# GET CONVERSATION
# ----------------------------

def get_conversation(user1, user2):

    convo = [

        m for m in MESSAGES

        if (
            (m["sender"] == user1 and m["receiver"] == user2)
            or
            (m["sender"] == user2 and m["receiver"] == user1)
        )

    ]

    convo.sort(
        key=lambda x: x["timestamp"]
    )

    return {
        "conversation": convo
    }


# ----------------------------
# MARK MESSAGE READ
# ----------------------------

def mark_read(msg_id):

    for m in MESSAGES:

        if m["id"] == msg_id:

            m["status"] = "read"

            return {
                "status": "updated",
                "message": m
            }

    return {
        "error": "Message not found"
    }