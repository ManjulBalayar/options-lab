from contracts import CONTRACTS, POSITIONS

def valid_contract(contract):
    required_keys = ["id", "stock", "option", "strike", "expiration_date", "multiplier"]
    
    for key in required_keys:
        if key not in contract:
            raise ValueError(f"missing key: {key}")
        
    if contract["stock"] == "":
        raise ValueError("stock ticker cannot be empty")
    if contract["option"] not in ("call", "put"):
        raise ValueError("option must be call or put")
    if contract["strike"] <= 0:
        raise ValueError("strike must be greater than 0")
    if contract["multiplier"] <= 0:
        raise ValueError("multiplier must be greater than 0")
    
    return True

def valid_position(position):
    required_keys = ["contract_id", "side", "quantity", "premium"]
    
    for key in required_keys:
        if key not in position:
            raise ValueError(f"missing key: {key}")
    
    ids = []
    
    for contract in CONTRACTS:
        ids.append(contract["id"])
    
    if position["contract_id"] not in ids:
        raise ValueError("ID doesn't exist")
    if position["side"] not in ("long", "short"):
        raise ValueError("side must be long or short")
    if position["quantity"] <= 0:
        raise ValueError("quantity must be greater than 0")
    if position["premium"] <= 0:
        raise ValueError("premium must be greater than 0")

for contract in CONTRACTS:
    try:
        valid_contract(contract)
        print("Valid contract", contract["id"])
    except ValueError as error:
        print("Invalid contract", contract.get("id"), error)
        
for position in POSITIONS:
    try:
        valid_position(position)
        print("Valid position", position["contract_id"])
    except ValueError as error:
        print("Invalid position", position.get("contrac_id"), error)



