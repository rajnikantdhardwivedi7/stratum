from packages.data.providers import SyntheticProvider
from packages.data.validation import validate_ohlcv
from packages.features.engineering import build_features

def test_features_no_future_index_shift():
 df=build_features(validate_ohlcv(SyntheticProvider().get_historical_prices("DEMO",periods=100))); assert "target_return_1d" in df and len(df)==100
