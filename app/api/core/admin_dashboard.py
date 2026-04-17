# admin_dashboard.py

import fraud_ai
import wallet_ledger
import escrow_engine
import cooperative
import datetime


# ----------------------------
# SYSTEM OVERVIEW
# ----------------------------

def system_overview():

    return {
        "wallet_users": len(wallet_ledger.WALLETS),
        "total_transactions": len(wallet_ledger.LEDGER),
        "active_escrows": len(escrow_engine.ESCROW),
        "fraud_flags": len(fraud_ai.FRAUD_LOGS),
        "blocked_users": len(fraud_ai.BLOCKED_USERS),
        "cooperatives": len(cooperative.COOPS)
    }


# ----------------------------
# LIVE FINANCIAL FLOW
# ----------------------------

def financial_flow():

    recent_tx = wallet_ledger.LEDGER[-20:]

    return {
        "recent_transactions": recent_tx,
        "timestamp": datetime.datetime.now().isoformat()
    }


# ----------------------------
# FRAUD MONITORING PANEL
# ----------------------------

def fraud_monitor():

    high_risk = [
        f for f in fraud_ai.FRAUD_LOGS
        if f["status"] in ["BLOCK", "REVIEW"]
    ]

    return {
        "high_risk_events": high_risk[-50:],
        "total_flags": len(fraud_ai.FRAUD_LOGS)
    }


# ----------------------------
# ESCROW MONITOR
# ----------------------------

def escrow_status():

    return {
        "active": [
            e for e in escrow_engine.ESCROW.values()
            if e["status"] == "HELD"
        ],
        "released": [
            e for e in escrow_engine.ESCROW.values()
            if e["status"] == "RELEASED"
        ]
    }


# ----------------------------
# COOP MONITOR
# ----------------------------

def coop_status():

    return {
        "cooperatives": cooperative.COOPS,
        "total_balance": sum(c["balance"] for c in cooperative.COOPS.values())
    }