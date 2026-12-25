from catalog.compute_cash import cash_premium
from catalog.contracts import POSITIONS, CONTRACTS
from catalog.validator import valid_contract, valid_position

def match_pair(contracts, positions):
    matched_pairs = []
    
    for contract in contracts:
        for position in positions:
            if contract["id"] == position["contract_id"]:
                matched_pairs.append({
                    "contract": contract,
                    "position": position
                })
    
    return matched_pairs

def main():
    
    # check if it's a valid position and contract, if yes, compute cash premium
    
    valid_pos = []
    valid_con = []
    
    for contract in CONTRACTS:
        try:
            valid_contract(contract)
            valid_con.append(contract)
        except ValueError as error:
            print("Invalid contract", contract.get("id"), error)

    for position in POSITIONS:
        try:
            valid_position(position)
            valid_pos.append(position)
        except ValueError as error:
            print("Invalid position", position.get("contract_id"), error)

    matched_pairs = match_pair(valid_con, valid_pos)

    for pair in matched_pairs:
        contract = pair["contract"]
        position = pair["position"]
        cash, action = cash_premium(contract, position)
        print(f"{position['contract_id']}: {action} {cash:.2f}") 
            
            

if __name__ == "__main__":
    main()