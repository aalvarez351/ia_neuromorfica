from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from src.simulators.custom_encoders import build_snn_features
import time

class SNNMLPHybrid:
    def __init__(self, hidden_layers=(128,), max_iter=200, random_state=42, timesteps=50):
        self.scaler = StandardScaler()
        self.model = MLPClassifier(hidden_layer_sizes=hidden_layers, max_iter=max_iter, random_state=random_state)
        self.timesteps = timesteps

    def fit(self, X_train, y_train):
        start_time = time.time()
        X_snn = build_snn_features(X_train, timesteps=self.timesteps)
        X_scaled = self.scaler.fit_transform(X_snn.astype(float))
        self.model.fit(X_scaled, y_train)
        train_time = time.time() - start_time
        return train_time

    def predict(self, X_test):
        start_time = time.time()
        X_snn = build_snn_features(X_test, timesteps=self.timesteps)
        X_scaled = self.scaler.transform(X_snn.astype(float))
        predictions = self.model.predict(X_scaled)
        inference_time = time.time() - start_time
        return predictions, inference_time