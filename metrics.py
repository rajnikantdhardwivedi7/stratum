import numpy as np
import pandas as pd

def returns(prices): return prices.pct_change().dropna()
def log_returns(prices): return np.log(prices/prices.shift(1)).dropna()
def annualized_volatility(returns, periods=252): return float(returns.std(ddof=1)*np.sqrt(periods))
def covariance_matrix(returns, window=None): return returns.tail(window).cov() if window else returns.cov()
def correlation_matrix(returns, window=None): return returns.tail(window).corr() if window else returns.corr()
def drawdown(equity):
    peak=equity.cummax(); return equity/peak-1
def max_drawdown(equity): return float(drawdown(equity).min())
def historical_var(returns, alpha=.05): return float(-np.quantile(returns,alpha))
def historical_cvar(returns, alpha=.05):
    var=np.quantile(returns,alpha); tail=returns[returns<=var]; return float(-tail.mean()) if len(tail) else float(-var)
def parametric_var(returns, alpha=.05):
    from scipy.stats import norm
    return float(-(returns.mean()+norm.ppf(alpha)*returns.std(ddof=1)))
def downside_deviation(returns, target=0, periods=252):
    d=np.minimum(returns-target,0); return float(np.sqrt(np.mean(d*d))*np.sqrt(periods))
def beta(asset, benchmark): return float(asset.cov(benchmark)/benchmark.var())
def sharpe(returns, rf=0, periods=252): return float((returns.mean()-rf/periods)/returns.std(ddof=1)*np.sqrt(periods)) if returns.std(ddof=1)>0 else 0.0
def sortino(returns, rf=0, periods=252):
    dd=downside_deviation(returns,rf/periods,periods); return float((returns.mean()-rf/periods)*periods/dd) if dd else 0.0
