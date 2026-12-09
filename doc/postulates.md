# The Postulates of Quantum Mechanics

Quantum computing rests on four postulates. Here they are stated for finite-dimensional systems, which is all we need: a qubit is a system with state space $\mathbb{C}^2$. The postulates correspond closely to the four ingredients of a quantum circuit: *prepare*, *apply gates*, *measure*, *combine qubits*.

## 1. State space

> An isolated physical system is associated with a complex vector space with an inner product (a Hilbert space). Its state is a **unit vector** in that space.

For a qubit, $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$ with $|\alpha|^2 + |\beta|^2 = 1$. Two vectors that differ by a global phase, $|\psi\rangle$ and $e^{i\gamma}|\psi\rangle$, describe the same physical state. The **relative** phase between $\alpha$ and $\beta$ does matter: $|+\rangle = (|0\rangle + |1\rangle)/\sqrt2$ and $|-\rangle = (|0\rangle - |1\rangle)/\sqrt2$ are different states, and can be told apart by a measurement.

If the state of the system is not known exactly (a statistical mixture), it is described by a density matrix instead, see [Density Matrices](density_matrix.md).

## 2. Evolution

> The evolution of a *closed* system is described by a **unitary** operator: $|\psi'\rangle = U|\psi\rangle$ with $U^\dagger U = I$.

Unitarity preserves the norm, so the new state is again a unit vector, and it makes every closed evolution **reversible**: $|\psi\rangle = U^\dagger|\psi'\rangle$. In continuous time, $U = e^{-iHt/\hbar}$ for a Hermitian operator $H$ (the Hamiltonian). The gates $X, Y, Z, H, S, T, \mathrm{CNOT}, \dots$ are all unitary matrices, see the table in [Basic Concepts](basic_concepts.md).

## 3. Measurement

> A measurement is described by operators $\{M_m\}$ with $\sum_m M_m^\dagger M_m = I$, one per possible outcome $m$. In the state $|\psi\rangle$ the outcome $m$ occurs with probability
> $$p(m) = \langle\psi|M_m^\dagger M_m|\psi\rangle,$$
> and the state after the measurement is $M_m|\psi\rangle/\sqrt{p(m)}$.

The probabilities sum to one precisely because $\sum_m M_m^\dagger M_m = I$.

**Projective measurements** are the special case $M_m = P_m$, with $P_m$ orthogonal projectors. They are the same thing as measuring an **observable**, a Hermitian operator $O = \sum_m \lambda_m P_m$: the possible results are the eigenvalues $\lambda_m$ and the expected value is

$$\langle O\rangle = \langle\psi|O|\psi\rangle .$$

**Example: measuring a qubit in the computational basis.** The projectors are $P_0 = |0\rangle\langle0|$ and $P_1 = |1\rangle\langle1|$. For $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$: $p(0) = |\alpha|^2$, $p(1) = |\beta|^2$ (the *Born rule*), and the state collapses to $|0\rangle$ or $|1\rangle$. This is the observable $Z$, with $\langle Z\rangle = |\alpha|^2 - |\beta|^2$.

**Measuring in another basis.** To measure $X$ one measures in the basis $\{|+\rangle, |-\rangle\}$. In a circuit this is a Hadamard followed by a standard measurement, because $H$ maps $|\pm\rangle$ to $|0\rangle, |1\rangle$. The state $|+\rangle$ gives the outcome $+1$ of $X$ with certainty, while the same state measured in the $Z$ basis gives $0$ or $1$ with probability $1/2$ each. Likewise $Y$ is measured with $S^\dagger$ followed by $H$. Measuring the three Pauli observables $X, Y, Z$ on many copies of a state is exactly how the state is reconstructed in the tomography example of [The Bloch Sphere](../notebooks/bloch_sphere.ipynb).

| Observable | Eigenvalue $+1$ | Eigenvalue $-1$ | Circuit before a $Z$-basis measurement |
|:---:|:---:|:---:|:---:|
| $Z$ | $\lvert 0\rangle$ | $\lvert 1\rangle$ | none |
| $X$ | $\lvert +\rangle$ | $\lvert -\rangle$ | $H$ |
| $Y$ | $\lvert +i\rangle$ | $\lvert -i\rangle$ | $S^\dagger$, then $H$ |

Two consequences worth remembering:

- **Collapse.** A repeated measurement of the same observable gives the same result. This is why one run gives a single bit and probabilities have to be estimated from many *shots*.
- **Incompatibility.** Observables whose operators do not commute (such as $X$ and $Z$) cannot both have definite values: a state with a certain $Z$ outcome has a completely random $X$ outcome.

## 4. Composite systems

> The state space of a composite system is the **tensor product** of the state spaces of its components. If the parts are in the states $|\psi_i\rangle$, the joint state is $|\psi_1\rangle\otimes|\psi_2\rangle\otimes\cdots$.

Two qubits live in $\mathbb{C}^2\otimes\mathbb{C}^2 = \mathbb{C}^4$, and $n$ qubits in a space of dimension $2^n$. Most vectors of the product space are **not** products of single-qubit states: these are the entangled states, see [Entanglement](entanglement.md). Qiskit orders the tensor factors from the highest qubit to qubit 0, so `q1 q0` is the string $|q_1q_0\rangle$ and $|01\rangle$ means qubit 0 is in $|1\rangle$.

## From the postulates to circuits

| Circuit element | Postulate |
|---|---|
| Initial state $\lvert 0\dots0\rangle$ | 1 (state) |
| Gates | 2 (unitary evolution) |
| Measurement | 3 (Born rule and collapse) |
| Several qubits | 4 (tensor product) |

Everything else in the notes, from teleportation to Shor's algorithm, is built by combining these four elements.

## References

- Nielsen, M. A., & Chuang, I. L. (2010). *Quantum Computation and Quantum Information*, section 2.2 (the postulates of quantum mechanics).
- de Wolf, R. (n.d.). [Quantum computing: A gentle introduction](https://homepages.cwi.nl/~rdewolf/qcnotes.pdf), chapter 1.
