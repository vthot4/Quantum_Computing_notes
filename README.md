# Quantum Computing notes

### 👉 [vthot4.github.io/Quantum_Computing_notes](https://vthot4.github.io/Quantum_Computing_notes/)

Notebooks and notes on quantum computing, with the examples written in Qiskit. They are my way to explore, practice and deepen my understanding of the subject. I am not an expert: the goal is to work through the examples, improve them where possible and gradually get better. It is a work in progress, and I hope it is also useful to others learning alongside me.

The table of contents and the list of sources live on the [website](https://vthot4.github.io/Quantum_Computing_notes/) (source: [`index.qmd`](index.qmd)). If you are new to the subject, start with the [learning path](https://vthot4.github.io/Quantum_Computing_notes/doc/learning_path.html).

## Repository layout

| Path | Content |
|------|---------|
| `doc/` | Theory notes (Markdown) |
| `notebooks/` | Jupyter notebooks, published with their saved outputs |
| `scripts/` | Maintenance scripts |
| `requirements.txt`, `requirements-qiskit.txt` | Pinned dependencies (all of them / only the Qiskit packages, used by Colab) |
| `LICENSE`, `LICENSE-CONTENT` | MIT (code) and CC BY 4.0 (text and notebooks) |
| `index.qmd`, `_quarto.yml` | Website home page and configuration |

## Run the notebooks

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

More details (Windows, macOS, real hardware) in [`doc/install_qiskit.md`](doc/install_qiskit.md). Every notebook also has an *Open in Colab* badge; on Colab it installs the Qiskit packages from [`requirements-qiskit.txt`](requirements-qiskit.txt) by itself.

## Maintenance

- `python scripts/check_notebooks.py` runs every notebook from scratch and fails on errors, on code cells without saved output, or on saved errors (`--static` only checks the saved outputs). CI runs it on every push and pull request, and a failure blocks the deploy.
- `python scripts/shrink_notebook_images.py` reduces the PNG figures embedded in the notebooks. Run it after re-executing a notebook.
- `quarto render` builds the site into `_site/`. It does not execute the notebooks: Qiskit is not run when publishing, the saved outputs are used. `.github/workflows/deploy.yml` publishes it to GitHub Pages from `main`.
- **Adding a notebook:** start from the structure of the existing ones (title, *Open in Colab* badge and hidden install cell, objectives and prerequisites, content, summary, three exercises with folded solutions that `assert` their result, references). Run `scripts/check_notebooks.py` on it and `scripts/shrink_notebook_images.py`, then add it to `index.qmd`, `_quarto.yml` (sidebar), `doc/learning_path.qmd` (a box in the inline SVG diagram and a row in the table) and the glossary if it introduces new terms.

## License and attribution

- **Code** (the scripts in `scripts/`, the CI workflows and configuration): [MIT](LICENSE).
- **Text, figures and notebooks**: [Creative Commons Attribution 4.0](LICENSE-CONTENT) (CC BY 4.0).
- The text is written in my own words. The ideas and algorithms follow the books, papers and documentation listed in the sources of the [website](https://vthot4.github.io/Quantum_Computing_notes/) and in the references of each notebook, in particular the [Qiskit documentation](https://quantum.cloud.ibm.com/docs) (its code is Apache-2.0 and its text CC BY-SA 4.0) and IBM Quantum Learning. The code uses the public Qiskit API. If you find text that should be credited or removed, please open an issue.
