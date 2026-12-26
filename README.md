# [Day 1] Conda & Jupyter Notebook Setup — Workora AI Internship (Task 1)

This repository completes **Day 1 · Task 1: Conda & Jupyter Notebook setup** for the Artificial Intelligence track. It provides a reproducible Conda environment (`ai-pipeline-env`), setup scripts, environment verification checks, and a starter Jupyter Lab data-pipeline notebook.

## Project Structure
- `environment.yml` — Conda environment specification (`python=3.12`, `jupyterlab`, `ipykernel`, `numpy`, `pandas`).
- `scripts/setup_env.ps1` — Windows PowerShell script to create the Conda environment and register the Jupyter kernel.
- `scripts/setup_env.sh` — macOS/Linux Bash script to create the Conda environment and register the Jupyter kernel.
- `scripts/verify_pipeline_env.py` — Verifies the active Conda/Python environment, installed data-pipeline packages, and runs a sample pipeline check.
- `notebooks/01_data_pipeline_starter.ipynb` — Starter Jupyter Lab notebook demonstrating environment inspection and a clean ingest → transform → summarize data pipeline.
- `tests/test_project.py` — Unit tests validating `environment.yml`, notebook structure/syntax, and pipeline helper logic.

---

## How to Run It

### 1. Install Conda (Miniconda)
If Conda is not already installed:

- **Windows (PowerShell):**
  ```powershell
  winget install --id Anaconda.Miniconda3 --exact
  ```
  Restart your terminal (or open **Anaconda Prompt**) so `conda` is on your `PATH`.

- **macOS / Linux:**
  Download and run the installer from [Miniconda Documentation](https://docs.anaconda.com/miniconda/).

Verify Conda is available and configured to use `conda-forge`:
```bash
conda --version
conda config --system --add channels conda-forge
conda config --system --remove channels defaults
```

### 2. Create and Activate the Fresh Virtual Environment
Clone this repository and create the environment from `environment.yml`:
```bash
git clone https://github.com/akshay0779/workora-conda-jupyter-setup.git
cd workora-conda-jupyter-setup

conda env create -f environment.yml
conda activate ai-pipeline-env
```

Register the environment as a Jupyter kernel:
```bash
python -m ipykernel install --user --name ai-pipeline-env --display-name "Python (ai-pipeline-env)"
```

*(Or run the automated script: `.\scripts\setup_env.ps1` on Windows, `bash scripts/setup_env.sh` on macOS/Linux.)*

### 3. Verify the Environment & Data Pipeline
```bash
python scripts/verify_pipeline_env.py
python -m unittest discover -s tests -v
```

### 4. Boot Jupyter Lab
```bash
conda activate ai-pipeline-env
jupyter lab
```
Open `notebooks/01_data_pipeline_starter.ipynb` in Jupyter Lab, select the **Python (ai-pipeline-env)** kernel, and run all cells.
