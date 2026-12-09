# Density Matrices

A state vector $|\psi\rangle$ describes a system whose state is known exactly. The **density matrix** $\rho$ describes that case too, and in addition two situations a vector cannot handle: a *statistical mixture* of several possible states, and a *part* of a larger entangled system. It is the tool behind mixed states on the Bloch sphere, noise, and entanglement measures.

## Pure states

For a state vector, $\rho = |\psi\rangle\langle\psi|$. For $|+\rangle = (|0\rangle + |1\rangle)/\sqrt2$:

$$\rho_+ = \frac{1}{2}\begin{pmatrix}1&1\\1&1\end{pmatrix}.$$

The diagonal holds the probabilities of $0$ and $1$. The off-diagonal entries (the *coherences*) carry the relative phase, and they are what noise destroys.

## What makes a matrix a density matrix

A matrix $\rho$ is a valid state if

1. $\rho = \rho^\dagger$ (Hermitian),
2. $\rho \ge 0$ (all eigenvalues are non-negative),
3. $\mathrm{Tr}\,\rho = 1$.

The **purity** $\mathrm{Tr}\,\rho^2$ separates the two kinds of state: $\mathrm{Tr}\,\rho^2 = 1$ exactly for pure states, and for a qubit it is at least $1/2$.

## Mixed states

If the system is prepared in $|\psi_i\rangle$ with probability $p_i$,

$$\rho = \sum_i p_i\,|\psi_i\rangle\langle\psi_i| .$$

Flipping a fair coin to prepare $|0\rangle$ or $|1\rangle$ gives $\rho = \tfrac12(|0\rangle\langle0| + |1\rangle\langle1|) = I/2$, the **maximally mixed state**, with purity $1/2$. This is different from the superposition $|+\rangle$, which gives the same Z-basis statistics but has coherence.

A density matrix does not remember how it was prepared. A fair coin choosing between $|+\rangle$ and $|-\rangle$ gives

$$\tfrac12\big(|+\rangle\langle+| + |-\rangle\langle-|\big) = \frac{I}{2}$$

as well, and no measurement can tell the two preparations apart. The state vector formalism would treat them as different objects.

## The Bloch representation

Every qubit density matrix can be written as

$$\rho = \frac{1}{2}\big(I + x X + y Y + z Z\big), \qquad \vec r = (x,y,z) = \big(\mathrm{Tr}(\rho X), \mathrm{Tr}(\rho Y), \mathrm{Tr}(\rho Z)\big),$$

and $\rho \ge 0$ is equivalent to $|\vec r| \le 1$. So qubit states fill the **whole ball**: the surface $|\vec r| = 1$ is the pure states, the centre $\vec r = 0$ is $I/2$, and the purity is

$$\mathrm{Tr}\,\rho^2 = \frac{1 + |\vec r|^2}{2}.$$

For $\rho = 0.8\,|\psi\rangle\langle\psi| + 0.2\,\tfrac{I}{2}$ the Bloch vector is $0.8$ times that of $|\psi\rangle$. This is the picture used in [The Bloch Sphere](../notebooks/bloch_sphere.ipynb) for pure, mixed and partially mixed states.

## The postulates in density-matrix form

| Quantity | State vector | Density matrix |
|---|---|---|
| State | $\lvert\psi\rangle$ | $\rho$ |
| Evolution | $U\lvert\psi\rangle$ | $U\rho U^\dagger$ |
| Probability of outcome $m$ (projector $P_m$) | $\langle\psi\rvert P_m\lvert\psi\rangle$ | $\mathrm{Tr}(P_m\rho)$ |
| State after outcome $m$ | $P_m\lvert\psi\rangle/\sqrt{p_m}$ | $P_m\rho P_m/p_m$ |
| Expected value of $O$ | $\langle\psi\rvert O\lvert\psi\rangle$ | $\mathrm{Tr}(O\rho)$ |
| Overlap with a pure target $\lvert\phi\rangle$ (fidelity) | $\lvert\langle\phi\vert\psi\rangle\rvert^2$ | $\langle\phi\rvert\rho\lvert\phi\rangle$ |

## Subsystems and entanglement

The state of one part of a composite system is obtained by tracing out the rest. For the Bell state $|\Phi^+\rangle = (|00\rangle + |11\rangle)/\sqrt2$,

$$\rho_A = \mathrm{Tr}_B\,|\Phi^+\rangle\langle\Phi^+| = \frac{I}{2}.$$

The two-qubit state is pure (purity 1) but each qubit alone is maximally mixed (purity $1/2$). That is the signature of **entanglement**: the whole contains information that the parts do not. See [Entanglement](entanglement.md).

## Noise

Noise makes pure states mixed. The **depolarizing channel** with parameter $\lambda$ replaces the state by the maximally mixed one with probability $\lambda$:

$$\rho \mapsto (1-\lambda)\,\rho + \lambda\,\frac{I}{2},$$

which shrinks the Bloch vector by the factor $1-\lambda$. Starting from $|+\rangle$ with $\lambda = 0.3$ gives $\vec r = (0.7, 0, 0)$ and purity $(1 + 0.7^2)/2 = 0.745$. This is the model used in the noise simulation of the Bloch sphere notebook (`depolarizing_error` in Qiskit Aer).

## In Qiskit

```python
from qiskit import QuantumCircuit
from qiskit.quantum_info import DensityMatrix, Statevector, partial_trace

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)                                   # Bell state (|00> + |11>) / sqrt(2)

rho = DensityMatrix(Statevector(qc))
print(rho.purity())                           # 1.0: pure
rho_a = partial_trace(rho, [1])               # trace out qubit 1
print(rho_a.data)                             # [[0.5, 0], [0, 0.5]] = I/2
print(rho_a.purity())                         # 0.5: maximally mixed
```

## References

- Nielsen, M. A., & Chuang, I. L. (2010). *Quantum Computation and Quantum Information*, section 2.4 (the density operator).
- Rué, J., & Xambó-Descamps, S. (2011). [Mathematical essentials of quantum computing](https://web.mat.upc.edu/sebastia.xambo/QC/qc.pdf).
