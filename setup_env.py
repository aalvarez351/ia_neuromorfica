#!/usr/bin/env python3
"""
Script to set up virtual environment for the project.
"""
import subprocess
import sys
import os

def run_command(command):
    """Run a shell command."""
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        sys.exit(1)
    return result.stdout

def main():
    print("Setting up virtual environment...")

    # Create venv
    run_command("python -m venv venv")

    # Activate and install requirements
    if os.name == 'nt':  # Windows
        pip_path = "venv\\Scripts\\pip"
        python_path = "venv\\Scripts\\python"
    else:  # Unix
        pip_path = "venv/bin/pip"
        python_path = "venv/bin/python"

    run_command(f"{pip_path} install --upgrade pip")
    run_command(f"{pip_path} install -r requirements.txt")

    print("Environment setup complete.")
    print(f"Activate with: {python_path} (or source venv/bin/activate on Unix)")

if __name__ == "__main__":
    main()