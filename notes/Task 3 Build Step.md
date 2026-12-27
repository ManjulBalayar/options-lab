# Task 3: Breakeven, max profit, max loss

For a valid position, need to compute:

- breakeven
- max profit per share and cash
- max loss per share and cash

### Rules

- Call breakeven = strike + premium
- Put breakeven = strike - premium
- Long call: max profit unlimited, max loss = premium
- Short call: max profit = premium, max loss = unlimited
- Long put: max profit = strike - premium, max loss = premium
- Short put: max profit = premium, max loss = strike - premium

Cash = per-share amount * multiplier * quantity

Use `"unlimited"` for unbounded results.