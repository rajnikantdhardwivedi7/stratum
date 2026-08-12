import os
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    env: str = os.getenv("STRATUM_ENV", "development")
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./stratum.db")
    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    data_provider: str = os.getenv("DATA_PROVIDER", "synthetic")
    initial_capital: float = float(os.getenv("INITIAL_CAPITAL", "100000"))
    transaction_cost: float = float(os.getenv("TRANSACTION_COST", "0.0005"))
    slippage: float = float(os.getenv("SLIPPAGE", "0.0005"))
    model_version: str = os.getenv("MODEL_VERSION", "baseline-v1")
    risk_free_rate: float = float(os.getenv("RISK_FREE_RATE", "0"))

settings = Settings()
