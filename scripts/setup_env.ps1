param(
    [string]$EnvName = "ai-pipeline-env"
)

$ErrorActionPreference = "Stop"

Write-Host "Checking Conda installation..."
conda --version

$existingEnvs = conda env list --json | ConvertFrom-Json
$envExists = $existingEnvs.envs | Where-Object { (Split-Path $_ -Leaf) -eq $EnvName }

if ($envExists) {
    Write-Host "Updating existing Conda environment '$EnvName'..."
    conda env update -n $EnvName -f environment.yml --prune
} else {
    Write-Host "Creating fresh Conda environment '$EnvName'..."
    conda env create -f environment.yml
}

Write-Host "Registering Jupyter kernel '$EnvName'..."
conda run -n $EnvName python -m ipykernel install --user --name $EnvName --display-name "Python ($EnvName)"

Write-Host "Verifying setup..."
conda run -n $EnvName python scripts/verify_pipeline_env.py

Write-Host "Done! Activate with: conda activate $EnvName ; jupyter lab"
