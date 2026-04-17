# ----------------------------
# CORE IMPORTS
# ----------------------------

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

import threading
import time

# ----------------------------
# MODULE IMPORTS
# ----------------------------

import logistics
import subscriptions
import ai_brain
import billing_notifications
import fraud_ai
import mpesa_payout
import security_engine
import reputation
import compliance_export
import audit_chain
import blacklist
import mpesa_daraja
import market
import auth
import profit
import pest
import disease
import weather
import payments
import wallet
import risk_dashboard
import self_healing
import fraud_ai
import compliance
import account_lock
import chat # chat.py
import realtime_chat
import escrow_engine
import wallet_ledger
import db

db.init_db()
import monitoring_engine
monitoring_engine.start_monitoring()
from fastapi import WebSocket, WebSocketDisconnect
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
    


# ----------------------------
# FASTAPI INIT
# ----------------------------

app = FastAPI()

templates = Jinja2Templates(directory="templates")

# ----------------------------
# CORS
# ----------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------
# BILLING LOOP
# ----------------------------

def billing_loop():
    while True:
        billing_notifications.run_billing_check()
        time.sleep(86400)

threading.Thread(target=billing_loop, daemon=True).start()


# ----------------------------
# SECURITY LOOP
# ----------------------------

def security_loop():

    while True:

        for user_id in reputation.REPUTATION.keys():
            security_engine.evaluate_user_risk(user_id)

        time.sleep(60)

threading.Thread(target=security_loop, daemon=True).start()


# ----------------------------
# AI BRAIN
# ----------------------------

@app.get("/brain/analyze")
def brain_analyze(phone: str, crop: str, acreage: float, location: str):

    if not subscriptions.is_active(phone):

        return {
            "status": "blocked",
            "message": "Subscription required (72 KES/month)"
        }

    return ai_brain.analyze_farm(
        crop,
        acreage,
        location
    )


# ----------------------------
# AUTH SYSTEM
# ----------------------------

@app.post("/auth/register")
def register(data: dict):

    return auth.register_user(
        data["username"],
        data["password"],
        data["role"]
    )


@app.post("/auth/login")
def login(data: dict):

    return auth.login_user(
        data["username"],
        data["password"]
    )


# ----------------------------
# MARKETPLACE
# ----------------------------

class MarketListing(BaseModel):

    farmer: str
    product: str
    quantity: float
    price: float
    location: str


@app.post("/market/list")
def list_product(data: MarketListing):

    return market.list_produce(
        data.farmer,
        data.product,
        data.quantity,
        data.price,
        data.location
    )


@app.get("/market/all")
def all_listings():

    return market.get_listings()


@app.get("/market/search")
def search(q: str):

    return market.search_listings(q)


# ----------------------------
# DELIVERY SYSTEM
# ----------------------------

@app.post("/delivery/create")
def create_delivery(data: dict):

    return logistics.create_delivery(
        data["order_id"],
        data["driver"],
        data["pickup"],
        data["dropoff"],
        data.get("customer_phone")
    )


@app.get("/delivery/{delivery_id}")
def get_delivery(delivery_id: str):

    return logistics.get_delivery(delivery_id)


# ----------------------------
# PAYMENT SYSTEM
# ----------------------------

@app.post("/mpesa/pay")
def mpesa_pay(data: dict):

    return mpesa_daraja.stk_push(
        phone=data["phone"],
        amount=data["amount"],
        callback_url=data["callback_url"]
    )


@app.post("/withdraw/request")
def request_withdrawal(data: dict):

    return wallet.request_withdrawal(
        user_id=data["user_id"],
        amount=data["amount"],
        phone=data["phone"]
    )


@app.post("/withdraw/approve")
def approve_withdrawal(data: dict):

    return wallet.approve_withdrawal(
        data["id"]
    )


@app.post("/withdraw/pay")
def pay_withdrawal(data: dict):

    payout = wallet.complete_withdrawal(
        data["id"]
    )

    if payout:

        mpesa_payout.send_payout(
            payout["phone"],
            payout["amount"]
        )

    return payout


