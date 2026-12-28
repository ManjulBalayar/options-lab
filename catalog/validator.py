from catalog.contracts import CONTRACTS

def valid_contract(contract):
    required_keys = ["id", "stock", "option", "strike", "expiration_date", "multiplier", "current_price"]
    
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
    if contract["current_price"] <= 0:
        raise ValueError("current price must be greater than 0")
    
    return True

def valid_position(position):
    required_keys = ["contract_id", "side", "quantity", "premium"]
    
    for key in required_keys:
        if key not in position:
            raise ValueError(f"missing key: {key}")
    
    ids = []
    
    for contract in CONTRACTS:
        ids.append(contract["id"])
    
    # check if position id exists in contract
    if position["contract_id"] not in ids:
        raise ValueError("ID doesn't exist")
    
    # check if the contract_id linked to id in CONTRACTS is a valid contract
    invalid_contracts = []
    
    for contract in CONTRACTS:
        try:
            valid_contract(contract)
        except ValueError as error:
            invalid_contracts.append(contract.get("id"))
    
    if position["contract_id"] in invalid_contracts:
        raise ValueError("Invalid contract, no position")
    if position["side"] not in ("long", "short"):
        raise ValueError("side must be long or short")
    if position["quantity"] <= 0:
        raise ValueError("quantity must be greater than 0")
    if position["premium"] < 0:
        raise ValueError("premium must be 0 or greater")
    
    return True



