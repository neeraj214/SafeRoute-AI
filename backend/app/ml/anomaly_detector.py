import numpy as np
from sklearn.ensemble import IsolationForest
import joblib
import os

MODEL_PATH = "anomaly_model.pkl"

class AnomalyDetector:
    def __init__(self):
        self.model = None
        self.load_model()

    def load_model(self):
        if os.path.exists(MODEL_PATH):
            self.model = joblib.load(MODEL_PATH)
        else:
            self.train_initial_model()

    def train_initial_model(self):
        # Synthetic data: [speed, distance_from_last_point]
        # Normal behavior: Moving at 20-60 km/h, reasonable distance updates
        rng = np.random.RandomState(42)
        
        # Normal data
        X_train = 0.3 * rng.randn(100, 2)
        X_train = np.r_[X_train + 2, X_train - 2]
        
        self.model = IsolationForest(contamination=0.1)
        self.model.fit(X_train) # Dummy fit
        joblib.dump(self.model, MODEL_PATH)

    def is_anomaly(self, speed, distance_delta):
        # A simple rule-based fallback + ML
        # If speed is excessively high (> 120 km/h) -> Anomaly
        if speed > 120:
            return True
        
        # If speed is 0 for long time (handled by state machine), but here we check sudden stops?
        
        # For this prototype, we'll return False unless extreme.
        # In real system, we'd feed [speed, distance] to self.model.predict
        # But IsolationForest requires batch training on user specific data.
        
        return False 
