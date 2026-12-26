# Task 2: Expiration Payoff & Profit

## What is being built

Given a valid position and a stock price at expiration, I need to compute:

- payoff per share
- profit per share
- cash payoff
- cash profit

## Concepts to cover

### 1. Expiration

On the expiration date, the option ends. After that, it is worth only what the contract is actually worth from the stock price and the strike. Leftover "hope value" is gone.

Call the stock price at expiration \(S_T\). The \(T\) means "at expiration," not today's price. 

### 2. Payoff

Payoff is the contract's value at expiration. It ignores the premium.

Long call:

- if \(S_T\) > \(K\), payoff = \(S_T\) - \(K\), where \(K\) is the strike.
- otherwise payoff = 0

Long put:

- if \(S_T\) < \(K\), payoff = \(K\) - \(S_T\) 
- otherwise payoff = 0

Short payoff is the opposite of long payoff. If the long call is worth 10, the short call has liability of 10.

Everyday picture: a call pays only if the stock finishes **above** the strike. A put pays only if the stock finishes **below** the strike. 

### 3. Profit

Profit includes the premium.

- Long: profit = payoff - premium
- Short: profit = premium + short payoff (short payoff is negative, so this premium minus the liability)

Example: long call, strike 100, premium 5, stock finishes at 110.

- payoff = 10
- profit = 10 - 5 = 5 per share

If that same call finishes at 90:

- payoff = 0
- profit = 0 - 5 = -5 per share

### 4. Per share vs cash

Quotes and payoffs start per share. Cash uses the multiplier and quantity (like in our `cash_premium` function).

cash = per-share amount * multiplier * quantity

One long contract, multiplier 100, profit 5 per share --> cash profit of 500.

### 5. Current price vs expiration price

Today's stock price is not \(S_T\). For this task, the input is the price at expiration. Later I need to consider today's price for moneyness and model prices.

## A worked example

Long 1 call, strike 100, premium 5, multiplier 100. Stock at expiration: 110.

- payoff per share = 10
- profit per share = 5
- cash payoff = 1000
- cash profit = 500

Short the same call:

- payoff per share = -10
- profit per share = -5
- cash profit/loss = -500