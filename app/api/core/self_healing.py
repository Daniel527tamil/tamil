# self_healing.py

import copy
import time
import fraud_ai

# ----------------------------
# SYSTEM SNAPSHOTS
# ----------------------------

SNAPSHOTS = []
QUARANTINE_LOG = []


# ----------------------------
# TAKE SNAPSHOT
# ----------------------------

def take_snapshot(state):

    snapshot = {
        "state": copy.deepcopy(state),
        "timestamp": time.time()
    }

    SNAPSHOTS.append(snapshot)

    # keep only last 20 snapshots
    if len(SNAPSHOTS) > 20:
        SNAPSHOTS.pop(0)

    return snapshot


# ----------------------------
# GET LAST SAFE STATE
# ----------------------------

def get_last_safe_state():

    if not SNAPSHOTS:
        return None

    return SNAPSHOTS[-1]["state"]


# ----------------------------
# QUARANTINE ACTION
# ----------------------------

def quarantine(action, reason):

    record = {
        "action": action,
        "reason": reason,
        "timestamp": time.time()
    }

    QUARANTINE_LOG.append(record)

    return record


# ----------------------------
# ROLLBACK ENGINE
# ----------------------------

def rollback(system_state):

    safe_state = get_last_safe_state()

    if not safe_state:
        return {"error": "No safe state available"}

    system_state.clear()
    system_state.update(copy.deepcopy(safe_state))

    return {
        "status": "ROLLBACK_COMPLETE",
        "restored_at": safe_state["timestamp"]
    }


# ----------------------------
# SELF-HEAL CHECK
# ----------------------------

def evaluate_system_health(fraud_events, threshold=5):

    recent_blocks = [
        f for f in fraud_events[-20:]
        if f["status"] == "BLOCK"
    ]

    if len(recent_blocks) >= threshold:

        return {
            "action": "ROLLBACK_TRIGGER",
            "reason": "Fraud spike detected"
        }

    return {
        "action": "NORMAL",
        "reason": "System stable"
    }


# ----------------------------
# AUTO RECOVERY DECISION
# ----------------------------

def auto_heal(system_state, fraud_events):

    health = evaluate_system_health(fraud_events)

    if health["action"] == "ROLLBACK_TRIGGER":

        quarantine("SYSTEM_ROLLBACK", health["reason"])

        return rollback(system_state)

    return {
        "status": "OK",
        "message": "No healing needed"
    }