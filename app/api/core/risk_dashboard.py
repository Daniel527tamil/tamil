import subscriptions
import wallet
import fraud_ai
import withdrawal_fraud
import blacklist
import reputation


# ----------------------------
# FINANCIAL RISK ENGINE
# ----------------------------
def generate_risk_report():

    subs = subscriptions.get_all()
    wallets = wallet.WALLET
    fraud_logs = fraud_ai.FRAUD_LOGS
    withdrawal_logs = withdrawal_fraud.WITHDRAWAL_LOGS
    banned = blacklist.get_blacklist()

    total_users = len(subs)

    active_subs = sum(1 for s in subs.values() if s["status"] == "active")

    total_revenue = wallets["platform_balance"]

    high_fraud_cases = len([f for f in fraud_logs if f["risk_level"] == "HIGH"])

    high_withdrawal_risk = len([w for w in withdrawal_logs if w["risk_level"] == "HIGH"])

    banned_users = len(banned)

    # ----------------------------
    # SIMPLE RISK INDEX MODEL
    # ----------------------------
    risk_index = (
        high_fraud_cases * 2 +
        high_withdrawal_risk * 2 +
        banned_users * 3
    )

    if risk_index < 10:
        risk_level = "LOW"
    elif risk_index < 30:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    return {
        "users": {
            "total": total_users,
            "active_subscriptions": active_subs
        },
        "finance": {
            "platform_revenue": total_revenue
        },
        "risk": {
            "risk_index": risk_index,
            "risk_level": risk_level,
            "fraud_cases": high_fraud_cases,
            "withdrawal_risks": high_withdrawal_risk,
            "banned_users": banned_users
        }
    }