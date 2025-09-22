import sys
sys.path.append('.')

import pandas as pd
import time
from sklearn.model_selection import train_test_split
from src.models.snn_mlp_hybrid import SNNMLPHybrid
from src.utils.data_loader import load_mnist_digits
from src.utils.metrics import calculate_accuracy, generate_report
from src.utils.energy_monitor import EnergyMonitor
from config.simulator_config import T

# Load data
X, y = load_mnist_digits()
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Initialize model
snn_mlp = SNNMLPHybrid(timesteps=T)

# Monitor SNN build + training
monitor = EnergyMonitor()
monitor.start_monitoring()
train_time = snn_mlp.fit(X_train, y_train)
train_elapsed, mem_used = monitor.stop_monitoring()

# Predict
y_pred, inference_time = snn_mlp.predict(X_test)

# Metrics
acc = calculate_accuracy(y_test, y_pred)
report = generate_report(y_test, y_pred)

# Results
results = pd.DataFrame([{
    "modelo": "SNN_encoder+MLP",
    "accuracy": acc,
    "train_time_s": train_time,
    "inference_time_s": inference_time,
    "mem_before_mb": monitor.start_mem,
    "mem_after_mb": monitor.start_mem + mem_used,
    "notes": f"SNN build time incluido (T={T}) + MLP train"
}])

print("\n--- Resultados SNN + MLP ---")
print(results.to_string(index=False))

# Save results
results.to_csv('experiments/results/reports/snn_results.csv', index=False)
pd.DataFrame(report).transpose().to_csv('experiments/results/reports/snn_report.csv')