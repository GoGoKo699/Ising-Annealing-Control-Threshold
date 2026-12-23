# A path of observables inside the spin chain

[Model](model.md) · [Gap](gap.md) · [Signal propagation](obstruction.md)

A single set of operators gives three different pieces of information. Their couplings give the energy gap, their means track the last spin, and their pair correlations control the chance of a defect anywhere. The odd number of operators is essential for the boundary field.

## The signs at the pinned end

Use the right-to-left Jordan–Wigner strings

```math
\begin{aligned}
\gamma_0&=\prod_{\ell=1}^n X_\ell,\\
\gamma_{2j-1}&=-Y_j\prod_{\ell\gt j}X_\ell,\\
\gamma_{2j}&=Z_j\prod_{\ell\gt j}X_\ell .
\end{aligned}
```

They square to the identity and any two distinct strings anticommute. For different sites, the extra $`X`$ at the rightmost differing site supplies the sign. Direct Pauli multiplication gives

```math
\begin{aligned}
i\gamma_0\gamma_1&=Z_1,\\
i\gamma_{2j-1}\gamma_{2j}&=X_j,\\
i\gamma_{2j}\gamma_{2j+1}&=Z_jZ_{j+1}.
\end{aligned}
```

The last equality runs only to $`j=n-1`$. Write $`H=i\gamma^{\mathsf T}K\gamma/4`$. The real skew matrix $`K`$ has subdiagonal

```math
2(s,d_1,sJ_1,d_2,\ldots,sJ_{n-1},d_n)
```

and no entries beyond the adjoining diagonals. Thus $`h=iK`$ is Hermitian. The commutator with $`H`$ gives the linear Heisenberg equation. In rescaled time its propagator satisfies

```math
U'=TKU,\qquad U(0)=I .
```

It is real orthogonal and also solves $`iU'=ThU`$. All these objects live in dimension $`2n+1`$ even though the spin state has $`2^n`$ amplitudes.

## Which eigenvalue gives the gap?

Index even coordinates from 0 through $`n`$ and odd coordinates from 1 through $`n`$. The block of $`K`$ from even to odd is $`2A`$, where

```math
(Ax)_i=sJ_{i-1}x_{i-1}-d_i x_i.
```

With $`s\gt0`$ the first $`n`$ columns are triangular and invertible. With $`s=0`$ the last $`n`$ are invertible if all fields are positive. The only remaining case is a completely zero Hamiltonian by the contrast condition.

A real singular value decomposition pairs the odd and even strings into $`n`$ orthogonal pairs, leaving one unpaired combination. Orthogonal changes preserve the anticommutators. The spectrum of $`h`$ consists of zero and the pairs $`\pm 2\sigma_k(A)`$. In spin space each paired term is a coefficient $`\sigma_k(A)`$ times a signed Hermitian involution of the form $`i\widetilde\gamma_a\widetilde\gamma_b`$.

Pair involutions commute. Conjugating by one string of a pair flips just that pair's eigenvalue. Starting with any common eigenvector therefore realizes all $`2^n`$ sign patterns, accounting for the whole spin space. The unpaired string supplies no extra degeneracy. The physical gap is

```math
E_1-E_0=2\sigma_{\min}(A)
=2\min_{\|y\|=1}\|A^{\mathsf T}y\| .
```

For one spin this is $`2\sqrt{s^2+d_1^2}`$. Dropping the column for the pin would already give the wrong answer here.

## One spin can rule out success

In the initial state only $`\gamma_0`$ has nonzero mean, equal to one. At the other end $`\gamma_{2n}=Z_n`$. Consequently

```math
\langle Z_n\rangle_T=e_{2n}^{\mathsf T}U(1)e_0,
\qquad
P_{\mathrm{all}}\le\frac{1+\langle Z_n\rangle_T}{2}.
```

This is an exact dynamical equality followed by a necessary condition. An aligned last spin alone would not certify the whole chain.

## Certifying the entire string

Let $`P(u)`$ project onto the negative eigenvalues of $`h(u)`$, and $`M_{ab}=\langle\gamma_a\gamma_b\rangle`$. Then $`M(1)=U(1)M(0)U(1)^*`$. Initially the occupied pairs are the disjoint transverse terms. On each such pair the matrix of correlations is

```math
\begin{pmatrix}1&-i\\ i&1\end{pmatrix}.
```

Indeed $`i\gamma_a\gamma_b=X_j`$ there. Products involving different pairs, or the unpaired string and one pair, anticommute with an initial stabilizing $`X_j`$ and have zero expectation. The block has eigenvalue two on the positive mode and zero on the negative one. The unpaired diagonal entry is one. Hence $`0\preceq M(0)\preceq2(I-P(0))`$.

At the final endpoint the coupled pairs measure the pin and the bonds. On each pair, the trace of its negative-mode projector times $`M(1)`$ is $`1-\langle i\gamma_a\gamma_b\rangle_T`$. Half of this is the probability of violating that term. Let $`V`$ count these violations. With $`\widetilde P=U(1)P(0)U(1)^*`$ we obtain

```math
\begin{aligned}
1-P_{\mathrm{all}}&\le\mathbb E V\\
&=\tfrac12\mathrm{Tr}(P(1)M(1))\\
&\le\mathrm{Tr}(P(1)(I-\widetilde P))\\
&=\tfrac12\|P(1)-\widetilde P\|_F^2 .
\end{aligned}
```

The last identity uses equality of the two ranks. This is why the [transport estimates](transport.md) track the Frobenius norm. Small error for a single mode would leave open the total probability of any violation.
