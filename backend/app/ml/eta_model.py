import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib
import os

MODEL_PATH = "eta_model.pkl"

class ETAPredictor:
    def __init__(self):
        self.model = None
        self.load_model()

    def load_model(self):
        if os.path.exists(MODEL_PATH):
            self.model = joblib.load(MODEL_PATH)
        else:
            print("ETA Model not found. Training new model...")
            self.train_initial_model()

    def train_initial_model(self):
        # Generate synthetic data for initial training
        # Features: distance_km, avg_speed_kmh, hour_of_day
        # Target: duration_minutes
        
        data = []
        for _ in range(1000):
            dist = np.random.uniform(1, 50) # 1 to 50 km
            speed = np.random.uniform(20, 60) # 20 to 60 km/h
            hour = np.random.randint(6, 22) # 6 AM to 10 PM
            
            # Base time = distance / speed * 60
            duration = (dist / speed) * 60
            
            # Add traffic noise based on hour
            if 8 <= hour <= 10 or 17 <= hour <= 19: # Rush hour
                duration *= np.random.uniform(1.2, 1.5)
            else:
                duration *= np.random.uniform(1.0, 1.1)
                
            data.append([dist, speed, hour, duration])
            
        df = pd.DataFrame(data, columns=['distance', 'speed', 'hour', 'duration'])
        
        X = df[['distance', 'speed', 'hour']]
        y = df['duration']
        
        self.model = RandomForestRegressor(n_estimators=100)
        self.model.fit(X, y)
        joblib.dump(self.model, MODEL_PATH)
        print("ETA Model trained and saved.")

    def predict_eta(self, distance_km, current_speed_kmh, hour_of_day):
        if not self.model:
            self.load_model()
            
        # Handle case where speed is 0 or very low to avoid inf
        speed = max(current_speed_kmh, 10.0) 
        
        prediction = self.model.predict([[distance_km, speed, hour_of_day]])
        return prediction[0] # Returns minutes
