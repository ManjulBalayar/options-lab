def cash_premium(contract, position):
    side = position["side"]
    quantity = position["quantity"]
    premium = position["premium"]
    multiplier = contract["multiplier"]
    
    cash = round(premium * multiplier * quantity, 2)

    if side == "long":
        return (cash, "pay")
    elif side == "short":
        return (cash, "receive")
    else:
        raise ValueError("Error, must be long or short")