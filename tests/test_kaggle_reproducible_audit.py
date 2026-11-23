from pathlib import Path
import nbformat


def test_kaggle_reproducible_audit_notebook_is_valid_and_compiles():
    path = Path(__file__).parents[1] / "notebooks" / "02_kaggle_reproducible_audit.ipynb"
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
    assert code_cells, "Notebook must contain executable code cells"
    for index, cell in enumerate(notebook.cells):
        if cell.cell_type == "code":
            compile(cell.source, f"{path}:cell-{index}", "exec")


def test_kaggle_notebook_has_explicit_training_safety_gate():
    path = Path(__file__).parents[1] / "notebooks" / "02_kaggle_reproducible_audit.ipynb"
    notebook = nbformat.read(path, as_version=4)
    source = "\n".join(cell.source for cell in notebook.cells)
    assert "BLOCKED_PENDING_PROVENANCE_LABEL_AND_SPLIT_REVIEW" in source
    assert "SHA-256" in source
    assert "homology" in source.lower()
