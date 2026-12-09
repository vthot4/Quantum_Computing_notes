# Install Qiskit

The notebooks in this repository are tested with the exact versions listed in [`requirements.txt`](https://github.com/vthot4/Quantum_Computing_notes/blob/main/requirements.txt) (Python 3.12). Qiskit changes its API between releases, so installing the pinned versions avoids errors such as the removed `qiskit.ignis` module or `QuantumCircuit.c_if`.

## 1. Get the code

```bash
git clone https://github.com/vthot4/Quantum_Computing_notes.git
cd Quantum_Computing_notes
```

## 2. Create a virtual environment and install the dependencies

### Linux (Ubuntu) and macOS

On Ubuntu, make sure Python's venv module is available first: `sudo apt install python3-venv`.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Windows (PowerShell)

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 3. Open the notebooks

```bash
jupyter lab
```

Choose the `.venv` Python as the kernel and open any file in `notebooks/`.

## Optional: Google Colab

No installation is needed: every notebook has an *Open in Colab* badge. Its first cell installs the pinned Qiskit packages from [`requirements-qiskit.txt`](https://github.com/vthot4/Quantum_Computing_notes/blob/main/requirements-qiskit.txt) when it detects Colab (numpy and matplotlib are already there).

## Real hardware

The notebook [Running on IBM Quantum Devices](../notebooks/ibm_quantum_devices.ipynb) runs on fake (simulated) devices, so it needs no account, and shows which lines change to use a real IBM Quantum device. The package it relies on, `qiskit-ibm-runtime`, is part of the pinned requirements. Everything else in the notes runs on local simulators.

## Reference

- <https://quantum.cloud.ibm.com/docs/en/qiskit/install-qiskit>
