## Task 1: Represent the contract and the position

Teaching the program two things:

1. What the option is (the contract)
2. What I did with it (the position)

No profit calculations yet.

### Contract

Store the following:

- underlying: the stock ticker, such as `APPL`
- option type: call or put
- strike: must be greater than 0
- expiration: a date
- multplier: default 100

### Position

Store the following:

- the contract
- side: long or short
- quantity: number of contract, must be greater than 0
- premium: per-share quote, must be greater than 0

### What it should be able to answer

- cash premium for the whole position = `premium * multiplier * quantity`
- whether that cash is paid or received
  - long -> paid
  - short -> received

### Checks

| Position | Premium | Quantity | Cash |
|---|---|---|---|
| Long 1 contract | 4.20 | 1 | pay 420 |
| Short 2 contracts | 3.10 | 2 | receive 620 |

Invalid examples should fail: strike `0`, quantity `0`, premium `-1`, option type `"banana"`.
