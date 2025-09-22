# IT Architecture for IA Neuromórfica Democratizada

## Overview
This document outlines the IT architecture required for the "IA Neuromórfica Democratizada" project, which aims to democratize neuromorphic AI through accessible hardware and open-source simulators. The architecture is designed to support reproducible simulations of Spiking Neural Networks (SNN) on conventional hardware, enabling research by individuals and institutions without specialized neuromorphic chips.

The architecture follows a modular, layered approach to ensure scalability, accessibility, and reproducibility.

## 1. Hardware Layer (Infrastructure)
The hardware layer provides the computational foundation for running neuromorphic simulations. It emphasizes accessibility by leveraging common, off-the-shelf hardware rather than proprietary neuromorphic processors.

### Local Setup (Personal/Academic Lab)
- **CPU**: Multi-core processors (e.g., Intel i5/i7 or AMD Ryzen 5+) for sequential simulations.
- **RAM**: Minimum 16GB, recommended 32GB+ for handling large datasets and simulation states.
- **GPU**: Optional NVIDIA GTX/RTX series with CUDA support for accelerated parallel computations in simulators like Brian2 or NEST.
- **Storage**: SSD with at least 256GB for datasets, models, and results.

### Scalable/Cloud Setup
- **Cloud Instances**: AWS EC2, Google Cloud, or Azure VMs with GPU instances (e.g., NVIDIA T4 or A100) for larger-scale experiments.
- **HPC Clusters**: Access to university or public clusters for distributed simulations.
- **Edge Devices**: Support for Raspberry Pi or similar for low-power prototyping.

### Requirements
- Operating System: Linux (Ubuntu/Debian preferred), Windows with WSL2, or macOS.
- Network: Stable internet for downloading datasets and libraries.

## 2. Software Layer (Frameworks and Simulators)
This layer includes the tools and libraries for implementing and running neuromorphic simulations.

### Core Simulators
- **Brian2**: Primary simulator for SNN modeling, flexible and Python-based.
- **NEST Simulator**: For large-scale neural network simulations with high performance.
- **BindsNET**: PyTorch-based for GPU-accelerated SNNs.
- **Lava**: Intel's open-source neuromorphic computing framework (alternative to Loihi).

### Supporting Libraries
- **Python Ecosystem**: NumPy, Pandas, Matplotlib for data handling and visualization.
- **Machine Learning**: Scikit-learn, PyTorch, TensorFlow for hybrid models (e.g., SNN encoders + MLP classifiers).
- **Visualization**: Plotly, Seaborn for activity plots and performance graphs.
- **Performance Monitoring**: Psutil for CPU/memory tracking, energy estimation tools.

### Development Environment
- **Package Managers**: Pip, Conda for dependency management.
- **Containers**: Docker for reproducible environments.
- **Version Control**: Git for code and experiment tracking.

## 3. Data and Orchestration Layer
Manages datasets, experiments, and workflow automation.

### Data Management
- **Datasets**: MNIST, synthetic temporal datasets stored locally or via public repositories (e.g., Kaggle, OpenML).
- **Storage**: Local directories or cloud storage (S3, GCS) for results and models.
- **Databases**: SQLite for lightweight experiment logging, PostgreSQL for larger-scale tracking.

### Experiment Orchestration
- **MLflow or Weights & Biases**: For tracking metrics (accuracy, training time, energy consumption).
- **Automation**: Bash/Python scripts for running simulation pipelines.
- **CI/CD**: GitHub Actions for automated testing and deployment of simulation code.

### Metrics and Evaluation
- **Performance Metrics**: Accuracy, precision, training/inference time.
- **Energy Estimation**: Simulated power consumption based on hardware usage.
- **Scalability Tests**: Benchmarks across different hardware configurations.

## 4. Access and Democratization Layer
Enables broad access and collaboration.

### User Interfaces
- **Web Application**: FastAPI/Flask backend with React frontend for interactive simulations, including language switcher for English/Spanish.
- **Jupyter Notebooks**: Pre-configured notebooks for guided experiments.
- **APIs**: RESTful APIs for remote execution of simulations.

### Internationalization (i18n)
- **Languages**: Support for English and Spanish.
- **Implementation**: Use libraries like react-i18next for frontend, gettext for backend.
- **Content**: Translate UI labels, documentation, and error messages.
- **Switcher**: Prominent language toggle in the web app header.

### Democratization Features
- **Open Source**: All code hosted on GitHub with permissive licenses.
- **Documentation**: Comprehensive READMEs, tutorials, and API docs.
- **Community**: Forums or Discord for user support and collaboration.
- **Education**: Integration with platforms like Google Colab for zero-setup access.

### Deployment
- **Local Execution**: Direct Python scripts for personal use.
- **Containerized Deployment**: Docker images for easy distribution.
- **Cloud Hosting**: Web app hosted on Heroku, Vercel, or AWS for public access.

## Architecture Diagram
```mermaid
graph TD
    A[Users/Researchers] --> B[Access Layer]
    B --> C[Web App / API]
    C --> D[Orchestration Layer]
    D --> E[Experiment Tracking]
    D --> F[Data Storage]
    D --> G[Software Layer]
    G --> H[Simulators: Brian2, NEST]
    G --> I[Libraries: PyTorch, NumPy]
    G --> J[Hardware Layer]
    J --> K[CPU/GPU Local]
    J --> L[Cloud/HPC Scalable]
```

## Implementation Considerations
- **Modularity**: Each layer can be swapped or upgraded independently.
- **Security**: Minimal for local use; standard practices for cloud deployments.
- **Sustainability**: Focus on energy-efficient simulations to align with environmental goals.
- **Extensibility**: Designed to integrate future neuromorphic hardware or advanced simulators.

## Next Steps
- Validate architecture with initial prototype simulations.
- Gather feedback from potential users for refinements.
- Implement in phases: start with local setup, then add cloud and web access.