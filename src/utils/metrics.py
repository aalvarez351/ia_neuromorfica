from sklearn.metrics import accuracy_score, classification_report
import psutil
import os

def calculate_accuracy(y_true, y_pred):
    """
    Calculate accuracy score.
    """
    return accuracy_score(y_true, y_pred)

def generate_report(y_true, y_pred, output_dict=True):
    """
    Generate classification report.
    """
    return classification_report(y_true, y_pred, output_dict=output_dict)

def monitor_memory():
    """
    Get current memory usage in MB.
    """
    try:
        p = psutil.Process(os.getpid())
        return p.memory_info().rss / (1024 ** 2)
    except Exception:
        return 0.0

def estimate_energy_consumption(time_seconds, power_watts=65):  # Assume average laptop power
    """
    Estimate energy consumption in Wh.
    """
    return (time_seconds / 3600) * power_watts