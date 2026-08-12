from dataclasses import dataclass
import pandas as pd
from sklearn.model_selection import TimeSeriesSplit

@dataclass
class TimeSeriesSplitter:
    n_splits:int=5
    def split(self,X): return TimeSeriesSplit(n_splits=self.n_splits).split(X)
    def chronological(self,df,train=.6,validation=.2):
        n=len(df); a=int(n*train); b=int(n*(train+validation)); return df.iloc[:a],df.iloc[a:b],df.iloc[b:]
