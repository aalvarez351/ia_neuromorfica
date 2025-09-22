import sys
sys.path.append('.')

import pandas as pd
import subprocess
import os

def run_experiment(script_name):
    """
    Run an experiment script and capture output.
    """
    result = subprocess.run(['python', f'experiments/scripts/{script_name}'], capture_output=True, text=True)
    return result.stdout, result.stderr

# Run baseline
print("Running baseline...")
baseline_out, baseline_err = run_experiment('run_baseline.py')
print(baseline_out)

# Run SNN
print("Running SNN simulation...")
snn_out, snn_err = run_experiment('run_snn_simulation.py')
print(snn_out)

# Combine results
baseline_df = pd.read_csv('experiments/results/reports/baseline_results.csv')
snn_df = pd.read_csv('experiments/results/reports/snn_results.csv')
combined = pd.concat([baseline_df, snn_df], ignore_index=True)

print("\n--- Comparación Final ---")
print(combined.to_string(index=False))

# Generate all plots
from src.utils.visualization import plot_accuracy_comparison, plot_training_time, plot_mnist_sample, plot_energy_consumption, plot_training_metrics, plot_spike_activity

plot_accuracy_comparison(combined)
plot_training_time(combined)
plot_mnist_sample()
plot_energy_consumption(3.0)  # Average time
plot_training_metrics()

# Example spike activity plot (dummy data)
import numpy as np
dummy_spikes = np.random.rand(50, 64) < 0.1
plot_spike_activity(dummy_spikes)

# Save combined
combined.to_csv('experiments/results/reports/combined_benchmark.csv', index=False)

print("Benchmarks completados. Revisa experiments/results/plots/ para gráficos y experiments/results/reports/ para reportes.")