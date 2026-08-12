from dataclasses import dataclass, field
from typing import Any

@dataclass(frozen=True)
class FeatureMetadata:
    feature_name: str
    lookback: int
    source_columns: tuple[str, ...]
    creation_timestamp: str
    version: str

@dataclass
class Signal:
    timestamp: Any
    symbol: str
    prediction: float
    confidence: float | None
    signal: str
    model_version: str

@dataclass
class BacktestResult:
    equity_curve: Any
    daily_returns: Any
    positions: Any
    trades: Any
    drawdowns: Any
    metrics: dict[str, float]
    assumptions: dict[str, float | str]

@dataclass
class RiskReport:
    volatility: float
    max_drawdown: float
    var_historical: float
    cvar_historical: float
    downside_deviation: float
    beta: float | None = None
    concentration: float | None = None
    exposure: float | None = None
    turnover: float | None = None
