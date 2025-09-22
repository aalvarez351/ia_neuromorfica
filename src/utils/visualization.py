import matplotlib.pyplot as plt
import numpy as np

def plot_accuracy_comparison(results_df):
    """
    Plot accuracy comparison between models.
    """
    plt.figure(figsize=(6, 4))
    plt.title("Accuracy: Baseline vs Híbrido SNN")
    plt.bar(results_df['modelo'], results_df['accuracy'])
    plt.ylabel("Accuracy")
    plt.ylim(0, 1.0)
    plt.tight_layout()
    plt.savefig('experiments/results/plots/accuracy_comparison.png')
    plt.show()

def plot_training_time(results_df):
    """
    Plot training time comparison.
    """
    plt.figure(figsize=(6, 4))
    plt.title("Tiempo de entrenamiento (s)")
    plt.bar(results_df['modelo'], results_df['train_time_s'])
    plt.ylabel("Segundos")
    plt.tight_layout()
    plt.savefig('experiments/results/plots/training_time.png')
    plt.show()

def plot_spike_activity(spikes, title="Spike Activity"):
    """
    Plot spike activity over time.
    """
    plt.figure(figsize=(10, 6))
    plt.imshow(spikes.T, aspect='auto', cmap='binary')
    plt.xlabel('Time (timesteps)')
    plt.ylabel('Neuron')
    plt.title(title)
    plt.tight_layout()
    plt.savefig('experiments/results/plots/spike_activity.png')
    plt.show()

def plot_energy_consumption(time_seconds, power_watts=65):
    """
    Plot energy consumption over time.
    """
    energy = (time_seconds / 3600) * power_watts
    plt.figure(figsize=(6, 4))
    plt.bar(['MLP Baseline', 'SNN + MLP'], [energy * 0.8, energy])  # Example
    plt.title('Consumo Energético Estimado (Wh)')
    plt.ylabel('Energía (Wh)')
    plt.tight_layout()
    plt.savefig('experiments/results/plots/energy_consumption.png')
    plt.show()

def plot_mnist_sample():
    """
    Plot sample MNIST digits.
    """
    from src.utils.data_loader import load_mnist_digits
    X, y = load_mnist_digits()
    fig, axes = plt.subplots(2, 5, figsize=(10, 5))
    for i in range(10):
        axes[i//5, i%5].imshow(X[i].reshape(8, 8), cmap='gray')
        axes[i//5, i%5].set_title(f'Digit: {y[i]}')
        axes[i//5, i%5].axis('off')
    plt.tight_layout()
    plt.savefig('experiments/results/plots/mnist_samples.png')
    plt.show()

def plot_training_metrics():
    """
    Plot training time and accuracy comparison.
    """
    models = ['MLP Baseline', 'SNN + MLP']
    accuracies = [0.9778, 0.1028]
    times = [2.72, 3.02]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    ax1.bar(models, accuracies, color=['blue', 'red'])
    ax1.set_title('Precisión de Modelos')
    ax1.set_ylabel('Precisión')
    ax1.set_ylim(0, 1)

    ax2.bar(models, times, color=['blue', 'red'])
    ax2.set_title('Tiempo de Entrenamiento (s)')
    ax2.set_ylabel('Tiempo (segundos)')

    plt.tight_layout()
    plt.savefig('experiments/results/plots/training_metrics.png')
    plt.show()