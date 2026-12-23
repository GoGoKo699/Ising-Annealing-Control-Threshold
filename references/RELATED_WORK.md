# Ising chains, moving fronts and annealing time

[Main results](../README.md) · [Scientific account](../science/README.md) · [BibTeX](references.bib)

The [model](../science/model.md) asks how much **simultaneous field contrast** is necessary to prepare a specified orientation in a pinned chain. The bonds may be arranged adversarially. The spectral result covers continuous paths. The time result requires monotonicity, bounded derivatives in rescaled time and a lower bound on the overall energy scale.

## The pin changes the question

The fermion solution of spin chains goes back to [Lieb, Schultz and Mattis](https://doi.org/10.1016/0003-4916(61)90115-4). [Campostrini, Pelissetto and Vicari](https://arxiv.org/abs/1507.08391), Section 3, show how to incorporate boundary fields in a quadratic fermion calculation. [Juhász](https://arxiv.org/abs/2206.11575) bounds the lowest excitation of open transverse-field chains with arbitrary couplings and fields using random walks. The [mode calculation](../science/modes.md) here keeps the end field that selects one orientation. Its rectangular matrix has one extra column. The unpaired direction carries the signal from the left boundary to the final spin.

[Reichardt](https://doi.org/10.1145/1007352.1007428) identified an exponentially small gap in a ferromagnetic chain with alternating heavy and light sectors. [Mishra, Albash and Lidar](https://arxiv.org/abs/1801.05511), Section II, describe this unpinned model and study its finite-temperature performance. Both aligned strings minimize its classical energy. With a pin, ordering the strong side in the wrong direction counts as failure even when there are no domain walls. The [dynamical obstruction](../science/obstruction.md) tests the orientation directly.

## Spatial control

[Dziarmaga and Rams](https://arxiv.org/abs/0904.0115) studied the velocity of a moving critical point. [Rams, Mohseni and del Campo](https://arxiv.org/abs/1606.07740) and [Mohseni, Strumpfer and Rams](https://arxiv.org/abs/1804.11037) developed inhomogeneous protocols for disordered chains. The [gap theorem](../science/gap.md) uses this established front idea. It supplies an explicit path independent of the bond values and proves a matching upper bound on the best guaranteed gap even when the controller knows them. A front that works spectrally need not obey the time theorem's derivative bounds.

[Knysh, Plamadeala and Venturelli](https://arxiv.org/abs/2006.12731), Eq. (8) and Fig. 2, tune embedding parameters to balance disorder. [Juhász and Roósz](https://arxiv.org/abs/2309.12827) use the same interior rule as the informed schedule here, matching each transverse-field weight to the next bond, immediately after Eq. (9). Their analysis concerns defect density for random couplings. [Juhász](https://arxiv.org/abs/2505.20204) and [Kovács, Shah and Juhász](https://arxiv.org/abs/2610.11411) analyze how defects arise as spin clusters join. A small density of defects can coexist with a low probability of a completely correct chain. The present guarantee controls the probability of the entire pinned string uniformly over bounded bond sequences.

## Time allocation and fidelity

Linear time has precedents. [Wu, Nanduri and Rabitz](https://arxiv.org/abs/1409.1622) found a defect-suppression crossover at a duration proportional to the clean chain length. For zero-temperature Ising sampling, [Wild and collaborators](https://arxiv.org/abs/2109.03007), Figs. 2–4 and Eq. (15), reported linear fixed-fidelity scaling on two paths in an extended Hamiltonian family. [Kou and collaborators](https://arxiv.org/abs/2601.21435) accelerate the parts of a quench away from criticality while studying defect scaling. Here the [linear-time construction](../science/linear-time.md) bounds the total error from all modes for arbitrary allowed couplings and checks the first two derivatives of the clock.

[Jansen, Ruskai and Seiler](https://arxiv.org/abs/quant-ph/0603175) give adiabatic error bounds with explicit gap dependence. [Guo and An](https://arxiv.org/abs/2512.10329), Theorem 5, obtain inverse-gap scaling for power-law schedules under a condition on the measure of the small-gap region. Their Eq. (18) also retains Hamiltonian norm factors. Applying an operator-norm bound to a single-particle subspace leaves a further question of how errors accumulate across modes. The [transport estimate](../science/transport.md) handles the exponentially small gap by exploiting relative changes of the individual path couplings. At the threshold the proof instead counts low-energy modes and controls the Frobenius norm of the projector error.

An exponentially small gap by itself gives no exponential lower bound on preparation time. [Arezzo, Thengil and Santoro](https://doi.org/10.1103/wwqn-c9cb) found a nonadiabatic bypass in a frustrated ring with optimized schedules and a residual-energy target. The obstruction here uses the end-spin expectation under the specified smooth monotone controls. Its proof does not constrain arbitrary pulse sequences.

## What a classical reduction preserves

[Mao and collaborators](https://arxiv.org/pdf/2607.19871), Sections 2–3, develop GeneralHare to combine groups of spins with fixed relative configurations in optimal solutions. The [dimer example](../science/contraction.md) tests a particular valid sequence of merges followed by a fresh uniform driver. Reconstruction of classical optima alone supplies no guarantee about this new evolution. The example makes no prediction about which merges a particular implementation will choose.
