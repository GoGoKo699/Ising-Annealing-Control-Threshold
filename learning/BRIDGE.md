# From the quantum Ising chain to a controlled boundary

[Learning map](MILESTONES.md) · [Scientific account](../science/README.md)

Use Glen Bigan Mbeng, Angelo Russomanno and Giuseppe E. Santoro, [*The quantum Ising chain for beginners*](https://arxiv.org/html/2009.09208v2), arXiv:2009.09208v2, 19 June 2024, published as [SciPost Physics Lecture Notes 82](https://doi.org/10.21468/SciPostPhysLectNotes.82). The section numbers below follow that version. The notes teach how to convert spins to fermionic modes and evolve their correlations. The boundary control problem and the threshold theorems are developed here.

## First pass through the notes

| Read | Keep | Apply here |
| --- | --- | --- |
| [Sections 1–2](https://arxiv.org/html/2009.09208v2#S1) | Strings turn commuting spins on different sites into anticommuting operators. Neighboring strings cancel. | [Write three operators for one spin.](../science/modes.md) |
| [Section 3.1.1](https://arxiv.org/html/2009.09208v2#S3.SS1.SSS1) | An excitation energy depends on the modes allowed by the boundary. | Distinguish the physical gap from the extra zero in an odd matrix. |
| [Sections 5–6.2](https://arxiv.org/html/2009.09208v2#S5) | Inhomogeneous chains still admit a finite matrix description. Open ends can support localized modes. | [Follow the recurrences](../science/gap.md) from opposite ends. |
| [Sections 7.1–7.2](https://arxiv.org/html/2009.09208v2#S7) | Linear evolution of operators propagates their two-point functions. | [Count final defects](../science/modes.md) and bound success for the entire chain. |

## A one-spin translation

Here the coupling axis is $`Z`$, the transverse axis is $`X`$, and the strings extend to the right. For one spin the strings are $`X,-Y,Z`$. The first two give $`iX(-Y)=Z`$. The last two give $`i(-Y)Z=X`$. Those products reproduce the pin and the driver. With more sites, the identical tails cancel in exactly the same way.

For one spin the rectangular matrix is just $`(s,-d_1)`$. Its only row singular value is $`\sqrt{s^2+d_1^2}`$, so the spin gap is twice this number. The corresponding three-dimensional skew evolution has a zero direction even when the ground state is unique. This example explains why one must count the independent sign choices of the paired terms before interpreting a zero eigenvalue.

## Follow the signal, then count defects

At the start, the product of all transverse spins has expectation one. At the end we care about the last longitudinal spin. These are the two endpoints of the same observable path. If the last spin has zero mean, no more than half the measurements can be all up. This is the idea behind the [lower bound](../science/obstruction.md).

For an upper bound on time the logic changes. Imagine a state with the last spin up but one domain wall elsewhere. It always passes the last-spin test and always fails the whole-chain test. To rule out this possibility, use the two-point functions to count the expected number of violated terms. If that expectation is at most one third, at least two thirds of trials have no violation.

## How the two proofs use the spectrum

A very small gap can coexist with a smoothly changing eigenspace. [Relative coupling changes](../science/transport.md) let us bound the rotations of the negative-energy space without paying another exponential factor. At contrast two, [matching fields to bonds](../science/linear-time.md) instead lets us count how many modes are actually slow. The count tells us where to spend the available time.

For a concrete check, compare the [24-spin estimates](../verification/README.md) before reading the [dimer example](../science/contraction.md). Both comparisons keep the desired string fixed. They change different parts of the Hamiltonian.
