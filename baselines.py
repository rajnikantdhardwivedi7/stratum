from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from packages.models.base import QuantModel

class SklearnQuantModel(QuantModel):
    def __init__(self, estimator): self.estimator=estimator
    def fit(self,X,y): self.estimator.fit(X,y); return self
    def predict(self,X): return self.estimator.predict(X)
    def predict_proba(self,X): return self.estimator.predict_proba(X)[:,1] if hasattr(self.estimator,"predict_proba") else None

def linear_regression(): return SklearnQuantModel(LinearRegression())
def logistic_regression(): return SklearnQuantModel(LogisticRegression(max_iter=1000))
def random_forest(): return SklearnQuantModel(RandomForestRegressor(n_estimators=200,random_state=42,n_jobs=-1,min_samples_leaf=5))
def gradient_boosting(): return SklearnQuantModel(GradientBoostingRegressor(random_state=42))
