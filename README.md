# Ising annealing control threshold

**How much control does it take for one pinned spin to orient an entire chain?**

Take a ferromagnetic chain with every bond between 1 and 2. A field on the first spin selects the all-up ground state. Start with all spins pointing along the transverse field. At each instant the strongest transverse field can be at most $`R`$ times the weakest.

**A factor of two is enough for linear-time preparation. Any fixed smaller range can require exponential time.** The slow example has only two uniform stretches, weak bonds followed by strong ones.

| Available contrast | Best worst-case minimum gap | Time for all-up probability at least 2/3 |
| --- | --- | --- |
| $`1\le R\lt2`$ | $`\Theta_R((R/2)^{n/4})`$ | $`(2/R)^{n/4}`$ up to polynomial factors |
| $`R=2`$ | $`\Theta(1/n)`$ | $`\Theta(n)`$ |
| $`R\gt2`$ | $`\Theta_R(1)`$ | $`\Theta(n)`$ |

Each row is for fixed $`R`$ as the length $`n`$ grows. The two columns optimize different quantities. The [gap theorem](science/gap.md) allows every continuous path under the amplitude and contrast constraints. The [time theorem](science/model.md) concerns closed-system monotone sweeps with bounded first and second derivatives in **rescaled time**, and a lower bound on the overall energy scale. The controller may know the individual bonds.

## Why the far end matters

On the difficult chain, the strong half starts to order while the weak half still screens the pin. The [last spin](science/obstruction.md) stays nearly unbiased over an exponentially long range of sweep durations. Getting the whole string right requires getting that spin right too.

For a concrete check, take 24 spins and run two smooth sweeps for the same 160 time units. The [computed bounds](verification/README.md) put all-up probability below 0.502 with a uniform drive and above 0.917 with a twofold range. These finite results illustrate the effect. The proofs cover whole families of chains.

## Reading routes

- [Scientific account](science/README.md) gives the two optimization problems, the proofs and their physical interpretation.
- [Merging dimers](science/contraction.md) shows how a classical reduction can keep the answer and change the preparation time exponentially.
- [Learning map](learning/MILESTONES.md) and [reading bridge](learning/BRIDGE.md) connect spin physics to the analysis.
- [Related work](references/RELATED_WORK.md) separates known results on disorder and moving fronts from the control threshold. [Bibliography](references/references.bib) and [file guide](llms.txt) provide source pointers.

## Reproduce the finite checks

With Python, NumPy and SciPy installed, run

```sh
OPENBLAS_NUM_THREADS=1 python3 verification/verify.py
```

The [verification guide](verification/README.md) gives versions, expected results and scope. No hardware data are needed.

The optimum classical string is known from the outset. The resource measured here is the time to **prepare** it with the specified Hamiltonian. Arbitrary pulses, extra longitudinal fields and open-system relaxation fall outside the time theorem.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
