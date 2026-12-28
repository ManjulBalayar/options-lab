from catalog.moneyness import compute_extrinsic_value, compute_intrinsic_value, compute_moneyness
from catalog.compute_cash import cash_amount, cash_premium, compute_breakeven, compute_max_profit, compute_max_loss, compute_payoff, compute_profit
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


def main(expiration_price=100):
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
        
        # calculate breakeven & max PnL
        breakeven = compute_breakeven(
            contract["option"], 
            contract["strike"], 
            position["premium"]
        )
        
        max_profit_per_share, max_profit = compute_max_profit(
            position["side"],
            contract["option"],
            contract["strike"],
            position["premium"],
            contract["multiplier"],
            position["quantity"]
        )
        
        max_loss_per_share, max_loss = compute_max_loss(
            position["side"],
            contract["option"],
            contract["strike"],
            position["premium"],
            contract["multiplier"],
            position["quantity"]
        )
        
        # calculate moneyness, intrinsic value, and extrinsic value
        current_price = contract["current_price"]

        moneyness_val = compute_moneyness(
            contract["option"],
            current_price,
            contract["strike"]
        )

        intrinsic_value = compute_intrinsic_value(
            contract["option"],
            current_price,
            contract["strike"]
        )

        extrinsic_value = compute_extrinsic_value(
            position["premium"], 
            intrinsic_value
        )

        print(
            f"{position['contract_id']} {position['side']} {contract['option']} "
            f"S={current_price:.0f} K={contract['strike']:.0f} ST={expiration_price:.0f} qty={position['quantity']}: "
            f"{action} {cash:.2f}, payoff: {payoff:.2f}, profit/share: {profit_per_share:.2f}, "
            f"cash payoff: {cash_payoff:.2f}, cash profit: {cash_profit:.2f}, "
            f"breakeven: {breakeven}, max profit/share: {max_profit_per_share}, max profit: {max_profit}, "
            f"max loss/share: {max_loss_per_share}, max loss: {max_loss}, "
            f"moneyness: {moneyness_val}, intrinsic value: {intrinsic_value}, extrinsic value: {extrinsic_value:.2f}"
        )


if __name__ == "__main__":
    main()
