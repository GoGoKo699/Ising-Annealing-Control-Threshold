# One pin, two control problems

[Scientific account](README.md) · [From spins to modes](modes.md)

Put a unit longitudinal field at the left end of an open ferromagnetic chain. The right end has no longitudinal field. The ground state of the final Hamiltonian is always the same product state. What can prevent the right end from following the left?

## Hamiltonian and control range

On $`n`$ spins with Pauli operators $`X_i,Y_i,Z_i`$, use units with $`\hbar=1`$ and the final pin strength equal to one. The Hamiltonian is

```math
H=-s\left(Z_1+\sum_{i=1}^{n-1}J_iZ_iZ_{i+1}\right)
-\sum_{i=1}^n d_i X_i .
```

The bonds $`J_i\in[1,2]`$ are fixed during a run. They may be ordered arbitrarily. No disorder distribution is assumed. In formulas set $`J_0=1`$ for the pin and $`J_n=1`$ for a convenient terminal weight. The latter adds no bond.

The controls are continuous functions on $`0\le u\le1`$. All coefficients $`s,d_i`$ lie in $`[0,1]`$. The endpoints are $`(s,d)=(0,\mathbf1)`$ and $`(1,\mathbf0)`$. For contrast $`R\ge1`$ require

```math
\max_i d_i(u)\le R\min_i d_i(u).
```

This inequality allows turning all fields off together. There are no other Hamiltonian terms. The pin and all longitudinal couplings share the same multiplier.

## Spectral theorem

For a path $`p`$, let $`G(J,p)`$ be the minimum over the path of the difference of the two lowest eigenvalues, counted with multiplicity. Define

```math
G_n(R)=\inf_J\sup_p G(J,p).
```

The order gives the controller full knowledge of the bonds. Set $`L=\log(2/R)`$, with natural logarithms. Up to **absolute** multiplicative constants,

```math
G_n(R)\asymp
\left(1+\int_0^n e^{Lx/4}\,dx\right)^{-1}.
```

The same estimate holds for $`\sup_p\inf_J G(J,p)`$. A moving front designed from the bond interval alone suffices. In particular, taking $`R`$ within order $`1/n`$ of two leaves the gap of order $`1/n`$. A fixed positive excess permits a constant gap. See the [uniform crossover proof](gap.md).

## Preparation theorem

Use closed Schrödinger evolution from $`|+\rangle^{\otimes n}`$ for time $`T`$, with $`u`$ equal to physical time divided by $`T`$. Measure in the $`Z`$ basis at the end. A run succeeds precisely when **all spins are up**. No auxiliary systems, intermediate measurements, postselection or extra controls are available.

For this question impose the following additional conditions.

- $`s`$ is nondecreasing and each $`d_i`$ is nonincreasing. Pauses are allowed.
- $`s+\max_i d_i\ge1/2`$ everywhere.
- Each control is twice continuously differentiable. The absolute values of its first and second derivatives in $`u`$ are at most 100.

The last condition limits how much of the waveform can be compressed into a shrinking fraction of a run. In physical time the derivative caps are $`100/T`$ and $`100/T^2`$. The value 100 is a convenient common budget for the constructions. The obstruction works with any fixed derivative budget. The scale condition keeps the whole Hamiltonian from being switched off at the crossing.

Let $`T_n(R)`$ be the supremum over bonds of the infimum of durations attaining probability at least $`2/3`$ with an admissible, possibly bond-dependent schedule. For each fixed $`1\le R\lt2`$ and all sufficiently large $`n`$,

```math
c_R(2/R)^{n/4}\le T_n(R)
\le C n^4(2/R)^{n/4}.
```

For every $`R\ge2`$,

```math
n/36\le T_n(R)\le C' n .
```

In particular the exponential rate is exactly $`\max(0,\log(2/R)/4)`$. The polynomial prefactor below threshold and optimal constants remain open. The lower bound below threshold is for fixed contrast. Its constants may deteriorate as $`R`$ approaches two.

The [obstruction](obstruction.md) uses the actual last-spin signal. The matching exponential upper bound uses [relative changes of edge weights](transport.md). The [linear-time proof](linear-time.md) counts the low-energy modes and slows the sweep near their common crossing.

## What changes between the two questions?

Both permit a known instance. The spectral construction also works without individual bond values. Its moving front may need rapidly changing controls in rescaled time. The linear-time preparation protocol instead calibrates individual fields and uses a common nonlinear clock. A constant gap for a spatial sweep does not remove the time needed for the pin to influence the last spin.

This is a question about control of an isolated quantum system. The final classical solution is trivial to write down. No optimization speedup, noise tolerance or lower bound for unrestricted diabatic pulses is implied.
