from pathlib import Path
import json

import nbformat


def test_data_audit_notebook_is_valid_and_code_cells_compile():
    path = Path(__file__).parents[1] / "notebooks" / "01_data_audit.ipynb"
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    for index, cell in enumerate(notebook.cells):
        if cell.cell_type == "code":
            compile(cell.source, f"{path}:cell-{index}", "exec")


def test_ecoli_split_audit_notebook_is_valid_and_code_cells_compile():
    path = Path(__file__).parents[1] / "notebooks" / "03_ecoli_train_validation_audit.ipynb"
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    for index, cell in enumerate(notebook.cells):
        if cell.cell_type == "code":
            compile(cell.source, f"{path}:cell-{index}", "exec")
