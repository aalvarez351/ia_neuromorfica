# Initial Configuration Files

## simulator_config.py
```python
# Configuration for Brian2 and NEST simulators
SIMULATOR = 'brian2'  # or 'nest'
T = 50  # timesteps
DT = 1.0  # ms
TAU_MEM = 20.0
V_REST = 0.0
V_THRESH = 1.0
V_RESET = 0.0
REFRACTORY = 2
```

## experiment_config.yaml
```yaml
experiment:
  name: "SNN MNIST"
  dataset: "digits"
  model: "snn_mlp_hybrid"
  timesteps: 50
  hardware: "cpu"  # or "gpu"
```

## hardware_config.json
```json
{
  "cpu_cores": 8,
  "ram_gb": 32,
  "gpu": "NVIDIA RTX 3060",
  "os": "Windows"
}
```

These will be created as actual files in Code mode.