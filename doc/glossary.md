# Glossary

Short definitions of the terms used across the notes, with a pointer to where each one is developed.

**Amplitude.** The complex coefficient of a basis state in a superposition. Probabilities are the squared magnitudes of amplitudes. See [Basic Concepts](basic_concepts.md).

**Amplitude estimation.** Estimating the success probability $a = \sin^2\theta$ of a circuit by running phase estimation on its Grover operator. See [Quantum Counting and Amplitude Estimation](../notebooks/quantum_counting.ipynb).

**Ansatz.** The parameterized circuit family used by variational algorithms to prepare trial states. See [Variational Algorithms](../notebooks/variational_algorithms.ipynb).

**Backend.** The device, real or simulated, on which circuits run. A fake backend is a snapshot of a real device (connectivity, gates, error rates) that runs through a noisy simulator. See [Running on IBM Quantum Devices](../notebooks/ibm_quantum_devices.ipynb).

**Basis state.** One of the standard states $|0\rangle, |1\rangle$ of a qubit, or $|x\rangle$ for $x\in\{0,1\}^n$ for $n$ qubits (the *computational basis*).

**Bell state.** One of the four maximally entangled two-qubit states, such as $(|00\rangle + |11\rangle)/\sqrt2$. See [Entanglement](entanglement.md).

**Bloch sphere.** The unit sphere whose points are the pure states of one qubit; mixed states fill the interior. See [The Bloch Sphere](../notebooks/bloch_sphere.ipynb).

**Born rule.** The probability of a measurement outcome is the squared magnitude of the corresponding amplitude. See [Postulates](postulates.md).

**BQP.** The class of decision problems a quantum computer solves in polynomial time with bounded error. See [Quantum Computing and Complexity](complexity.md).

**Circuit.** A sequence of gates and measurements acting on qubits, usually drawn left to right.

**Coherence.** The off-diagonal entries of a density matrix, which carry relative phase. Noise destroys them.

**Collapse.** After a measurement the state is the one compatible with the outcome obtained; repeating the measurement gives the same result.

**Computational basis.** See *basis state*.

**Controlled gate.** A gate applied to a target qubit only when a control qubit is $|1\rangle$ (CNOT, controlled phase, ...).

**Counts.** The histogram of measurement results over many runs (*shots*) of a circuit.

**Coupling map.** The list of qubit pairs of a device on which a two-qubit gate can act directly. See [Running on IBM Quantum Devices](../notebooks/ibm_quantum_devices.ipynb).

**Decoherence.** The loss of coherence of a qubit through interaction with its environment. See [Density Matrices](density_matrix.md).

**Density matrix.** The operator $\rho$ describing pure states, statistical mixtures and parts of larger systems. See [Density Matrices](density_matrix.md).

**Depolarizing noise.** A noise model that replaces the state by the maximally mixed state with some probability.

**Dynamic circuit.** A circuit with mid-circuit measurements and gates controlled by their results. See [Quantum Communication](../notebooks/quantum_communication.ipynb).

**Entanglement.** A property of states of several qubits that cannot be written as a product of single-qubit states. See [Entanglement](entanglement.md).

**Error correction.** Encoding logical qubits redundantly in many physical qubits so that errors can be detected and undone without measuring the data. See [Quantum Error Correction](error_correction.md).

**Error mitigation.** Reducing the effect of noise on the results of short circuits by post-processing, at the cost of running more circuits. It does not protect the computation itself.

**Fidelity.** A measure of how close two states are; for a pure target $|\phi\rangle$ it is $\langle\phi|\rho|\phi\rangle$.

**Gate.** A unitary operation on one or more qubits.

**Global phase.** An overall factor $e^{i\gamma}$ multiplying a state. It has no observable effect.

**Hadamard gate.** The gate $H$ that maps $|0\rangle \mapsto |+\rangle$ and $|1\rangle \mapsto |-\rangle$.

**Hermitian.** A matrix equal to its conjugate transpose. Observables and density matrices are Hermitian. See [Linear Algebra Theory](linear_algebra_quantum_computing.md).

**ISA circuit.** A circuit written only with the native gates of a device and only on connected qubit pairs, ready to run. See [Running on IBM Quantum Devices](../notebooks/ibm_quantum_devices.ipynb).

**Little-endian.** The bit order used by Qiskit: qubit 0 is the least significant bit, and a printed bit string lists the highest qubit first.

**Logical qubit.** A qubit stored in the code space of several physical qubits, protected against some errors. See [Quantum Error Correction](error_correction.md).

