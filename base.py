from abc import ABC, abstractmethod
from pathlib import Path
import joblib

class QuantModel(ABC):
    @abstractmethod
    def fit(self,X,y): ...
    @abstractmethod
    def predict(self,X): ...
    def predict_proba(self,X): return None
    def save(self,path): Path(path).parent.mkdir(parents=True,exist_ok=True); joblib.dump(self,path)
    @classmethod
    def load(cls,path): return joblib.load(path)
