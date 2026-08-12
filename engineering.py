import numpy as np
import pandas as pd
from packages.common.exceptions import FeatureGenerationError

def build_features(df: pd.DataFrame, windows=(5,20,60)) -> pd.DataFrame:
    try:
        x=df.sort_values("timestamp").copy()
        close=x["close"]; vol=x["volume"]
        x["return_1d"]=close.pct_change(); x["log_return"]=np.log(close/close.shift(1))
        for w in windows:
            x[f"rolling_return_{w}"]=close.pct_change(w)
            x[f"sma_{w}"]=close.rolling(w).mean()
            x[f"ema_{w}"]=close.ewm(span=w, adjust=False).mean()
            x[f"volatility_{w}"]=x["log_return"].rolling(w).std()*np.sqrt(252)
            x[f"volume_mean_{w}"]=vol.rolling(w).mean()
            x[f"volume_z_{w}"]=(vol-vol.rolling(w).mean())/vol.rolling(w).std()
            x[f"skew_{w}"]=x["log_return"].rolling(w).skew()
            x[f"kurtosis_{w}"]=x["log_return"].rolling(w).kurt()
            x[f"autocorr_{w}"]=x["log_return"].rolling(w).apply(lambda s: s.autocorr(), raw=False)
        delta=close.diff(); gain=delta.clip(lower=0).rolling(14).mean(); loss=(-delta.clip(upper=0)).rolling(14).mean()
        x["rsi_14"]=100-(100/(1+gain/loss.replace(0,np.nan)))
        ema12=close.ewm(span=12,adjust=False).mean(); ema26=close.ewm(span=26,adjust=False).mean()
        x["macd"]=ema12-ema26; x["macd_signal"]=x.macd.ewm(span=9,adjust=False).mean()
        mid=close.rolling(20).mean(); sd=close.rolling(20).std(); x["bb_upper"]=mid+2*sd; x["bb_lower"]=mid-2*sd
        tr=pd.concat([x.high-x.low,(x.high-close.shift()).abs(),(x.low-close.shift()).abs()],axis=1).max(axis=1)
        x["atr_14"]=tr.rolling(14).mean()
        x["target_return_1d"]=close.shift(-1)/close-1
        return x
    except Exception as e: raise FeatureGenerationError(str(e)) from e

def feature_columns(df):
    excluded={"timestamp","symbol","open","high","low","close","adjusted_close","volume","data_source","target_return_1d"}
    return [c for c in df.columns if c not in excluded]
