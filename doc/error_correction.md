# Quantum Error Correction

Qubits are fragile: they interact with their surroundings (*decoherence*) and the gates that act on them are imperfect. Without protection, errors accumulate faster than a long computation can tolerate. Quantum error correction (QEC) is the set of techniques that make a computation reliable on unreliable hardware. The notebook [Noise and Quantum Error Correction](../notebooks/error_correction_noise.ipynb) works out the simplest example in code.

## Why it is not just "copy and vote"

Classical error correction stores bits redundantly and takes a majority vote. Two things make the quantum case harder:

- **No cloning.** An unknown state cannot be copied, so there is no "three copies of $|\psi\rangle$".
- **Measurement disturbs.** Reading the qubits to look for errors would collapse the superposition.

And errors are not just bit flips: a qubit can also suffer phase errors, and in general any small unitary or non-unitary disturbance.

## Errors are discretized

Every single-qubit error operator can be written as a combination of $I, X, Y, Z$. When we measure the error syndrome (see below), the continuous error is projected onto one of these Pauli errors, with a probability given by its weight in the combination. So a code that corrects the three Pauli errors on one qubit corrects *every* error on that qubit. It is enough to learn how to fight $X$ and $Z$, since $Y = iXZ$.

## Encoding information in a subspace

A **code** encodes $k$ *logical* qubits into $n$ *physical* qubits by choosing a $2^k$-dimensional **code space** inside the $2^n$-dimensional space, with the property that different single-qubit errors move the encoded states to *mutually orthogonal* subspaces. The error can then be identified by a measurement that does not reveal which logical state was stored.

The simplest example, the three-qubit bit-flip code, maps

$$a|0\rangle + b|1\rangle \;\mapsto\; a|000\rangle + b|111\rangle .$$

An $X$ error on one qubit leaves the code space, and the parities $q_0\oplus q_1$ and $q_1\oplus q_2$ (the **syndrome**) say which qubit was flipped without saying anything about $a$ and $b$. The code corrects one flip and fails when two flips happen at once, so its logical error probability is $3p^2 - 2p^3$, smaller than $p$ whenever $p < 1/2$.

A phase flip $Z$ is invisible to this code. Applying Hadamards turns phase errors into bit-flip errors, which gives the **phase-flip code**. Concatenating the two gives **Shor's nine-qubit code**, the first code that protects against an arbitrary error on a single qubit.

## Stabilizer codes

Most codes in practice are *stabilizer codes*. The code space is the set of states left unchanged by a group of commuting Pauli operators, the **stabilizers**. The three-qubit bit-flip code is stabilized by $Z_0Z_1$ and $Z_1Z_2$: measuring these two operators is exactly the syndrome measurement above. An error that anticommutes with some stabilizer flips its measured value, and the pattern of flipped stabilizers identifies the error. Well-known examples are the 5-qubit code, Steane's 7-qubit code and the **surface code**, which is built from local stabilizers on a two-dimensional grid of qubits and is a leading candidate for large devices because it only needs nearest-neighbour interactions.

## Fault tolerance and the threshold

Syndrome extraction uses gates, and gates are noisy too. A *fault-tolerant* design arranges the circuits so that a single faulty gate cannot spread into an uncorrectable error. The **threshold theorem** states that if the physical error rate per operation is below a constant threshold, then arbitrarily long quantum computations can be carried out reliably, with an overhead that grows only polylogarithmically with the size of the computation. Estimated thresholds depend on the code and on the noise model; for the surface code they are around one percent.

The price is the overhead. A single reliable *logical* qubit may need hundreds or thousands of physical qubits, depending on the physical error rate and on how long the computation is. This is why useful algorithms such as [Shor's](../notebooks/shors_algorithm.ipynb) at cryptographic sizes remain far out of reach for current devices.

## Error mitigation

While error-corrected machines are not available, **error mitigation** reduces the effect of noise on the *results* of short circuits, at the cost of running more circuits. Examples are inverting a calibrated readout-error matrix (shown in the notebook), zero-noise extrapolation (run at several amplified noise levels and extrapolate to zero) and probabilistic error cancellation. Mitigation does not scale to long computations the way correction does, but it is usable today.

## References

- Nielsen, M. A., & Chuang, I. L. (2010). *Quantum Computation and Quantum Information*, chapter 10.
- Gottesman, D. (1997). *Stabilizer codes and quantum error correction*. PhD thesis. https://arxiv.org/abs/quant-ph/9705052
- Preskill, J. (1998). Reliable quantum computers. *Proceedings of the Royal Society A*, 454, 385. https://arxiv.org/abs/quant-ph/9705031
- Fowler, A. G., et al. (2012). Surface codes: Towards practical large-scale quantum computation. *Physical Review A*, 86, 032324.
