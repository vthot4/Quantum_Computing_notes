# Quantum Computing: Basic Concepts

A short map of the ideas used throughout these notes. Each section points to the notebook where it is worked out in code.

## Bits and qubits

A classical bit is either $0$ or $1$. A **qubit** is a two-level quantum system whose state is a unit vector in $\mathbb{C}^2$:

$$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle, \qquad |\alpha|^2 + |\beta|^2 = 1,$$

where $|0\rangle = \begin{pmatrix}1\\0\end{pmatrix}$ and $|1\rangle = \begin{pmatrix}0\\1\end{pmatrix}$ are the computational basis states and $\alpha,\beta\in\mathbb{C}$ are called **amplitudes**. Global phase has no observable effect, so $|\psi\rangle$ and $e^{i\gamma}|\psi\rangle$ describe the same state.

Background: [Complex arithmetic](../notebooks/complex_arithmetic.ipynb), [Linear algebra](../notebooks/linear_algebra.ipynb) and [Linear algebra theory](linear_algebra_quantum_computing.md).

## Superposition and measurement

A qubit in $\alpha|0\rangle + \beta|1\rangle$ is in a *superposition*, but it cannot be read out as such. Measuring in the computational basis gives

- $0$ with probability $|\alpha|^2$ and $1$ with probability $|\beta|^2$ (the **Born rule**),
- and the state **collapses** to the outcome: a second measurement of the same qubit repeats it.

So a single run yields one random bit. Probabilities are estimated by repeating the circuit many times (*shots*) and collecting counts. The formal statement is in [The Postulates of Quantum Mechanics](postulates.md); terms are collected in the [Glossary](glossary.md).

## The Bloch sphere

Up to global phase, every single-qubit pure state is

$$|\psi\rangle = \cos\tfrac{\theta}{2}|0\rangle + e^{i\varphi}\sin\tfrac{\theta}{2}|1\rangle,$$

a point on a sphere with polar angle $\theta$ and azimuth $\varphi$. $|0\rangle$ and $|1\rangle$ sit at the poles, $|\pm\rangle$ on the $x$ axis and $|\pm i\rangle$ on the $y$ axis. Mixed states lie inside the sphere. See [The Bloch sphere](../notebooks/bloch_sphere.ipynb).

## Several qubits

The state of $n$ qubits lives in a space of dimension $2^n$ and is built with the tensor product, for example $|01\rangle = |0\rangle\otimes|1\rangle$. A general 2-qubit state is

$$|\psi\rangle = c_{00}|00\rangle + c_{01}|01\rangle + c_{10}|10\rangle + c_{11}|11\rangle, \qquad \sum_{x}|c_x|^2 = 1.$$

Describing $n$ qubits takes $2^n$ amplitudes. That is why classical simulation gets expensive quickly (and why the simulators in these notebooks stay small). Qiskit orders bits **little-endian**: in the label `q2 q1 q0`, qubit 0 is the rightmost one.

## Entanglement

Some multi-qubit states cannot be written as a product of single-qubit states. The Bell state

$$|\Phi^+\rangle = \tfrac{1}{\sqrt{2}}\left(|00\rangle + |11\rangle\right)$$

is the standard example: each qubit alone gives random results, but the two results always agree. Entanglement is a resource for teleportation, superdense coding and many algorithms. It does **not** allow faster-than-light communication. More in [Entanglement](entanglement.md), and the violation of Bell's inequality is simulated in [Entanglement and the CHSH Inequality](../notebooks/chsh_bell_inequality.ipynb).

## Gates and circuits

Operations on qubits are **unitary** matrices $U$ ($U^\dagger U = I$), so they are reversible and preserve the norm. A circuit is a sequence of gates followed by measurements.

