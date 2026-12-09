# Quantum Computing and Complexity

"Quantum computers are faster" is not a precise statement. Complexity theory says *what* is faster, *by how much*, and *relative to what*. This page collects the vocabulary and the results behind the algorithms in these notes.

## Two ways of counting cost

- **Query (or oracle) complexity.** The input is a black box $f$ and we count how many times it is evaluated. Lower and upper bounds can often be *proved*. This is the setting of [Deutsch–Jozsa and Bernstein–Vazirani](../notebooks/deutsch_jozsa_bernstein_vazirani.ipynb), [Simon](../notebooks/simons_algorithm.ipynb) and [Grover](../notebooks/grovers_algorithm.ipynb).
- **Time (gate) complexity.** The input is an explicit instance, and we count elementary operations. For most problems the best classical algorithm is not *proved* optimal, so claims of speedup compare against the best algorithm known, or against a conjecture.

## Complexity classes

| Class | Meaning |
|---|---|
| **P** | solvable by a deterministic classical algorithm in polynomial time |
| **BPP** | solvable in polynomial time by a randomized classical algorithm that errs with probability at most $1/3$ |
| **NP** | solutions can be *checked* in polynomial time (for example, SAT, or finding a Hamiltonian cycle) |
| **BQP** | solvable in polynomial time by a quantum computer that errs with probability at most $1/3$ |
| **PSPACE** | solvable with polynomially bounded memory, with no limit on time |

The error probability $1/3$ is a convention: repeating the computation and taking a majority vote makes the error exponentially small, so any constant below $1/2$ defines the same class.

What is known: $\mathrm{P} \subseteq \mathrm{BPP} \subseteq \mathrm{BQP} \subseteq \mathrm{PSPACE}$. Whether any of the inclusions is strict is open, except that no proof separates BQP from P (a proof that BQP $\neq$ P would imply P $\neq$ PSPACE, a famous open problem). So a *proof* that quantum computers are faster than classical ones for a standard problem would settle open questions in classical complexity as well; the evidence is algorithmic, not a theorem.

## What quantum computers are believed to do well

- **Factoring and discrete logarithms are in BQP** ([Shor](../notebooks/shors_algorithm.ipynb)), but are not known to be in P or BPP. This is an exponential speedup over the best known classical algorithms. Factoring is not believed to be NP-complete, so this does not mean that quantum computers solve NP-hard problems.
- **Simulating quantum systems** (molecules, materials) is the problem quantum computers were first proposed for, and it is believed to be hard for classical computers in general. [Variational methods](../notebooks/variational_algorithms.ipynb) target the near term.
- **Unstructured search and counting** get a *quadratic* speedup: $O(\sqrt{N})$ queries instead of $\Theta(N)$ ([Grover](../notebooks/grovers_algorithm.ipynb), [quantum counting and amplitude estimation](../notebooks/quantum_counting.ipynb)). Bennett, Bernstein, Brassard and Vazirani proved that $\Omega(\sqrt{N})$ queries are necessary, so Grover's algorithm is optimal and *no* quantum algorithm can search an unstructured space exponentially faster.

## Oracle separations

For black-box problems the gaps are proven:

| Problem | Classical, deterministic | Classical, randomized | Quantum |
|---|---|---|---|
| Deutsch–Jozsa (constant or balanced) | $2^{n-1}+1$ queries | $O(1)$ (bounded error) | 1 query, exact |
| Bernstein–Vazirani (hidden string $s$) | $n$ | $n$ | 1 |
| Simon (hidden period $s$) | $2^{\Omega(n)}$ | $2^{\Omega(n)}$ | $O(n)$ |
| Unstructured search ($N$ items) | $N$ | $\Theta(N)$ | $\Theta(\sqrt{N})$ |

Read the table carefully. Deutsch–Jozsa is an exponential separation only against *deterministic* algorithms, because randomization already solves it with a constant number of queries; its value is conceptual. Bernstein–Vazirani and Simon separate quantum from *randomized* classical algorithms, and Simon's problem is the template that led to Shor's algorithm. And all of these are statements about a black box: they show what is possible *if* the function is only accessible through queries.

## Caveats

- **Quantum advantage is task-specific and moves.** Experiments with random circuits and with boson sampling have been designed so that reproducing their output distribution is believed to be very hard classically. Such claims are tied to a particular task and to the classical algorithms known at the time, and improved classical simulation methods have repeatedly narrowed the gap. These tasks also have little practical use so far.
- **Dequantization.** Some proposed exponential speedups for machine-learning tasks (for example recommendation systems) were matched by new classical algorithms (Tang, 2018) once the classical side was granted comparable data access. The lesson: the quantum advantage often depends on *how the data is accessed*.
- **Input and output.** Loading $N$ classical numbers into a quantum state generally costs time proportional to $N$ unless a special memory is available, which can cancel a speedup. And measuring returns only a few bits per run, so the answer must be encoded in a small outcome.
- **Noise.** Everything above assumes ideal operations. [Error correction](error_correction.md) makes the assumption realistic, at a large overhead.

## Summary of speedups seen in these notes

| Speedup | Where |
|---|---|
| Exponential (in queries or time) | Simon, Shor, simulation of quantum systems |
| Polynomial (quadratic) | Grover search, quantum counting, amplitude estimation |
| Constant or linear in queries | Deutsch, Deutsch–Jozsa and Bernstein–Vazirani (conceptual, in the oracle model) |
| None known | NP-complete problems in general |

## References

- Nielsen, M. A., & Chuang, I. L. (2010). *Quantum Computation and Quantum Information*, chapters 3 and 6.
- Bennett, C. H., Bernstein, E., Brassard, G., & Vazirani, U. (1997). Strengths and weaknesses of quantum computing. *SIAM Journal on Computing*, 26(5), 1510-1523.
- Bernstein, E., & Vazirani, U. (1997). Quantum complexity theory. *SIAM Journal on Computing*, 26(5), 1411-1473.
- Arute, F., et al. (2019). Quantum supremacy using a programmable superconducting processor. *Nature*, 574, 505-510.
- Tang, E. (2019). A quantum-inspired classical algorithm for recommendation systems. *STOC 2019*.
- Aaronson, S. (2008). The limits of quantum computers. *Scientific American*, 298(3), 62-69.
