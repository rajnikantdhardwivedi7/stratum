from packages.data.providers import SyntheticProvider
from packages.data.validation import validate_ohlcv
from packages.backtesting.engine import backtest

def test_backtest_runs():
 df=validate_ohlcv(SyntheticProvider().get_historical_prices("DEMO",periods=100)); df["signal"]="LONG"; r=backtest(df); assert "maximum_drawdown" in r.metrics
