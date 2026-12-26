from catalog.compute_cash import cash_amount, cash_premium, compute_payoff, compute_profit
from catalog.contracts import POSITIONS, CONTRACTS
from catalog.validator import valid_contract, valid_position

CHECKS = [
    {"side": "long", "option": "call", "strike": 100, "premium": 5, "expiration_price": 110, "quantity": 1},
    {"side": "long", "option": "call", "strike": 100, "premium": 5, "expiration_price": 90, "quantity": 1},
    {"side": "long", "option": "call", "strike": 100, "premium": 5, "expiration_price": 100, "quantity": 1},
    {"side": "short", "option": "call", "strike": 100, "premium": 5, "expiration_price": 110, "quantity": 1},
    {"side": "long", "option": "put", "strike": 100, "premium": 4, "expiration_price": 90, "quantity": 1},
    {"side": "short", "option": "put", "strike": 100, "premium": 4, "expiration_price": 90, "quantity": 1},
    {"side": "long", "option": "call", "strike": 100, "premium": 5, "expiration_price": 110, "quantity": 3},
]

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

def print_result(side, option, strike, expiration_price, quantity, payoff, profit_per_share, cash_payoff, cash_profit):
    print(
        f"{side} {option} K={strike:.0f} ST={expiration_price:.0f} qty={quantity}: "
        f"payoff {payoff:.2f}, profit/share {profit_per_share:.2f}, "
        f"cash payoff {cash_payoff:.2f}, cash profit {cash_profit:.2f}"
    )


def main(expiration_price=100, multiplier=100):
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

    print("Checklist:")
    for check in CHECKS:
        payoff = compute_payoff(check["side"], check["option"], check["expiration_price"], check["strike"])
        profit_per_share, cash_profit = compute_profit(
            check["side"], payoff, check["premium"], multiplier, check["quantity"]
        )
        cash_payoff = cash_amount(payoff, multiplier, check["quantity"])
        print_result(
            check["side"],
            check["option"],
            check["strike"],
            check["expiration_price"],
            check["quantity"],
            payoff,
            profit_per_share,
            cash_payoff,
            cash_profit,
        )

    print("Catalog:")
    matched_pairs = match_pair(valid_con, valid_pos)

    for pair in matched_pairs:
        contract = pair["contract"]
        position = pair["position"]

        cash, action = cash_premium(contract, position)
        print(f"{position['contract_id']}: {action} {cash:.2f}")

        payoff = compute_payoff(
            position["side"], contract["option"], expiration_price, contract["strike"]
        )
        profit_per_share, cash_profit = compute_profit(
            position["side"],
            payoff,
            position["premium"],
            contract["multiplier"],
            position["quantity"],
        )
        cash_payoff = cash_amount(payoff, contract["multiplier"], position["quantity"])
        print_result(
            position["side"],
            contract["option"],
            contract["strike"],
            expiration_price,
            position["quantity"],
            payoff,
            profit_per_share,
            cash_payoff,
            cash_profit,
        )

if __name__ == "__main__":
    main()