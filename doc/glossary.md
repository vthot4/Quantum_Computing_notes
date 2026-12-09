# Glossary

Short definitions of the terms used across the notes, with a pointer to where each one is developed.

**Amplitude.** The complex coefficient of a basis state in a superposition. Probabilities are the squared magnitudes of amplitudes. See [Basic Concepts](basic_concepts.md).

**Basis state.** One of the standard states $|0\rangle, |1\rangle$ of a qubit, or $|x\rangle$ for $x\in\{0,1\}^n$ for $n$ qubits (the *computational basis*).

**Bell state.** One of the four maximally entangled two-qubit states, such as $(|00\rangle + |11\rangle)/\sqrt2$. See [Entanglement](entanglement.md).

**Bloch sphere.** The unit sphere whose points are the pure states of one qubit; mixed states fill the interior. See [The Bloch Sphere](../notebooks/bloch_sphere.ipynb).

**Born rule.** The probability of a measurement outcome is the squared magnitude of the corresponding amplitude. See [Postulates](postulates.md).

**Circuit.** A sequence of gates and measurements acting on qubits, usually drawn left to right.

**Coherence.** The off-diagonal entries of a density matrix, which carry relative phase. Noise destroys them.

**Collapse.** After a measurement the state is the one compatible with the outcome obtained; repeating the measurement gives the same result.

**Computational basis.** See *basis state*.

**Controlled gate.** A gate applied to a target qubit only when a control qubit is $|1\rangle$ (CNOT, controlled phase, ...).

**Counts.** The histogram of measurement results over many runs (*shots*) of a circuit.

**Decoherence.** The loss of coherence of a qubit through interaction with its environment. See [Density Matrices](density_matrix.md).

**Density matrix.** The operator $\rho$ describing pure states, statistical mixtures and parts of larger systems. See [Density Matrices](density_matrix.md).

**Depolarizing noise.** A noise model that replaces the state by the maximally mixed state with some probability.

**Entanglement.** A property of states of several qubits that cannot be written as a product of single-qubit states. See [Entanglement](entanglement.md).

**Fidelity.** A measure of how close two states are; for a pure target $|\phi\rangle$ it is $\langle\phi|\rho|\phi\rangle$.

**Gate.** A unitary operation on one or more qubits.

**Global phase.** An overall factor $e^{i\gamma}$ multiplying a state. It has no observable effect.

**Hadamard gate.** The gate $H$ that maps $|0\rangle \mapsto |+\rangle$ and $|1\rangle \mapsto |-\rangle$.

**Hermitian.** A matrix equal to its conjugate transpose. Observables and density matrices are Hermitian. See [Linear Algebra Theory](linear_algebra_quantum_computing.md).

**Little-endian.** The bit order used by Qiskit: qubit 0 is the least significant bit, and a printed bit string lists the highest qubit first.

**Maximally mixed state.** $I/2^n$, the state with no information. Purity $1/2^n$.

**Measurement.** The extraction of a classical result from a quantum state, described by the Born rule and collapse. See [Postulates](postulates.md).

**Mixed state.** A state that is not pure: a statistical mixture of pure states.

**No-cloning theorem.** No operation copies an arbitrary unknown quantum state. See [Basic Concepts](basic_concepts.md).

**Observable.** A Hermitian operator whose eigenvalues are the possible results of a measurement.

**Oracle.** A black-box unitary encoding a function $f$, $U_f|x\rangle|y\rangle = |x\rangle|y\oplus f(x)\rangle$. See [Deutsch–Jozsa and Bernstein–Vazirani](../notebooks/deutsch_jozsa_bernstein_vazirani.ipynb).

**Pauli matrices.** The matrices $X$, $Y$, $Z$ (and the identity), a basis of the $2\times2$ Hermitian matrices.

**Phase kickback.** When a controlled operation acts on an eigenstate of the target, the eigenvalue appears as a phase on the control. The basis of phase estimation and of the oracle algorithms.

**Phase estimation (QPE).** The algorithm that estimates the eigenphase $\theta$ of a unitary. See [The Quantum Fourier Transform and Phase Estimation](../notebooks/qft_phase_estimation.ipynb).

**Pure state.** A state described by a single state vector; a density matrix with purity 1.

**Purity.** $\mathrm{Tr}\,\rho^2$; equal to 1 exactly for pure states.

**QFT.** The quantum Fourier transform. See [The Quantum Fourier Transform and Phase Estimation](../notebooks/qft_phase_estimation.ipynb).

**Qubit.** A two-level quantum system, the unit of quantum information.

**Shots.** The number of times a circuit is run to estimate probabilities.

**Superposition.** A state that is a linear combination of basis states, $\alpha|0\rangle + \beta|1\rangle$.

**Tensor product.** The operation that builds the joint state space of several systems. See [Postulates](postulates.md).

**Tomography.** Reconstructing a state from measurement results in several bases. See [The Bloch Sphere](../notebooks/bloch_sphere.ipynb).

**Unitary.** A matrix $U$ with $U^\dagger U = I$. Quantum gates are unitary, so they are reversible.
