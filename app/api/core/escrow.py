ESCROWS = {}
import fees
import compliance
import audit_chain


# ----------------------------
# CREATE ESCROW
# ----------------------------
def create_escrow(order_id, amount, buyer, seller):

    breakdown = fees.calculate_fee(amount)

    ESCROWS[order_id] = {
        "order_id": order_id,
        "gross_amount": breakdown["gross_amount"],
        "platform_fee": breakdown["platform_fee"],
        "net_amount": breakdown["net_to_seller"],
        "buyer": buyer,
        "seller": seller,
        "status": "locked"
    }

    return ESCROWS[order_id]
    compliance.log_event(
    "ESCROW_CREATED",
    buyer,
    amount,
    {"order_id": order_id}
)


# ----------------------------
# RELEASE ESCROW
# ----------------------------
def release_escrow(order_id):
fees.add_revenue(platform_revenue)
wallet.add_income(platform_revenue)
    if order_id in ESCROWS:

        ESCROWS[order_id]["status"] = "released"

        # platform keeps fee (your revenue)
        platform_revenue = ESCROWS[order_id]["platform_fee"]

        return {
            "message": "Escrow released",
            "seller_paid": ESCROWS[order_id]["net_amount"],
            "platform_earned": platform_revenue,
            "data": ESCROWS[order_id]
        }

    compliance.log_event(
    "ESCROW_RELEASED",
    seller,
    amount,
    {"order_id": order_id}
)

audit_chain.add_block({
    "type": "ESCROW_CREATED",
    "order_id": order_id,
    "amount": amount,
    "buyer": buyer,
    "seller": seller
})