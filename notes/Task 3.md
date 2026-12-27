# Task 3 - Breakeven, maximum profit, and maximum loss

## What is being built

For one valid position, I need to compute:

- breakeven stock price
- max profit
- max loss

Report per-share and cash amounts. If a result is unbounded, say so clearly.

## Concepts necessary

### 1. Breakeven

Breakeven is the stock price at expiration where profit is zero,

- Call: breakeven = strike + premium
- Put: breakeven = strike - premium

Long and short use the same breakeven. They are opposite sides of the same trade. They buyer needs the stock to reach that price to recover the premium. The seller starts losing once the stock moves past that same price.

Example: long call, strike 100, premium 5.

Breakeven = 105.

- Stock finishes at 105 --> profit 0
- Stock finishes at 110 --> profit 5 per share
- Stock finishes at 102 --> still a loss, even though the call has payoff

### 2. Maximum profit and maximum loss

Assume the position is held to expiration. Ignore comissions.

| Position | Max profit | Max loss |
|---|---|---|
| Long call | unbounded | premium paid |
| Short call | premium received | unbounded |
| Long put | strike − premium | premium paid |
| Short put | premium received | strike − premium |

Why a long call's max profit is unbounded: the stock can keep rising, so payoff can keep rising.

Why a long put's max profit is limited: the stock can fall at minimum to 0, so the best put payoff is the strike.

Why a long option's max loss is the premium: the worst expiration payoff is 0, so you lose what you paid. 

Why a short call's max loss is unbounded: if the stock soars, you are obligated on a more and more expensive call.

### 3. Per share vs cash

Same rule as before:

cash = per-share amount * multiplier * quantity

Long 1 call, premium 5, multiplier 100 --> max loss cash = 500.

### 4. Unbounded

For this project, I'll use a clear label such as `"unlimited"` for unbounded max profit or max loss instead of inventing a fake large number.

## Worked examples

Long 1 call, K = 100, premium = 5, multiplier = 100.

- breakeven = 105
- max profit = unlimited
- max loss = 5 per share, cash = 500

Long 1 put, K = 100, premium = 4, multiplier = 100.

- breakeven = 96
- max profit = 96 per share, cash = 9600.
- max loss = 4 per share, cash = 400.

Short 1 call, K = 100, premium = 5, multiplier = 100

- breakeven = 105
- max profit = 5 per share, cash = 500
- max loss = unlimited

Short 1 put, K = 100, premium = 4, multiplier = 100

- breakeven = 96
- max profit = 4 per share, cash = 400
- Max loss = 96 per share, cash = 9600