**Maximally mixed state.** $I/2^n$, the state with no information. Purity $1/2^n$.

**Measurement.** The extraction of a classical result from a quantum state, described by the Born rule and collapse. See [Postulates](postulates.md).

**Mixed state.** A state that is not pure: a statistical mixture of pure states.

**No-cloning theorem.** No operation copies an arbitrary unknown quantum state. See [Basic Concepts](basic_concepts.md).

**Observable.** A Hermitian operator whose eigenvalues are the possible results of a measurement.

**Oracle.** A black-box unitary encoding a function $f$, $U_f|x\rangle|y\rangle = |x\rangle|y\oplus f(x)\rangle$. See [Deutsch–Jozsa and Bernstein–Vazirani](../notebooks/deutsch_jozsa_bernstein_vazirani.ipynb).

**Pauli matrices.** The matrices $X$, $Y$, $Z$ (and the identity), a basis of the $2\times2$ Hermitian matrices.

**Phase estimation (QPE).** The algorithm that estimates the eigenphase $\theta$ of a unitary. See [The Quantum Fourier Transform and Phase Estimation](../notebooks/qft_phase_estimation.ipynb).

**Phase kickback.** When a controlled operation acts on an eigenstate of the target, the eigenvalue appears as a phase on the control. The basis of phase estimation and of the oracle algorithms.

**Primitive.** The Qiskit interface to run circuits on a device: the Sampler returns measured bit strings and the Estimator returns expectation values. See [Running on IBM Quantum Devices](../notebooks/ibm_quantum_devices.ipynb).

**Pure state.** A state described by a single state vector; a density matrix with purity 1.

**Purity.** $\mathrm{Tr}\,\rho^2$; equal to 1 exactly for pure states.

**QAOA.** The quantum approximate optimization algorithm: alternating cost and mixer layers whose angles are optimized classically, used for combinatorial problems such as MaxCut. See [Variational Algorithms](../notebooks/variational_algorithms.ipynb).

**QFT.** The quantum Fourier transform. See [The Quantum Fourier Transform and Phase Estimation](../notebooks/qft_phase_estimation.ipynb).

**Quantum counting.** Estimating the number of solutions of a search problem by running phase estimation on the Grover operator. See [Quantum Counting and Amplitude Estimation](../notebooks/quantum_counting.ipynb).

**Qubit.** A two-level quantum system, the unit of quantum information.

**Readout error.** A measurement that reports the wrong value (a $0$ read as $1$ or the other way round). It can be partly undone by error mitigation. See [Noise and Quantum Error Correction](../notebooks/error_correction_noise.ipynb).

**Shots.** The number of times a circuit is run to estimate probabilities.

**Stabilizer.** A Pauli operator that leaves every state of an error-correcting code unchanged. Measuring the stabilizers gives the syndrome. See [Quantum Error Correction](error_correction.md).

**Superdense coding.** Sending two classical bits by transmitting one qubit of a previously shared Bell pair. See [Quantum Communication](../notebooks/quantum_communication.ipynb).

**Superposition.** A state that is a linear combination of basis states, $\alpha|0\rangle + \beta|1\rangle$.

**Syndrome.** The pattern of parity (stabilizer) measurements in an error-correcting code. It identifies the error without revealing the encoded state. See [Quantum Error Correction](error_correction.md).

**Teleportation.** A protocol that moves an unknown qubit state using a shared Bell pair and two classical bits. See [Quantum Communication](../notebooks/quantum_communication.ipynb).

**Tensor product.** The operation that builds the joint state space of several systems. See [Postulates](postulates.md).

**Tomography.** Reconstructing a state from measurement results in several bases. See [The Bloch Sphere](../notebooks/bloch_sphere.ipynb).

**Transpilation.** Rewriting an abstract circuit into the native gates and the connectivity of a particular device, optimizing it on the way. See [Running on IBM Quantum Devices](../notebooks/ibm_quantum_devices.ipynb).

**Unitary.** A matrix $U$ with $U^\dagger U = I$. Quantum gates are unitary, so they are reversible.

**Variational principle.** For every normalized state, $\langle\psi|H|\psi\rangle \ge E_0$, the lowest eigenvalue of $H$. It makes the energies reported by variational algorithms upper bounds. See [Variational Algorithms](../notebooks/variational_algorithms.ipynb).

**VQE.** The variational quantum eigensolver: a parameterized circuit prepares trial states and a classical optimizer minimizes their energy. See [Variational Algorithms](../notebooks/variational_algorithms.ipynb).
