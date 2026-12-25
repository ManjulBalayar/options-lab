## What this project is

I'm building a calculator and analysis toolkit for options. 

An option is a financial contract tied to an asset, usually a stock. This toolkit's job is to answer questions like:

- If I buy or sell this option, what can I gain or lose?
- What is a fair theoretical price for it?
- How sensitive is that price to the stock moving, time passing, or volatility changing?
- If I hold several options together, what is my overall risk?

## Task 1

Our first taks is to teach the computer what an option contract is, and what it means to hold a position in that contract. I'm not calculating profit uet, just creating a clear description of:

1. the contract itself
2. the trade I made in that contract

It will just be like a library catalog. Before computing anything, the system must know which item I'm talking about.

A contract description needs facts such as:

- which stock it is tied to
- whether it's a call or a put
- the strike price
- the expiration date
- how many shares one contract covers

A position description needs facts such as:

- which contract
- whether I bought it or sold it
- how many contracts
- the price I paid or received

That is the whole of Task 1.

## Things to cover for Task 1

Only need the ideas below so far. For now, will be ignoring Greeks, Black-Scholes, and volatility for now.

### 1. A stock is a share of a company

If Apple stock is $190, that means one share of Applye current costs $190. That stock is called the **underlying asset**: the thing the option is based on. 

The stock has its own price. The option has a different price. 

### 2. An option is a contract, not the stock.

When you buy Apple stock, you own a piece of Apple. When you buy an Apply option, you own a contract.

That contract gives someone a right, and puts an obligation on someone else, related to Apple shares.

You can trade the option without ever buying or selling the stock.

### 3. Call vs Put

There are two basic kinds of options:

- A call is about buying the stock at a set price.
- A put is about selling the stock at a set price.

For Task 1, I just need to record what kind it is.

### 4. Strike price

The strike is the set price written into contract.

Example: "Apple 200 call" means a call with strike $200. The $200 is part of the contract's identity. It does not change just because Apple's stock price changes.

### 5. Expiration

Every option has an expiration date. After that date, the contract ends.

For Task 1, I just need to store the date. Later I need to consider how much time is left.

### 6. Premium

The premium is the price of the option itself.

If an option is quoted at $4.20, that $4.20 is the premium. It is usually quoted per share, not for the whole contract.

The stock might be $190 while the option is $4.20. Those are two difference prices for two different things.

### 7. Buying vs selling the option

- If you buy the option, you are long. You pay the premium.
- If you sell the option, you are short. You receive the premium.

The contract is the same. The position is different depending on which side you took.

### 8. One contract usually covers 100 shares

In the US stock-options market, one standard contract usualyl covers 100 shares. This is called the multiplier.

So a premium of $4.20 means:

- $4.20 per share
- $420 for one contract

For Task 1, store the multiplier so later cash calculations have the right units.

## A concrete example

Suppose: 

- STOCK: APPL
- Type: Call
- Strike: 200
- Expiration: January 16, 2027
- Multiplier: 100

That is the contract.

Now suppose you buy 1 of those contracts and pay $4.20 per share.

That is the position:

- long
- quantity 1
- premium 4.20

Same contract, different position: someone could sell 2 of those contracts and receive $4.20. Same catalog, different trade.

## What Task 1 is not

It does not ask:

- whether the option will make money
- whether it is in the money
- what it should be worth tomorrow

Those come in the later tasks, after the computer can name the contract and the position correctly.