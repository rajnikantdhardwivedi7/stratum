from abc import ABC, abstractmethod
import numpy as np
import pandas as pd

class MarketDataProvider(ABC):
    @abstractmethod
    def get_historical_prices(self, symbol: str, start=None, end=None, periods: int=1000) -> pd.DataFrame: ...
    @abstractmethod
    def get_latest_prices(self, symbols: list[str]) -> pd.DataFrame: ...
    def get_volume(self, symbol: str, **kwargs): return self.get_historical_prices(symbol, **kwargs)[["timestamp","volume"]]
    def get_asset_metadata(self, symbol: str): return {"symbol": symbol, "source": self.__class__.__name__}

class CSVProvider(MarketDataProvider):
    def __init__(self, path): self.path=path
    def get_historical_prices(self, symbol, start=None, end=None, periods=1000):
        df=pd.read_csv(self.path, parse_dates=["timestamp"])
        if "symbol" in df: df=df[df.symbol.eq(symbol)]
        return df.sort_values("timestamp").reset_index(drop=True)
    def get_latest_prices(self, symbols):
        df=self.get_historical_prices(symbols[0]); return df.groupby("symbol").tail(1)

class SyntheticProvider(MarketDataProvider):
    def __init__(self, seed=42): self.seed=seed
    def get_historical_prices(self, symbol, start=None, end=None, periods=1000):
        rng=np.random.default_rng(self.seed + sum(map(ord,symbol)))
        dates=pd.bdate_range(end=pd.Timestamp.utcnow().tz_localize(None).normalize(), periods=periods)
        drift=0.0002; vol=0.012
        rets=rng.normal(drift, vol, periods)
        close=100*np.exp(np.cumsum(rets))
        open_=close*np.exp(rng.normal(0,0.002,periods))
        high=np.maximum(open_,close)*(1+rng.uniform(0,0.01,periods))
        low=np.minimum(open_,close)*(1-rng.uniform(0,0.01,periods))
        volume=rng.lognormal(13,0.35,periods).astype(int)
        return pd.DataFrame({"timestamp":dates,"symbol":symbol,"open":open_,"high":high,"low":low,"close":close,"adjusted_close":close,"volume":volume,"data_source":"Synthetic development data"})
    def get_latest_prices(self, symbols):
        return pd.concat([self.get_historical_prices(s,periods=2).tail(1) for s in symbols], ignore_index=True)
