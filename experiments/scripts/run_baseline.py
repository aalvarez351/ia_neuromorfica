import sys
sys.path.append('.')

import pandas as pd
import time
from sklearn.model_selection import train_test_split
from src.models.mlp_baseline import MLPBaseline
from src.utils.data_loader import load_mnist_digits
from src.utils.metrics import calculate_accuracy, generate_report, monitor_memory
from src.utils.energy_monitor import EnergyMonitor

# Load data
X, y = load_mnist_digits()
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Initialize model
mlp = MLPBaseline()

# Monitor training
monitor = EnergyMonitor()
monitor.start_monitoring()
train_time = mlp.fit(X_train, y_train)
train_elapsed, mem_used = monitor.stop_monitoring()

# Predict
y_pred, inference_time = mlp.predict(X_test)

# Metrics
acc = calculate_accuracy(y_test, y_pred)
report = generate_report(y_test, y_pred)

# Results
results = pd.DataFrame([{
    "modelo": "MLP_raw",
    "accuracy": acc,
    "train_time_s": train_time,
    "inference_time_s": inference_time,
    "mem_before_mb": monitor.start_mem,
    "mem_after_mb": monitor.start_mem + mem_used,
    "notes": "MLP sobre pixeles normalizados"
}])

print("\n--- Resultados MLP Baseline ---")
print(results.to_string(index=False))

# Generate plots
from src.utils.visualization import plot_accuracy_comparison, plot_training_time, plot_mnist_sample, plot_energy_consumption, plot_training_metrics

# Note: For demo, we'll generate sample plots
plot_mnist_sample()
plot_energy_consumption(2.72)
plot_training_metrics()

# Save results
results.to_csv('experiments/results/reports/baseline_results.csv', index=False)
pd.DataFrame(report).transpose().to_csv('experiments/results/reports/baseline_report.csv')