# ----------------------------
# FARM MODULES
# ----------------------------

class ProfitRequest(BaseModel):

    crop: str
    acreage: float
    yield_per_acre: float
    market_price: float


@app.post("/profit")
def get_profit(data: ProfitRequest):

    return profit.calculate_profit(
        data.crop,
        data.acreage,
        data.yield_per_acre,
        data.market_price
    )


class PestRequest(BaseModel):

    crop: str
    symptoms: list


@app.post("/pest")
def detect_pest(data: PestRequest):

    return pest.detect_pest(
        data.crop,
        data.symptoms
    )


class DiseaseRequest(BaseModel):

    crop: str
    symptoms: list


@app.post("/disease")
def detect_disease(data: DiseaseRequest):

    return disease.detect_crop_disease(
        data.crop,
        data.symptoms
    )


class WeatherRequest(BaseModel):

    location: str
    crop: str


@app.post("/weather")
def get_weather(data: WeatherRequest):

    w = weather.get_current_weather(
        data.location
    )

    return {
        "weather": w,
        "risk": weather.weather_risk_assessment(
            w,
            data.crop
        )
    }


# ----------------------------
# ADMIN DASHBOARDS
# ----------------------------

@app.get("/admin/blacklist")
def view_blacklist():

    return blacklist.get_blacklist()


@app.get("/admin/fraud")
def fraud_dashboard():

    return {
        "logs": fraud_ai.FRAUD_LOGS
    }


@app.get("/admin/locked")
def locked_accounts():

    return account_lock.get_locked_accounts()


@app.get("/admin/risk-dashboard")
def risk_dashboard_view():

    return risk_dashboard.generate_risk_report()


@app.get("/admin/compliance")
def compliance_dashboard():

    return {
        "total_logs": len(compliance.COMPLIANCE_LOGS),
        "logs": compliance.COMPLIANCE_LOGS[-100:]
    }


@app.get("/admin/blockchain")
def view_chain():

    return {
        "valid": audit_chain.verify_chain(),
        "chain": audit_chain.CHAIN
    }


@app.get("/admin/revenue")
def revenue_dashboard():

    return compliance_export.generate_report()


# ----------------------------
# HTML PAGES
# ----------------------------

@app.get("/logistics", response_class=HTMLResponse)
def logistics_page(request: Request):

    return templates.TemplateResponse(
        "logistics_dashboard.html",
        {"request": request}
    )


@app.get("/")
def home():

    return {
        "status": "Farm AI API Running",
        "modules": [
            "market",
            "payments",
            "logistics",
            "fraud",
            "compliance"
        ]
    }

@app.websocket("/ws/chat/{user_id}")
async def websocket_chat(websocket: WebSocket, user_id: str):

    await realtime_chat.connect(user_id, websocket)

    try:
        while True:

            data = await websocket.receive_json()

            sender = data["sender"]
            receiver = data["receiver"]
            message = data["message"]

            await realtime_chat.send_message(
                sender,
                receiver,
                message
            )

    except WebSocketDisconnect:

        realtime_chat.disconnect(user_id)


import cooperative


# ----------------------------
# CREATE COOP
# ----------------------------

@app.post("/coop/create")
def create_coop(data: dict):

    return cooperative.create_coop(
        data["name"],
        data["members"]
    )


# ----------------------------
# CONTRIBUTE
# ----------------------------

@app.post("/coop/contribute")
def contribute(data: dict):

    return cooperative.contribute(
        data["coop_id"],
        data["user_id"],
        data["amount"]
    )


# ----------------------------
# REQUEST LOAN
# ----------------------------

@app.post("/coop/loan/request")
def loan_request(data: dict):

    return cooperative.request_loan(
        data["coop_id"],
        data["user_id"],
        data["amount"]
    )


# ----------------------------
# APPROVE LOAN
# ----------------------------

@app.post("/coop/loan/approve")
def loan_approve(data: dict):

    return cooperative.approve_loan(
        data["loan_id"]
    )


# ----------------------------
# COOP DASHBOARD
# ----------------------------

