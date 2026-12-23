# Merging the right pairs can slow an anneal

[Scientific account](README.md) · [Finite checks](../verification/README.md)

Suppose a classical preprocessing step identifies two spins that must agree in every optimum. Replacing them by one variable preserves the optimal answer. What if the smaller problem is then given a fresh uniform transverse driver?

## The chain before and after merging

Take $`3m`$ sites. The first $`2m`$ form $`m`$ consecutive dimers. Within each dimer the coupling is 2. Between adjacent dimers it is 1. The remaining $`m`$ sites have coupling $`b=5/4`$, including the bridge from the last dimer. Keep the unit pin at the first site.

Every internal dimer bond is stronger than the external bond incident to either end, counting the pin as an external term. If the dimer is split, flipping one endpoint lowers the internal energy by four and increases its external energy by at most $`2b`$. Thus the merge has a strict local certificate. For every reduced configuration the energy after lifting is the reduced energy minus $`2m`$, the contribution of the satisfied dimer bonds. The pin is unchanged.

After the merges there are $`2m`$ sites. The first $`m-1`$ bonds have strength one and the last $`m`$ have strength $`b`$. Both chains have the unique all-up optimum.

## Before merging

Use $`s=u`$, $`d_i=1-u`$ throughout, and put $`g=(1-u)/u`$ for $`u\gt0`$. Apply the [two endpoint recurrences](gap.md) to $`A^{\mathsf T}y`$. In the dimer region the product of two successive left-to-right multipliers is $`g^2/2`$. In the other direction it is $`2/g^2`$. In the tail the respective multipliers are $`g/b`$ and $`b/g`$.

| Range | Stable solution |
| --- | --- |
| $`0\le g\le b`$ | Solve the entire chain from the pin. |
| $`b\lt g\lt\sqrt2`$ | Solve the dimers from the pin and the tail from the right, omitting the bridge equation. |
| $`g\ge\sqrt2`$ | Solve the entire chain from the right. |

Any partial pair contributes only a bounded factor in the direction used. The divisors in each recurrence are bounded away from zero in its indicated range. The initial point has gap two. Therefore each residual contributes with bounded coefficient to each solved entry, giving amplification $`O(m)`$ and gap at least $`c/m`$ throughout. A standard [finite-dimensional adiabatic bound](../references/RELATED_WORK.md) gives polynomial time for fixed success. For example the terms of order $`\|H'\|^2/\mathrm{gap}^3`$ and $`\|H'\|/\mathrm{gap}^2`$ give a sufficient $`O(m^5)`$ time because $`H''=0`$ and $`\|H'\|=O(m)`$.

## After merging

Now replace strength two by $`b`$ on the strong side of the [signal obstruction](obstruction.md). At contrast one the split occurs at $`d/s=\sqrt b`$. The left mode decays by at most $`1/\sqrt b`$ per site before that split, and the right mode by the same factor afterwards. The restricted gaps stay positive because $`1\lt\sqrt b\lt b`$. The identical residual estimate gives

```math
|\langle Z_{2m}\rangle_T|\le C(T^{-1}+T b^{-m/2}).
```

Thus a run achieving probability $`2/3`$ needs at least $`c b^{m/2}`$ time. This holds even if the new uniform schedule is optimized within the smooth monotone class. In particular it holds for the same linear sweep used before merging.

The change in scale comes from retaining a unit-strength chain on the left after removing its strong internal bonds. A logical transverse flip now acts on one reduced spin. It would have flipped two physical spins in the original representation. The example concerns a specific valid reduction and driver choice. It makes no claim about the merge order selected by a [particular solver](../references/RELATED_WORK.md) or a driver designed to simulate the full unreduced dynamics.
