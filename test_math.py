import pandas as pd
from packages.mathematics.metrics import max_drawdown,historical_var

def test_drawdown(): assert max_drawdown(pd.Series([100,120,90,110])) == -0.25
def test_var(): assert abs(historical_var(pd.Series([-0.1,0,0.1,0.2,0.3]),.2)-0.02) < 1e-12
