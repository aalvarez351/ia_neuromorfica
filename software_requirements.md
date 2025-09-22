# Software Requirements

## Core Dependencies
- Python 3.8+
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Psutil

## Simulators
- Brian2
- NEST Simulator (optional, for advanced simulations)
- BindsNET (for PyTorch-based SNNs)

## Optional for Advanced Features
- PyTorch
- TensorFlow
- Docker
- Jupyter

## Installation
```bash
pip install numpy pandas matplotlib scikit-learn psutil brian2
```

For NEST:
```bash
# On Ubuntu
sudo apt-get install nest-simulator
```

## Environment
- Use virtualenv or conda for isolation.
- For GPU support, install CUDA-compatible versions.