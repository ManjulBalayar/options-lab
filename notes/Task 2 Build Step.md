## Rules

Long call payoff: \(S_T\) - \(K\) if \(S_T\) > \(K\), otherwise 0.

Long put payoff: \(K\) - \(S_T\) if \(S_T\) < \(K\), otherwise 0.

Short payoff: the negative of the long payoff.

Long profit: payoff - premium

Short profit: premium + short payoff

Cash = per-share amount * multiplier * quantity

Round cash to 2 decimal places.

## Checks

| Position | K | Premium | \(S_T\) | Payoff/share | Profit/share | Cash profit |
|---|---|---|---|---|---|---|
| Long call | 100 | 5 | 110 | 10 | 5 | 500 |
| Long call | 100 | 5 | 90 | 0 | −5 | −500 |
| Long call | 100 | 5 | 100 | 0 | −5 | −500 |
| Short call | 100 | 5 | 110 | −10 | −5 | −500 |
| Long put | 100 | 4 | 90 | 10 | 6 | 600 |
| Short put | 100 | 4 | 90 | −10 | −6 | −600 |

Also test quantity 3 on the first long call: cash profit should be **1500**.

Invalid positions should still be rejected before any payoff math.