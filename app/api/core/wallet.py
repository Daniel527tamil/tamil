import uuid
import db
import fraud_ai


# ----------------------------
# INIT USER WALLET
# ----------------------------

def init_user(user_id):

    db.cursor.execute("""
        INSERT INTO wallets (user_id, balance)
        VALUES (%s, 0)
        ON CONFLICT (user_id) DO NOTHING
    """, (user_id,))

    db.conn.commit()


# ----------------------------
# GET BALANCE
# ----------------------------

def get_balance(user_id):

    init_user(user_id)

    db.cursor.execute("""
        SELECT balance FROM wallets
        WHERE user_id = %s
    """, (user_id,))

    row = db.cursor.fetchone()

    return {
        "user_id": user_id,
        "balance": float(row[0]) if row else 0
    }


# ----------------------------
# INTERNAL: LOG TRANSACTION
# ----------------------------

def log_tx(user_id, tx_type, amount, meta=None):

    db.cursor.execute("""
        INSERT INTO transactions (id, user_id, type, amount, meta)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        str(uuid.uuid4()),
        user_id,
        tx_type,
        amount,
        meta or {}
    ))


# ----------------------------
# DEPOSIT
# ----------------------------

def deposit(user_id, amount):

    init_user(user_id)

    risk = fraud_ai.assess_risk(user_id, amount, "deposit")

    if risk["status"] == "BLOCK":
        return {
            "status": "blocked",
            "reason": risk
        }

    db.cursor.execute("""
        UPDATE wallets
        SET balance = balance + %s
        WHERE user_id = %s
    """, (amount, user_id))

    log_tx(user_id, "DEPOSIT", amount)

    db.conn.commit()

    return get_balance(user_id)


# ----------------------------
# WITHDRAW
# ----------------------------

def withdraw(user_id, amount):

    init_user(user_id)

    db.cursor.execute("""
        SELECT balance FROM wallets
        WHERE user_id = %s
    """, (user_id,))

    balance = float(db.cursor.fetchone()[0])

    if balance < amount:
        return {"status": "error", "message": "Insufficient funds"}

    risk = fraud_ai.assess_risk(user_id, amount, "withdrawal")

    if risk["status"] == "BLOCK":
        return {
            "status": "blocked",
            "reason": risk
        }

    db.cursor.execute("""
        UPDATE wallets
        SET balance = balance - %s
        WHERE user_id = %s
    """, (amount, user_id))

    log_tx(user_id, "WITHDRAW", amount)

    db.conn.commit()

    return get_balance(user_id)


# ----------------------------
# TRANSFER
# ----------------------------

def transfer(sender, receiver, amount):

    init_user(sender)
    init_user(receiver)

    db.cursor.execute("""
        SELECT balance FROM wallets
        WHERE user_id = %s
    """, (sender,))

    sender_balance = float(db.cursor.fetchone()[0])

    if sender_balance < amount:
        return {"status": "error", "message": "Insufficient funds"}

    risk = fraud_ai.assess_risk(sender, amount, "transfer")

    if risk["status"] == "BLOCK":
        return {
            "status": "blocked",
            "reason": risk
        }

    db.cursor.execute("""
        UPDATE wallets
        SET balance = balance - %s
        WHERE user_id = %s
    """, (amount, sender))

    db.cursor.execute("""
        UPDATE wallets
        SET balance = balance + %s
        WHERE user_id = %s
    """, (amount, receiver))

    log_tx(sender, "TRANSFER_OUT", amount)
    log_tx(receiver, "TRANSFER_IN", amount)

    db.conn.commit()

    return {
        "status": "success",
        "from": sender,
        "to": receiver,
        "amount": amount
    }