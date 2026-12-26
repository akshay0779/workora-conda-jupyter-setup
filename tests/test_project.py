"""Unit tests for the Conda & Jupyter Notebook setup project."""

from __future__ import annotations

import ast
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class TestCondaJupyterProject(unittest.TestCase):
    """Validate project configuration, notebook syntax, and verification script."""

    def test_required_files_exist(self) -> None:
        expected = [
            ROOT / "README.md",
            ROOT / "environment.yml",
            ROOT / "scripts" / "setup_env.ps1",
            ROOT / "scripts" / "setup_env.sh",
            ROOT / "scripts" / "verify_pipeline_env.py",
            ROOT / "notebooks" / "01_data_pipeline_starter.ipynb",
        ]
        for path in expected:
            self.assertTrue(path.exists(), f"Missing expected file: {path}")

    def test_environment_yml_contains_core_packages(self) -> None:
        content = (ROOT / "environment.yml").read_text(encoding="utf-8")
        for token in ["name: ai-pipeline-env", "jupyterlab", "ipykernel", "numpy", "pandas"]:
            self.assertIn(token, content)

    def test_notebook_is_valid_json_and_python_syntax(self) -> None:
        nb_path = ROOT / "notebooks" / "01_data_pipeline_starter.ipynb"
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
        self.assertEqual(nb.get("nbformat"), 4)
        code_cells = [c for c in nb.get("cells", []) if c.get("cell_type") == "code"]
        self.assertGreaterEqual(len(code_cells), 3)
        for idx, cell in enumerate(code_cells):
            source = "".join(cell.get("source", []))
            ast.parse(source, filename=f"cell_{idx}")

    def test_readme_documents_run_steps(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for phrase in ["conda env create", "conda activate", "jupyter lab", "verify_pipeline_env.py"]:
            self.assertIn(phrase, readme)


if __name__ == "__main__":
    unittest.main()