@app.get("/coop/{coop_id}")
def coop_status(coop_id: str):

    return cooperative.get_coop(coop_id)

import coop_intelligence


@app.post("/coop/credit")
def credit(data: dict):

    return coop_intelligence.calculate_credit_score(
        data["user_id"],
        data["coop"]
    )


@app.post("/coop/loan/process")
def loan_process(data: dict):

    return coop_intelligence.process_loan(
        data["coop"],
        data["user_id"],
        data["amount"]
    )


@app.get("/coop/user/{user_id}")
def user_finance(user_id: str):

    return coop_intelligence.get_user_profile(user_id)

import wallet_ledger


# ----------------------------
# WALLET BALANCE
# ----------------------------

@app.get("/wallet/{user_id}")
def wallet_balance(user_id: str):

    return wallet_ledger.get_balance(user_id)


# ----------------------------
# CREDIT WALLET
# ----------------------------

@app.post("/wallet/credit")
def wallet_credit(data: dict):

    return wallet_ledger.credit(
        data["user_id"],
        data["amount"],
        data.get("reason", "deposit")
    )


# ----------------------------
# DEBIT WALLET
# ----------------------------

@app.post("/wallet/debit")
def wallet_debit(data: dict):

    return wallet_ledger.debit(
        data["user_id"],
        data["amount"],
        data.get("reason", "withdrawal")
    )


# ----------------------------
# TRANSFER
# ----------------------------

@app.post("/wallet/transfer")
def wallet_transfer(data: dict):

    return wallet_ledger.transfer(
        data["sender"],
        data["receiver"],
        data["amount"]
    )


# ----------------------------
# LEDGER HISTORY
# ----------------------------

@app.get("/wallet/ledger/{user_id}")
def wallet_ledger_view(user_id: str):

    return wallet_ledger.get_ledger(user_id)

@app.post("/order/pay")
def pay_order(data: dict):

    order_id = data["order_id"]
    amount = data["amount"]
    buyer = data["buyer"]

    return escrow_engine.hold_funds(
        order_id,
        buyer,
        amount
    )

@app.post("/order/complete")
def complete_order(data: dict):

    return escrow_engine.release_funds(
        data["order_id"],
        data["seller"],
        wallet_ledger
    )

@app.post("/order/refund")
def refund_order(data: dict):

    return escrow_engine.refund(
        data["order_id"],
        wallet_ledger
    )

risk = fraud_ai.enforce_risk(user_id, amount, "wallet_transfer")

if not risk["allowed"]:
    return risk

risk = fraud_ai.enforce_risk(
    user_id,
    amount,
    "withdrawal",
    metadata={"failed_attempts": 2}
)

risk = fraud_ai.enforce_risk(user_id, amount, "escrow")

if not risk["allowed"]:
    return {"error": "Blocked by fraud system"}

import admin_dashboard


@app.get("/admin/overview")
def overview():

    return admin_dashboard.system_overview()


@app.get("/admin/financial-flow")
def flow():

    return admin_dashboard.financial_flow()


@app.get("/admin/fraud-monitor")
def fraud_panel():

    return admin_dashboard.fraud_monitor()


@app.get("/admin/escrow")
def escrow_panel():

    return admin_dashboard.escrow_status()


@app.get("/admin/coops")
def coop_panel():

    return admin_dashboard.coop_status()

@app.get("/admin/alerts")
def get_alerts():

    return {
        "alerts": monitoring_engine.ALERTS[-100:]
    }
def check_healing():

    result = self_healing.auto_heal(
        system_state={
            "wallets": wallet_ledger.WALLETS,
            "escrow": escrow_engine.ESCROW,
            "coops": cooperative.COOPS
        },
        fraud_events=fraud_ai.FRAUD_LOGS
    )

    return result
def snapshot_loop():

    while True:

        system_state = {
            "wallets": wallet_ledger.WALLETS,
            "escrow": escrow_engine.ESCROW,
            "coops": cooperative.COOPS
        }

        self_healing.take_snapshot(system_state)

        time.sleep(30)

import threading

threading.Thread(target=snapshot_loop, daemon=True).start()

