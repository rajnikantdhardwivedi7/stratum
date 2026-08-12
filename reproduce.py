import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from packages.data.providers import SyntheticProvider
from packages.data.validation import validate_ohlcv
from packages.features.engineering import build_features,feature_columns
from packages.models.validation import TimeSeriesSplitter
from packages.models.baselines import linear_regression
from packages.models.evaluation import regression_metrics
from packages.backtesting.engine import backtest

df=build_features(validate_ohlcv(SyntheticProvider().get_historical_prices("DEMO",periods=1000)))
cols=feature_columns(df); df=df.dropna(subset=cols+["target_return_1d"])
tr,va,te=TimeSeriesSplitter().chronological(df); model=linear_regression().fit(tr[cols],tr.target_return_1d); pred=model.predict(te[cols])
print("Prediction metrics:",regression_metrics(te.target_return_1d,pred))
te=te.copy(); te["prediction"]=pred; te["signal"]=te.prediction.apply(lambda p:"LONG" if p>.001 else ("SHORT" if p<-.001 else "NEUTRAL"))
result=backtest(te); print("Backtest metrics:",result.metrics); print("Data source: Synthetic development data")