| Gate | Matrix | Effect |
|------|--------|--------|
| $X$ | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | bit flip, $\lvert 0\rangle \leftrightarrow \lvert 1\rangle$ |
| $Z$ | $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ | phase flip, $\lvert 1\rangle \to -\lvert 1\rangle$ |
| $Y$ | $\begin{pmatrix}0&-i\\i&0\end{pmatrix}$ | bit and phase flip |
| $H$ | $\tfrac{1}{\sqrt{2}}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ | $\lvert 0\rangle\to\lvert +\rangle$, $\lvert 1\rangle\to\lvert -\rangle$ |
| $S$, $T$ | $\mathrm{diag}(1, e^{i\pi/2})$, $\mathrm{diag}(1, e^{i\pi/4})$ | phase rotations |
| CNOT | $\lvert a,b\rangle \mapsto \lvert a, a\oplus b\rangle$ | flips the target if the control is $\lvert 1\rangle$ |

$H$ followed by CNOT turns $|00\rangle$ into $|\Phi^+\rangle$. Worked examples: [Basics of qubits, gates, and circuits](../notebooks/qubits_gates_circuits.ipynb).

## Interference

Amplitudes are complex numbers and add before squaring, so paths can **cancel** (destructive interference) or **reinforce** (constructive interference). Applying $H$ twice returns $|0\rangle$ exactly because the two paths to $|1\rangle$ have opposite sign. Quantum algorithms are designed so that wrong answers interfere destructively and the right one constructively.

## No-cloning

There is no unitary that copies an arbitrary unknown state, $|\psi\rangle|0\rangle \mapsto |\psi\rangle|\psi\rangle$. A state can be *moved* with teleportation, which consumes an entangled pair and two classical bits and destroys the original. See [Qiskit algorithms](../notebooks/qiskit_algorithms.ipynb).

## What the algorithms show

| Algorithm | Problem | Quantum vs classical queries | Notebook |
|-----------|---------|------------------------------|----------|
| Deutsch(-Jozsa) | constant or balanced function | 1 vs 2 (Deutsch); 1 vs $2^{n-1}+1$ (Deutsch–Jozsa, deterministic) | [Deutsch](../notebooks/deutsch_algorithm.ipynb), [Deutsch–Jozsa](../notebooks/deutsch_jozsa_bernstein_vazirani.ipynb) |
| Bernstein–Vazirani | hidden bit string $s$ in $f(x)=s\cdot x$ | 1 vs $n$ | [Bernstein–Vazirani](../notebooks/deutsch_jozsa_bernstein_vazirani.ipynb) |
| Simon | hidden XOR mask | $O(n)$ vs exponential | [Simon](../notebooks/simons_algorithm.ipynb) |
| Grover | unstructured search | $O(\sqrt{N})$ vs $O(N)$ | [Grover](../notebooks/grovers_algorithm.ipynb) |
| Counting, amplitude estimation | number of solutions, success probability to precision $\varepsilon$ | $O(1/\varepsilon)$ vs $O(1/\varepsilon^2)$ | [Quantum counting](../notebooks/quantum_counting.ipynb) |
| Shor | integer factoring | polynomial vs best known super-polynomial | [Shor](../notebooks/shors_algorithm.ipynb) |

Quantum computers are not simply "faster computers": the speedups come from specific problem structure, and for most tasks there is none.

## Noise

Real devices are noisy: gates are imperfect and qubits decohere, pushing pure states toward the interior of the Bloch sphere (the mixed states of [Density Matrices](density_matrix.md)). This limits circuit depth today and motivates error mitigation and error correction, treated in [Quantum Error Correction](error_correction.md) and in the notebook [Noise and Quantum Error Correction](../notebooks/error_correction_noise.ipynb). A depolarizing-noise simulation is also in [The Bloch sphere](../notebooks/bloch_sphere.ipynb).

## Where to go next

Start with the [Learning Path](learning_path.qmd) for a suggested order. The sources listed on the [home page](../index.qmd) cover these topics in depth; Nielsen & Chuang, *Quantum Computation and Quantum Information* (Cambridge University Press, 2010), is the standard reference. For what the speedups above really mean, see [Quantum Computing and Complexity](complexity.md).
