import os
import joblib
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.dummy import DummyRegressor

MODEL_DIR = os.getenv('MODEL_DIR', 'models')

class ModelService:
    def __init__(self):
        os.makedirs(MODEL_DIR, exist_ok=True)
        self.rf_path = os.path.join(MODEL_DIR, 'rf.pkl')
        self.baseline_path = os.path.join(MODEL_DIR, 'baseline.pkl')
        self._rf = None
        self._baseline = None

    def train_and_save(self, X, y):
        rf = RandomForestRegressor(n_estimators=10, random_state=42)
        rf.fit(X, y)
        joblib.dump(rf, self.rf_path)

        base = DummyRegressor(strategy='mean')
        base.fit(X, y)
        joblib.dump(base, self.baseline_path)

    def load_models(self):
        if self._rf is None and os.path.exists(self.rf_path):
            self._rf = joblib.load(self.rf_path)
        if self._baseline is None and os.path.exists(self.baseline_path):
            self._baseline = joblib.load(self.baseline_path)

    def predict(self, country=None):
        self.load_models()
        if self._rf is None:
            raise RuntimeError('Model not trained')
        X = np.array([[1.0, 2.0]])
        return float(self._rf.predict(X)[0])

    def predict_all(self):
        self.load_models()
        X = np.array([[1.0, 2.0]])
        return float(self._rf.predict(X)[0])
