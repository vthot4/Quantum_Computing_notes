#!/usr/bin/env python3
"""Check that the notebooks are publishable.

For every notebook in notebooks/ (or the paths given on the command line):

1. Saved outputs: no cell stores an error and no non-empty code cell is
   unexecuted. The site is built from the saved outputs, so this is what
   readers see.
2. Fresh run: the notebook executes top to bottom without errors
   (skipped with --static). The result is discarded, files are not modified.

Exit status is 1 if any notebook fails.
"""
import argparse
import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parent.parent


def check_saved_outputs(nb):
    problems = []
    for i, cell in enumerate(nb.cells):
        if cell.cell_type != "code":
            continue
        if cell.source.strip() and cell.execution_count is None:
            problems.append(f"cell {i}: code was never executed (no saved output)")
        for out in cell.outputs:
            if out.output_type == "error":
                problems.append(f"cell {i}: saved error {out.ename}: {out.evalue}")
    return problems


def run_notebook(path, nb):
    from nbclient import NotebookClient
    from nbclient.exceptions import CellExecutionError

    client = NotebookClient(
        nb,
        timeout=600,
        kernel_name="python3",
        resources={"metadata": {"path": str(path.parent)}},
    )
    try:
        client.execute()
    except CellExecutionError as err:
        return [f"execution failed: {err.ename}: {err.evalue}"]
    return []


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("notebooks", nargs="*", type=Path)
    parser.add_argument("--static", action="store_true", help="only check saved outputs")
    args = parser.parse_args()

    paths = args.notebooks or sorted((ROOT / "notebooks").glob("*.ipynb"))
    failed = False
    for path in paths:
        nb = nbformat.read(path, as_version=4)
        problems = check_saved_outputs(nb)
        if not args.static:
            problems += run_notebook(path, nb)
        status = "FAIL" if problems else "ok"
        print(f"{status:4} {path}")
        for problem in problems:
            print(f"       {problem}")
        failed |= bool(problems)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
