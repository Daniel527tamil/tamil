# realtime_chat.py

from fastapi import WebSocket
from typing import Dict, List

# active connections per user
active_connections: Dict[str, WebSocket] = {}

# message history (optional persistence)
messages: List[dict] = []


# ----------------------------
# CONNECT USER
# ----------------------------

async def connect(user_id: str, websocket: WebSocket):
    await websocket.accept()
    active_connections[user_id] = websocket


# ----------------------------
# DISCONNECT USER
# ----------------------------

def disconnect(user_id: str):
    if user_id in active_connections:
        del active_connections[user_id]


# ----------------------------
# SEND MESSAGE
# ----------------------------

async def send_message(sender: str, receiver: str, message: str):

    msg = {
        "sender": sender,
        "receiver": receiver,
        "message": message
    }

    messages.append(msg)

    # send to receiver if online
    if receiver in active_connections:
        await active_connections[receiver].send_json(msg)

    # send back to sender (confirmation)
    if sender in active_connections:
        await active_connections[sender].send_json({
            **msg,
            "status": "sent"
        })