import numpy as np
from scipy.optimize import minimize

def portfolio_return(weights, expected_returns): return float(np.dot(weights,expected_returns))
def portfolio_volatility(weights, cov): return float(np.sqrt(weights@cov@weights))
def portfolio_sharpe(weights, expected_returns, cov, rf=0):
    v=portfolio_volatility(weights,cov); return (portfolio_return(weights,expected_returns)-rf)/v if v else 0.0
def optimize_min_variance(cov, long_only=True, min_weight=0, max_weight=1):
    n=len(cov); x0=np.repeat(1/n,n); bounds=[(min_weight,max_weight)]*n if long_only else [(None,max_weight)]*n
    r=minimize(lambda w: portfolio_volatility(w,cov),x0,bounds=bounds,constraints={"type":"eq","fun":lambda w:w.sum()-1},method="SLSQP")
    return r.x
def optimize_max_sharpe(expected_returns,cov,rf=0,long_only=True,min_weight=0,max_weight=1):
    n=len(expected_returns); x0=np.repeat(1/n,n); bounds=[(min_weight,max_weight)]*n if long_only else [(None,max_weight)]*n
    r=minimize(lambda w:-portfolio_sharpe(w,expected_returns,cov,rf),x0,bounds=bounds,constraints={"type":"eq","fun":lambda w:w.sum()-1},method="SLSQP")
    return r.x
