# How much control does the chain need?

[Overview](../README.md) · [Related work](../references/RELATED_WORK.md) · [Finite checks](../verification/README.md)

The leftmost spin feels a local field. The rightmost spin can learn its preferred orientation only through the intervening bonds. If the far half orders before the near half can communicate that orientation, the chain may end in the wrong state. The question is how much spatial variation of the transverse fields can prevent this.

## Results and proof dependencies

1. [Model and theorems](model.md) specifies the classical pin, field contrast and separate optimization problems. A single contrast threshold governs two different changes of behavior.
2. [Observable path](modes.md) reduces the spin calculation to a rectangular matrix and an odd-dimensional evolution. The unpaired direction carries the endpoint signal. The paired directions count all final defects.
3. [Optimal gap](gap.md) uses a trial vector at a compulsory crossing and stable recurrences along a moving front. The finite-size estimate resolves contrasts within order $`1/n`$ of two.
4. [Preparation lower bounds](obstruction.md) follow from propagation speed and two localized vectors. This step makes no adiabatic assumption about the actual state.
5. [Transport below threshold](transport.md) constructs a smooth path for known bonds. A bound on relative changes of its couplings makes the time exponent agree with the lower bound.
6. [Linear-time preparation](linear-time.md) allocates time using a count of modes near zero. A twofold range suffices even at the threshold itself.
7. [Dimer contraction](contraction.md) applies the obstruction. Removing a third of the spins can convert a polynomial-time sweep into an exponentially slow one while preserving the optimum.

## Two ways of using the result

**If the bonds are known**, match the field amplitudes to the bonds on their right, using terminal weight one. At contrast two the matched path crosses a common critical region. Slowing the clock there controls the probability of getting every spin right. For smaller contrast, clipping the amplitudes to the available range attains the optimal exponential rate.

**If only the interval is known**, move a field front from the pin. It guarantees the same order of minimum gap as the best informed strategy in the worst case. This is a spectral guarantee. The derivative budget for the preparation theorem can rule out a front that moves past one site at a time.

## What remains open

The time exponent below threshold leaves polynomial factors undetermined. The case of contrast varying with length is fully resolved here for the gap, while the time obstruction uses constants depending on the fixed contrast. The analysis also leaves open how a field calibration error or a relaxation of the smoothness assumption would change the time law.

The chain is closed and exactly solvable. A lower bound on this annealing family need not apply to other drivers, baths or algorithms for finding a classical optimum.
