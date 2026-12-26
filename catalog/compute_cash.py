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
    if side == "long" and option == "call":
        payoff = expiration_price - strike_price
    elif side == "long" and option == "put":
        payoff = strike_price - expiration_price
    elif side == "short" and option == "call":
        payoff = -(expiration_price - strike_price)
    elif side == "short" and option == "put":
        payoff = -(strike_price - expiration_price)
    else:
        payoff = 0
    return payoff

def compute_profit(side, payoff, premium, multiplier):
    if side == "long":
        profit_per_share = payoff - premium
        cash_profit = profit_per_share * multiplier
    elif side == "short":
        profit_per_share = premium + payoff
        cash_profit = profit_per_share * multiplier
    return profit_per_share, cash_profit

print("LONG CALL EXAMPLE: ")
payoff = compute_payoff("long", "call", 110, 100)
print(payoff)

profit_per_share, cash_profit = compute_profit("long", payoff, 5, 100)
print(profit_per_share)
print(cash_profit)

print("SHORT PUT EXAMPLE: ")
payoff = compute_payoff("short", "put", 90, 100)
print(payoff)

profit_per_share, cash_profit = compute_profit("short", payoff, 4, 100)
print(profit_per_share)
print(cash_profit)