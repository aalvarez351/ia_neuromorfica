from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
import time

class MLPBaseline:
    def __init__(self, hidden_layers=(128,), max_iter=200, random_state=42):
        self.scaler = StandardScaler()
        self.model = MLPClassifier(hidden_layer_sizes=hidden_layers, max_iter=max_iter, random_state=random_state)

    def fit(self, X_train, y_train):
        start_time = time.time()
        X_scaled = self.scaler.fit_transform(X_train)
        self.model.fit(X_scaled, y_train)
        train_time = time.time() - start_time
        return train_time

    def predict(self, X_test):
        start_time = time.time()
        X_scaled = self.scaler.transform(X_test)
        predictions = self.model.predict(X_scaled)
        inference_time = time.time() - start_time
        return predictions, inference_time