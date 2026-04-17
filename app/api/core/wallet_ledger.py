# wallet_ledger.py

from db import cursor, conn
from datetime import datetime


# ----------------------------
# ENSURE USER EXISTS
# ----------------------------

def ensure_user(user_id):

    cursor.execute("""
        INSERT INTO wallets (user_id, balance)
        VALUES (%s, 0)
        ON CONFLICT (user_id) DO NOTHING
    """, (user_id,))

    conn.commit()


# ----------------------------
# GET BALANCE
# ----------------------------

def get_balance(user_id):

    cursor.execute("""
        SELECT balance FROM wallets
        WHERE user_id = %s
    """, (user_id,))

    row = cursor.fetchone()

    return row[0] if row else 0


# ----------------------------
# UPDATE BALANCE (LOW LEVEL ONLY)
# ----------------------------

def update_balance(user_id, new_balance):

    cursor.execute("""
        UPDATE wallets
        SET balance = %s
        WHERE user_id = %s
    """, (new_balance, user_id))

    conn.commit()


# ----------------------------
# ADD TRANSACTION RECORD
# ----------------------------

def add_transaction(tx_id, user_id, tx_type, amount, meta=""):

    cursor.execute("""
        INSERT INTO transactions (id, user_id, type, amount, meta, timestamp)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        tx_id,
        user_id,
        tx_type,
        amount,
        meta,
        datetime.now()
    ))

    conn.commit()


# ----------------------------
# GET USER LEDGER HISTORY
# ----------------------------

def get_user_transactions(user_id, limit=50):

    cursor.execute("""
        SELECT * FROM transactions
        WHERE user_id = %s
        ORDER BY timestamp DESC
        LIMIT %s
    """, (user_id, limit))

    return cursor.fetchall()


# ----------------------------
# GET FULL SYSTEM LEDGER (ADMIN)
# ----------------------------

def get_all_transactions(limit=100):

    cursor.execute("""
        SELECT * FROM transactions
        ORDER BY timestamp DESC
        LIMIT %s
    """, (limit,))

    return cursor.fetchall()