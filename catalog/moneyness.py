def compute_moneyness(option, current_price, strike_price):
    if option == "call": 
        if current_price > strike_price:
            moneyness = "ITM"
        elif current_price == strike_price:
            moneyness = "ATM"
        elif current_price < strike_price:
            moneyness = "OTM"
        else:
            raise ValueError("Error, invalid current or strike price")
    elif option == "put":
        if current_price < strike_price:
            moneyness = "ITM"
        elif current_price == strike_price:
            moneyness = "ATM"
        elif current_price > strike_price:
            moneyness = "OTM"
        else:
            raise ValueError("Error, invalid current or strike price")
    else:
        raise ValueError("Error, invalid current or strike price")
    return moneyness

def compute_intrinsic_value(option, current_price, strike_price):
    if option == "call" and current_price > strike_price:
        intrinstic_value = current_price - strike_price
    elif option == "put" and current_price < strike_price:
        intrinstic_value = strike_price - current_price
    else:
        return 0
    return intrinstic_value

def compute_extrinsic_value(premium, intrinsic_value):
    return premium - intrinsic_value

