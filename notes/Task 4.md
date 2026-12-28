# Moneyness, Intrinsic Value, and Extrinsic Value

## What is being built

For a valid contract, given the current stock price \(S\) and the current premium, compute:

- moneyness: ITM, ATM, or OTM
- intrinsic value
- extrinsic value

## Concepts necessary

### 1. Current price vs Expiration price

- \(S_T\) is the stock price at expiration. I used that for payoff and profit. 
- \(S\) is the stock price now. We use that for moneyness and intrinsic value.

### 2. Moneyness

Moneyness compares today's stock price with the strike.

**Call**

- ITM: \(S\) > \(K\)
- ATM: \(S\) = \(K\)
- OTM: \(S\) < \(K\)

**Put**

- ITM: \(S\) < \(K\)
- ATM: \(S\) = \(K\)
- OTM: \(S\) > \(K\)

ITM means "in the money": exercising right now would have value.
OTM means "out of the money": exercising right now would be worth 0.
ATM means "at the money": stock price equals strike. 

For this project, I'll treat ATM as exactly equal to the strike. With real market prices, we can use a nearest-strike rule.

### 3. Intrinsic value

Intrinsic value is the amount the option would be worth if it expired right now.

- Call intrinsic = \(S\) - \(K\) if \(S\) > \(K\), otherwise 0
- Put intrinsic = \(K\) - \(S\) if \(S\) < \(K\), otherwise 0

Intrinsic value cannot be negative. An OTM option has intrinsic value 0.

This looks ike **payoff**, but payoff uses \(S_T\) while intrinsic value uses today's \(S\).

### 4. Extrinsic value

The premium is usually larger than intrinsic value. The leftover is extrinsic value, also called time value.

`extrinsic = premium - intrinsic`

Example: \(S\) = 190, call strike 200, premium 4.20

- OTM
- Intrinsic value: 0
- Extrinsic value: 4.20

Example: \(S\) = 210, call strike 200, premium 14.50

- ITM
- Intrinsic value: 10
- Extrinsic value: 4.50

### 5. Why this matters

Intrinsic value is the "already useful" part of the premium. Extrinsic value is what you pay for remaining time and uncertainty. At expiration, extrinsic value goes to 0, and the option is worth only intrinsic vlaue. That is why payoff at expiration equals intrinsic value at \(S_T\).

## Importance of these three ideas

Payoff, breakeven, max profit, and max loss answer: **if I hold to expiration, what can happen?**

Moneyness, intrinsic value, and extrinsic value: **what am I looking at right now, and what am I paying for?**

### Moneyness is a quick status label

Before a trader computes a full P&L, they ask: is this option currently in, at, or out of money?

That label helps with decisions such as:

- Cost vs probability: OTM options are cheaper, but more likely to expire wirthless. ITM options cost more, but already have exercise value.
- Exercise and assignment: ITM options are the ones that can be exercised. OTM options usually expire unused.
- Reading a chain: An option chain is a list of strikes. Moneyness tells you which strikes are below, near, or above the stock.

Example: stock at 100. A 90 call is ITM. A 110 call is OTM. Those are different trades, even if both are "calls". 

### Intrinsic value is the already-useful part of the price

Intrinsiv value is what the option would be worth if expiration were today.

A trader uses it as a floor-like check:

- If a call is 10 points ITM, its premium should usually be at least about 10.
- If that call is quoted at 8, the quote is suspicious: stale, bad, or not a real tradable price.

So intrinsic value helps you judge whether a quoted premium even makes sense.

### Extrinsic value is what you pay for time and possibility

This is the key trading idea.

When you buy an option, you usually pay more than intrinsic value. That extra amount is the price of:

- time remaining
- the chance the stock moves in your favor

When you sell an option, you often collect that extrinsic value and hope it shrinks as expiration approaches.

Two contracts can have the same intrinsic value and very different premiums:

- Call, stock 110, strike 100, expires tomorrow, premium 10.20, intrinsic 10, extrinsic 0.20
- Same call, expires in 3 months, premium 14.50, intrinsic 10, extrinsic 4.50

Same moneyness, same intrinsic value, different trade. The second one costs more because more time remains.

### How this helps a decision

Suppose you are bullish and look at two calls on a 100 stock:

- 100 call, premium 6, all extrinsic
- 90 call, premium 12, intrinsic 10, extrinsic, 2

The 100 call is cheaper, but the stock must rise and the option must overcome time decay. The 90 call costs more, but most of the price is already intrinsic, so it behaves more like the stock. 

That is a real choice: cheaper lottery ticket vs more expensive, more stock-like presure.

Also, as expiration approaches, extrinsic value tends to fall toward 0. That is why a correct directional view can still lose money: the stock moved, but not enough, or not soon enough, to replace the extrinsic value you paid. 

## Worked examples

Stock now: 100. Premium as given.

| Option | K | Premium | Moneyness | Intrinsic | Extrinsic |
|---|---|---|---|---|---|
| Call | 90 | 12 | ITM | 10 | 2 |
| Call | 100 | 3 | ATM | 0 | 3 |
| Call | 110 | 1 | OTM | 0 | 1 |
| Put | 110 | 12 | ITM | 10 | 2 |
| Put | 90 | 1 | OTM | 0 | 1 |
