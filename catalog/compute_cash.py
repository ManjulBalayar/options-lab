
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
        raise ValueError("Error, must be long or short position.")

    cash_profit = cash_amount(profit_per_share, multiplier, quantity)
    return profit_per_share, cash_profit

def compute_breakeven(option, strike, premium):
    if option == "call":
        breakeven = strike + premium
    elif option == "put":
        breakeven = strike - premium
    else:
        raise ValueError("Error, must be call or put option.")
    return breakeven

def compute_max_profit(side, option, strike, premium, multiplier, quantity):
    if side == "long" and option == "call":
        profit_per_share = "unlimited"
        max_profit = "unlimited"
    elif side == "short" and option == "call":
        profit_per_share = premium
        max_profit = cash_amount(premium, multiplier, quantity)
    elif side == "long" and option == "put":
        profit_per_share = strike - premium
        max_profit = cash_amount(profit_per_share, multiplier, quantity)
    elif side == "short" and option == "put":
        profit_per_share = premium
        max_profit = cash_amount(premium, multiplier, quantity)
    else:
        raise ValueError("side must be long or short and option must be call or put")
    return profit_per_share, max_profit

def compute_max_loss(side, option, strike, premium, multiplier, quantity):
    if side == "long" and option == "call":
        loss_per_share = premium
        max_loss = cash_amount(premium, multiplier, quantity)
    elif side == "short" and option == "call":
        loss_per_share = "unlimited"
        max_loss = "unlimited"
    elif side == "long" and option == "put":
        loss_per_share = premium
        max_loss = cash_amount(premium, multiplier, quantity)
    elif side == "short" and option == "put":
        loss_per_share = strike - premium
        max_loss = cash_amount(loss_per_share, multiplier, quantity)
    else:
        raise ValueError("side must be long or short and option must be call or put")
    return loss_per_share, max_loss

