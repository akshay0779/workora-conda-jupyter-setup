"""Verify the Conda virtual environment, Jupyter Lab tools, and sample data pipeline."""

from __future__ import annotations

import importlib
import os
import sys
from typing import Dict, List


REQUIRED_PACKAGES = [
    "jupyterlab",
    "ipykernel",
    "numpy",
    "pandas",
]


def check_packages(packages: List[str] | None = None) -> Dict[str, str]:
    """Import each required package and return a mapping of package -> version."""
    targets = packages or REQUIRED_PACKAGES
    versions: Dict[str, str] = {}
    for pkg in targets:
        mod = importlib.import_module(pkg)
        versions[pkg] = getattr(mod, "__version__", "installed")
    return versions


def run_sample_pipeline() -> Dict[str, float]:
    """Run a deterministic mini data pipeline using pandas and numpy."""
    import numpy as np
    import pandas as pd

    raw_records = [
        {"sample_id": "S1", "signal": 12.0, "noise": 1.5, "valid": True},
        {"sample_id": "S2", "signal": 18.0, "noise": 2.0, "valid": True},
        {"sample_id": "S3", "signal": None, "noise": 1.0, "valid": False},
        {"sample_id": "S4", "signal": 24.0, "noise": 3.0, "valid": True},
    ]
    df = pd.DataFrame(raw_records)
    clean_df = df[df["valid"]].dropna(subset=["signal", "noise"]).copy()
    clean_df["snr"] = clean_df["signal"] / clean_df["noise"]

    mean_snr = float(np.mean(clean_df["snr"].to_numpy()))
    max_signal = float(np.max(clean_df["signal"].to_numpy()))

    assert len(clean_df) == 3, f"Expected 3 valid rows, got {len(clean_df)}"
    assert np.isclose(mean_snr, (8.0 + 9.0 + 8.0) / 3.0)

    return {
        "valid_rows": float(len(clean_df)),
        "mean_snr": mean_snr,
        "max_signal": max_signal,
    }


def main() -> int:
    """Print environment diagnostics, package versions, and pipeline check results."""
    conda_env = os.environ.get("CONDA_DEFAULT_ENV", "not set")
    print(f"Python executable : {sys.executable}")
    print(f"Python version    : {sys.version.split()[0]}")
    print(f"CONDA_DEFAULT_ENV : {conda_env}")

    versions = check_packages()
    for pkg, ver in versions.items():
        print(f"Package {pkg:<10}: {ver}")

    summary = run_sample_pipeline()
    print(
        "Pipeline CHECK    : "
        f"valid_rows={int(summary['valid_rows'])}, "
        f"mean_snr={summary['mean_snr']:.4f}, "
        f"max_signal={summary['max_signal']:.1f}"
    )
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
