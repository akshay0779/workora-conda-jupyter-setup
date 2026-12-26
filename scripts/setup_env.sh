#!/usr/bin/env bash
set -euo pipefail

ENV_NAME="${1:-ai-pipeline-env}"

echo "Checking Conda installation..."
conda --version

if conda env list | awk '{print $1}' | grep -qx "$ENV_NAME"; then
  echo "Updating existing Conda environment '$ENV_NAME'..."
  conda env update -n "$ENV_NAME" -f environment.yml --prune
else
  echo "Creating fresh Conda environment '$ENV_NAME'..."
  conda env create -f environment.yml
fi

echo "Registering Jupyter kernel '$ENV_NAME'..."
conda run -n "$ENV_NAME" python -m ipykernel install --user --name "$ENV_NAME" --display-name "Python ($ENV_NAME)"

echo "Verifying setup..."
conda run -n "$ENV_NAME" python scripts/verify_pipeline_env.py

echo "Done! Activate with: conda activate $ENV_NAME && jupyter lab"
