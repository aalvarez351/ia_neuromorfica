import psutil
import time
import os

class EnergyMonitor:
    def __init__(self):
        self.start_time = None
        self.start_mem = None

    def start_monitoring(self):
        self.start_time = time.time()
        self.start_mem = self.get_memory_usage()

    def stop_monitoring(self):
        end_time = time.time()
        end_mem = self.get_memory_usage()
        elapsed = end_time - self.start_time
        mem_used = end_mem - self.start_mem
        return elapsed, mem_used

    def get_memory_usage(self):
        try:
            p = psutil.Process(os.getpid())
            return p.memory_info().rss / (1024 ** 2)  # MB
        except Exception:
            return 0.0

    def estimate_energy(self, time_seconds, power_watts=65):
        """
        Estimate energy in Wh.
        """
        return (time_seconds / 3600) * power_watts