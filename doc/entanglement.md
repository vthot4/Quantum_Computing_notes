# Entanglement

## Product and entangled states

Two qubits are in a **product state** if the joint state factorizes, $|\psi\rangle = |a\rangle\otimes|b\rangle$. Each qubit then has its own state vector. A state that cannot be factorized is **entangled**.

A two-qubit pure state $|\psi\rangle = c_{00}|00\rangle + c_{01}|01\rangle + c_{10}|10\rangle + c_{11}|11\rangle$ is a product state if and only if

$$c_{00}c_{11} - c_{01}c_{10} = 0,$$

the determinant of the $2\times2$ matrix of coefficients. For example $|+\rangle|0\rangle = \tfrac{1}{\sqrt2}(|00\rangle + |10\rangle)$ has $c_{00}c_{11} - c_{01}c_{10} = 0$, while $\tfrac{1}{\sqrt2}(|00\rangle + |11\rangle)$ has $\tfrac12 \ne 0$.

## Bell states

The four maximally entangled two-qubit states are the **Bell states**:

$$|\Phi^\pm\rangle = \frac{|00\rangle \pm |11\rangle}{\sqrt2}, \qquad |\Psi^\pm\rangle = \frac{|01\rangle \pm |10\rangle}{\sqrt2}.$$

They form an orthonormal basis of the two-qubit space. $|\Phi^+\rangle$ is prepared by a Hadamard on qubit 0 followed by a CNOT with qubit 0 as control, starting from $|00\rangle$. The other three follow by applying $Z$, $X$ or $XZ$ to one of the qubits.

For $|\Phi^+\rangle$:

- Measuring both qubits in the $Z$ basis gives $00$ or $11$, each with probability $1/2$: **individually random, always equal**.
- The same holds in the $X$ basis. The correlation is not "both qubits secretly were 0 or 1 all along" (that would not survive the $X$-basis result), which is what the Bell inequality below makes precise.
- Each qubit alone is in the maximally mixed state $I/2$ (see [Density Matrices](density_matrix.md)): the pair is in a pure state, yet neither part has a state of its own.

## Measuring entanglement

For a pure state of two qubits, tracing out one of them gives the reduced state $\rho_A$. The **entanglement entropy**

$$S(\rho_A) = -\mathrm{Tr}\,\rho_A\log_2\rho_A$$

is $0$ for product states and $1$ for a Bell state (one *ebit*). It is $0 \le S \le 1$ for any two-qubit pure state and zero precisely when the state is a product state.

## What entanglement does not do

Entanglement creates correlations, but it does **not** let Alice send information to Bob. Whatever measurement Alice chooses, Bob's outcomes taken alone still look uniformly random: the statistics of Bob's qubit are $I/2$ regardless. The correlations only appear when the two lists of results are brought together, and that needs an ordinary classical channel. This is the *no-signalling* property, and it is why teleportation needs two classical bits.

## Bell's inequality (CHSH)

Could the correlations be explained by shared pre-agreed instructions ("local hidden variables") carried by each particle? Suppose Alice picks one of two settings $A_0, A_1$ and Bob one of $B_0, B_1$, each measurement giving $\pm1$. If outcomes are determined in advance by local hidden variables, then

$$S = \langle A_0B_0\rangle + \langle A_0B_1\rangle + \langle A_1B_0\rangle - \langle A_1B_1\rangle$$

satisfies $|S| \le 2$ (the CHSH inequality). Quantum mechanics allows up to $|S| = 2\sqrt2 \approx 2.83$ (Tsirelson's bound), reached by $|\Phi^+\rangle$ with well-chosen measurement angles. Experiments confirm the quantum value, with the first loophole-free tests reported in 2015, and the 2022 Nobel Prize in Physics recognized this line of work (Aspect, Clauser and Zeilinger).

The notebook [Entanglement and the CHSH Inequality](../notebooks/chsh_bell_inequality.ipynb) computes both bounds and measures $S$ on a simulated Bell pair.

## Uses

| Protocol | What entanglement provides |
|---|---|
| Teleportation | moves an unknown qubit state using a Bell pair and two classical bits ([Quantum Communication](../notebooks/quantum_communication.ipynb), [Bloch sphere](../notebooks/bloch_sphere.ipynb)) |
| Superdense coding | sends two classical bits by transmitting one qubit of a shared Bell pair ([Quantum Communication](../notebooks/quantum_communication.ipynb)) |
| Quantum key distribution (E91) | uses the violation of Bell's inequality to certify a secret key |
| Quantum algorithms | most speedups rely on entangled intermediate states, as in [Shor's algorithm](../notebooks/shors_algorithm.ipynb) |

## Beyond two qubits

With three qubits there are different kinds of entanglement. The GHZ state $(|000\rangle + |111\rangle)/\sqrt2$ is prepared with one Hadamard and two CNOTs. Measuring any one qubit collapses all three to the same value. Classifying multipartite entanglement is much more intricate than the two-qubit case, where a single number is enough.

## References

- Nielsen, M. A., & Chuang, I. L. (2010). *Quantum Computation and Quantum Information*, sections 1.3.6, 2.3 and 2.6.
- Clauser, J. F., Horne, M. A., Shimony, A., & Holt, R. A. (1969). Proposed experiment to test local hidden-variable theories. *Physical Review Letters*, 23.
- Hensen, B., et al. (2015). Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres. *Nature*, 526.
