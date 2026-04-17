# monitoring_engine.py

import time
import threading
import fraud_ai
import wallet_ledger
import escrow_engine

ALERTS = []


# ----------------------------
# ALERT SYSTEM
# ----------------------------

def alert(event_type, data, severity="LOW"):

    alert_event = {
        "type": event_type,
        "severity": severity,
        "data": data,
        "timestamp": time.time()
    }

    ALERTS.append(alert_event)

    return alert_event


# ----------------------------
# TRANSACTION MONITOR
# ----------------------------

def monitor_wallet_transactions():

    last_checked = 0

    while True:

        new_tx = wallet_ledger.LEDGER[last_checked:]

        for tx in new_tx:

            risk = fraud_ai.assess_risk(
                tx["user_id"],
                tx["amount"],
                "wallet_transfer"
            )

            if risk["status"] in ["REVIEW", "BLOCK"]:

                alert(
                    "WALLET_RISK",
                    {"tx": tx, "risk": risk},
                    severity=risk["status"]
                )

        last_checked = len(wallet_ledger.LEDGER)

        time.sleep(5)


# ----------------------------
# ESCROW MONITOR
# ----------------------------

def monitor_escrow():

    while True:

        for e in escrow_engine.ESCROW.values():

            if e["status"] == "HELD":

                if e["amount"] > 100000:

                    alert(
                        "HIGH_VALUE_ESCROW",
                        e,
                        severity="MEDIUM"
                    )

        time.sleep(10)


# ----------------------------
# FRAUD SPIKE DETECTION
# ----------------------------

def detect_fraud_spikes():

    while True:

        recent = fraud_ai.FRAUD_LOGS[-20:]

        block_count = len([
            r for r in recent
            if r["status"] == "BLOCK"
        ])

        if block_count > 5:

            alert(
                "FRAUD_SPIKE",
                {"blocked_events": block_count},
                severity="CRITICAL"
            )

        time.sleep(15)


# ----------------------------
# START MONITORING SYSTEM
# ----------------------------

def start_monitoring():

    threading.Thread(target=monitor_wallet_transactions, daemon=True).start()
    threading.Thread(target=monitor_escrow, daemon=True).start()
    threading.Thread(target=detect_fraud_spikes, daemon=True).start()