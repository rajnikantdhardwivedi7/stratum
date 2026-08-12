# STRATUM Mathematical Foundation

## Returns
Simple return: `r_t = P_t / P_{t-1} - 1`. Log return: `log(P_t / P_{t-1})`.

## Volatility
Sample standard deviation of returns, annualized by `sqrt(252)` for daily observations.

## Portfolio
Expected return is `w^T mu`; variance is `w^T Sigma w`; Sharpe is `(return-rf)/volatility`.

## Drawdown
Drawdown at time t is `V_t / max(V_0..V_t) - 1`. Maximum drawdown is its minimum.

## VaR / CVaR
Historical VaR uses a return quantile. Historical CVaR averages losses in the tail beyond that quantile. These are model-dependent risk estimates, not guarantees.

## Backtesting
Signals are executed on the next bar in the reference engine to avoid assuming that information from a closing observation was available for execution at that same close.
