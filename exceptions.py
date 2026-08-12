class StratumError(Exception): pass
class DataValidationError(StratumError): pass
class FeatureGenerationError(StratumError): pass
class ModelTrainingError(StratumError): pass
class BacktestError(StratumError): pass
class RiskCalculationError(StratumError): pass
class ModelNotFoundError(StratumError): pass
