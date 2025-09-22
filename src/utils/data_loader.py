from sklearn.datasets import load_digits
import numpy as np
import os

def load_mnist_digits():
    """
    Load MNIST digits dataset.
    """
    digits = load_digits()
    X = digits.data
    y = digits.target
    return X, y

def save_processed_data(X, y, filepath):
    """
    Save processed data to file.
    """
    np.savez(filepath, X=X, y=y)

def load_processed_data(filepath):
    """
    Load processed data from file.
    """
    data = np.load(filepath)
    return data['X'], data['y']