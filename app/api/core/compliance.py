from datetime import datetime

COMPLIANCE_LOGS = []


# ----------------------------
# LOG EVERY FINANCIAL EVENT
# ----------------------------
def log_event(event_type, user_id, amount=0, metadata=None):

    entry = {
        "timestamp": datetime.now().isoformat(),
        "event_type": event_type,   # payment, withdrawal, escrow, refund
        "user_id": user_id,
        "amount": amount,
        "metadata": metadata or {}
    }

    COMPLIANCE_LOGS.append(entry)

    return entry


# ----------------------------
# FLAG SUSPICIOUS ACTIVITY
# ----------------------------
def flag_event(user_id, reason, severity="MEDIUM"):

    entry = {
        "timestamp": datetime.now().isoformat(),
        "user_id": user_id,
        "flag": True,
        "reason": reason,
        "severity": severity
    }

    COMPLIANCE_LOGS.append(entry)

    return entry


# ----------------------------
# GET AUDIT TRAIL FOR USER
# ----------------------------
def get_user_audit(user_id):

    return [
        log for log in COMPLIANCE_LOGS
        if log.get("user_id") == user_id
    ]