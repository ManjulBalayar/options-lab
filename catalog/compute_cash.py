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
    
def compute_payoff(side, option, expiration_price, strike_price):
    if side == "long" and option == "call" and expiration_price > strike_price:
        payoff = expiration_price - strike_price
    elif side == "long" and option == "put" and expiration_price < strike_price:
        payoff = strike_price - expiration_price
    elif side == "short" and option == "call" and expiration_price > strike_price:
        payoff = -(expiration_price - strike_price)
    elif side == "short" and option == "put" and expiration_price < strike_price:
        payoff = -(strike_price - expiration_price)
    else:
        payoff = 0
        
    return payoff

def cash_amount(per_share, multiplier, quantity):
    return round(per_share * multiplier * quantity, 2)


def compute_profit(side, payoff, premium, multiplier, quantity):
    if side == "long":
        profit_per_share = payoff - premium
    elif side == "short":
        profit_per_share = premium + payoff
    else:
        raise ValueError("Error, must be long or short")

    cash_profit = cash_amount(profit_per_share, multiplier, quantity)
    return profit_per_share, cash_profit

