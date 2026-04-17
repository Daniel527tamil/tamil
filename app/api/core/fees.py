import wallet

PLATFORM_FEE_RATE = 0.05  # 5% default


def calculate_fee(amount):
    fee = amount * PLATFORM_FEE_RATE
    net = amount - fee

    return {
        "gross_amount": amount,
        "platform_fee": fee,
        "net_to_seller": net
    }
TOTAL_REVENUE = 0


def add_revenue(amount):
    global TOTAL_REVENUE
    TOTAL_REVENUE += amount


def get_revenue():
    return TOTAL_REVENUE