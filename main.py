from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from packages.data.providers import SyntheticProvider
from packages.data.validation import validate_ohlcv
from packages.features.engineering import build_features,feature_columns
from packages.models.baselines import linear_regression
from packages.models.validation import TimeSeriesSplitter
from packages.models.evaluation import regression_metrics
from packages.signals.engine import generate_signal
from packages.backtesting.engine import backtest
from packages.common.logging import configure_logging
import pandas as pd

configure_logging(); app=FastAPI(title="STRATUM",version="0.1.0",description="Layered Intelligence for Quantitative Decision Systems")
provider=SyntheticProvider()
class PredictRequest(BaseModel): symbol:str="DEMO"; periods:int=500; horizon:int=1; upper_threshold:float=0.001; lower_threshold:float=-0.001
class BacktestRequest(BaseModel): symbol:str="DEMO"; periods:int=500; initial_capital:float=100000; transaction_cost:float=.0005; slippage:float=.0005

def dataset(symbol,periods): return build_features(validate_ohlcv(provider.get_historical_prices(symbol,periods=periods)))

@app.get("/health")
def health(): return {"status":"ok","service":"stratum-api","data_provider":"Synthetic development data"}
@app.get("/assets")
def assets(): return [{"symbol":s,"source":"Synthetic development data"} for s in ["DEMO","ALPHA","BETA"]]
@app.get("/market/{symbol}")
def market(symbol:str,periods:int=250): return dataset(symbol,periods).tail(100).replace({pd.NA:None}).to_dict(orient="records")
@app.get("/features/{symbol}")
def features(symbol:str,periods:int=250):
    x=dataset(symbol,periods); return {"features":feature_columns(x),"rows":x.tail(20).replace({pd.NA:None}).to_dict(orient="records"),"data_source":"Synthetic development data"}

def train(df):
    cols=feature_columns(df); x=df.dropna(subset=cols+["target_return_1d"]); splitter=TimeSeriesSplitter(); train,valid,test=splitter.chronological(x)
    m=linear_regression().fit(train[cols],train.target_return_1d); pred=m.predict(test[cols]); return m,cols,train,valid,test,pred

@app.post("/predict")
def predict(req:PredictRequest):
    df=dataset(req.symbol,req.periods); m,cols,tr,va,te,pred=train(df); latest=df.dropna(subset=cols).tail(1); p=float(m.predict(latest[cols])[0]); sig=generate_signal(latest.timestamp.iloc[0],req.symbol,p,None,"baseline-v1",req.upper_threshold,req.lower_threshold); return {"prediction":p,"signal":sig.signal,"model_version":"baseline-v1","dataset_period":[str(df.timestamp.min()),str(df.timestamp.max())],"note":"Research/educational output; not financial advice."}

@app.post("/backtest")
def run_backtest(req:BacktestRequest):
    df=dataset(req.symbol,req.periods); m,cols,tr,va,te,pred=train(df); te=te.copy(); te["prediction"]=pred; te["signal"]=te.prediction.apply(lambda p:"LONG" if p>.001 else ("SHORT" if p<-.001 else "NEUTRAL")); r=backtest(te,initial_capital=req.initial_capital,transaction_cost=req.transaction_cost,slippage=req.slippage); return {"metrics":r.metrics,"assumptions":r.assumptions,"note":"Historical simulation only. Results are not guaranteed and depend on the selected data."}

@app.post("/models/train")
def model_train(req:PredictRequest):
    df=dataset(req.symbol,req.periods); m,cols,tr,va,te,pred=train(df); return {"model":"LinearRegression","features":cols,"training_rows":len(tr),"validation_rows":len(va),"test_rows":len(te),"metrics":regression_metrics(te.target_return_1d,pred),"model_version":"baseline-v1"}
@app.get("/system/status")
def system_status(): return {"api":"ok","database":"not configured in core demo","redis":"not configured in core demo","model_registry":"filesystem-ready","data_provider":"synthetic"}
