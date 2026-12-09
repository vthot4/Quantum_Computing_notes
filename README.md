# Quantum Computing notes

### 👉 [vthot4.github.io/Quantum_Computing_notes](https://vthot4.github.io/Quantum_Computing_notes/)

Notebooks and notes on quantum computing, based on the Qiskit documentation. They are my way to explore, practice and deepen my understanding of the subject. I am not an expert: the goal is to work through the examples, improve them where possible and gradually get better. It is a work in progress, and I hope it is also useful to others learning alongside me.

The table of contents and the list of sources live on the [website](https://vthot4.github.io/Quantum_Computing_notes/) (source: [`index.qmd`](index.qmd)).

## Repository layout

| Path | Content |
|------|---------|
| `doc/` | Theory notes (Markdown) |
| `notebooks/` | Jupyter notebooks, published with their saved outputs |
| `scripts/` | Maintenance scripts |
| `index.qmd`, `_quarto.yml` | Website home page and configuration |

## Run the notebooks

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

More details (Windows, macOS, real hardware) in [`doc/install_qiskit.md`](doc/install_qiskit.md).

## Maintenance

- `python scripts/check_notebooks.py` runs every notebook from scratch and fails on errors, on code cells without saved output, or on saved errors (`--static` only checks the saved outputs). CI runs it on every push and pull request, and a failure blocks the deploy.
- `python scripts/shrink_notebook_images.py` reduces the PNG figures embedded in the notebooks. Run it after re-executing a notebook.
- `quarto render` builds the site into `_site/`. It does not execute the notebooks: Qiskit is not run when publishing, the saved outputs are used. `.github/workflows/deploy.yml` publishes it to GitHub Pages from `main`.
