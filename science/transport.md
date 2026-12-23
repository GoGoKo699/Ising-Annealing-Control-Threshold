# Transport through a small gap

For fixed $`1\le R\lt 2`$, put $`L=\log(2/R)`$. We give an informed schedule that succeeds for every allowed bond sequence in time

```math
T=O\!\left(n^4 e^{nL/4}\right).
```

The key estimate uses the way the couplings change. In the part of the path where the gap can be exponentially small, each edge has bounded logarithmic derivatives. This lets us bound the transport error using just one inverse power of the gap.

## Transport lemma

Let $`h(u)`$ be a finite-dimensional Hermitian matrix of class $`C^2`$ on $`[0,1]`$. Its negative spectral projector $`P`$ has constant rank and is separated from $`Q=I-P`$ by a positive gap $`g(u)`$. Zero eigenvalues belong to $`Q`$. Let $`iU'=ThU`$ with $`U(0)=I`$. Primes denote derivatives in $`u`$, and unmarked matrix norms are operator norms.

There is a unique matrix $`X`$ satisfying

```math
[h,X]=P',\qquad PXP=QXQ=0.
```

Indeed, differentiating $`P^2=P`$ gives $`PP'P=QP'Q=0`$. In an instantaneous eigenbasis of $`h`$, entries between the two subspaces satisfy

```math
X_{ab}=\frac{P'_{ab}}{\lambda_a-\lambda_b},
\qquad
\|X\|_F\le \frac{\|P'\|_F}{g}.
```

The contour formula for a separated spectral projector gives $`P\in C^2`$ by using a fixed local contour. Local orthonormal frames of class $`C^2`$ can be obtained by projecting fixed bases and applying Gram–Schmidt near the point of interest. In these frames the commutator acts on the off-diagonal blocks by an invertible linear map with $`C^2`$ coefficients. Its inverse gives $`X\in C^1`$. No separation of eigenvalues within either subspace is required.

Differentiating $`U^*PU`$ gives $`U^*P'U`$, while

```math
(U^*XU)'=U^*X'U+iT U^*P'U.
```

Integrating and using unitary invariance gives the transport bound

```math
\begin{aligned}
T\|P(1)-U(1)P(0)U(1)^*\|_F
&\le \|X(0)\|_F+\|X(1)\|_F\\
&\quad+\int_0^1\|X'(u)\|_F\,du .
\end{aligned}
```

The same argument on any subinterval uses its two endpoints and the propagator initialized at its left endpoint. This form applies to the [linear-time schedule](linear-time.md).

## A path adapted to the bonds

Write $`J_0=J_n=1`$ and $`m_i=\min(J_i,R)`$ for $`1\le i\le n`$. Divide the unit interval into three equal parts. On each part let $`v`$ run linearly from zero to one and set $`p=10v^3-15v^4+6v^5`$.

| Stage | $`s`$ | $`d_i`$ |
| --- | --- | --- |
| 1 | $`p/2`$ | $`1-p+p m_i/R`$ |
| 2 | $`1/2`$ | $`(1-p)m_i/R`$ |
| 3 | $`(1+p)/2`$ | $`0`$ |

The controls have the required monotonicity. The range bound $`\max d_i\le R\min d_i`$ holds at the endpoints of each stage and is preserved by affine interpolation, since it consists of the pairwise inequalities $`d_i\le R d_j`$. The first stage has $`d_i\ge 1/R`$, and the last two have $`s\ge 1/2`$. The first two derivatives vanish at every join. Their absolute values throughout the path are bounded by $`45/8`$ and $`30\sqrt 3`$, respectively, including the time rescaling of each stage.

### The gap along the path

In the [mode representation](modes.md), $`h=iK`$ with skew-symmetric $`K`$ whose subdiagonal is $`2(s,d_1,sJ_1,d_2,\ldots,sJ_{n-1},d_n)`$. The distance from the negative spectrum to zero is twice the least singular value of the rectangular matrix

```math
(Ax)_i=sJ_{i-1}x_{i-1}-d_i x_i,
\qquad 1\le i\le n.
```

We bound it by constructing a right inverse. For $`Ax=b`$, write $`z_i=J_i x_i`$. Then

```math
s z_{i-1}-(d_i/J_i)z_i=b_i,
\qquad \|x\|_2\le\|z\|_2.
```

In stage 1, $`d_i/J_i\ge 1/2\ge s`$ since both $`1/J_i`$ and $`m_i/(RJ_i)`$ are at least $`1/2`$. Start at $`z_0=0`$ and solve forward. Each step multiplies the preceding value by at most one and adds a term of magnitude at most $`2|b_i|`$. In stage 3 solve backward from $`z_n=0`$ with the same bounds.

In stage 2 define $`t=d_i/(s m_i)=2(1-p)/R`$, independent of $`i`$. The recurrence takes the form

```math
z_{i-1}=r_i z_i+2b_i,
\qquad r_i=t\,m_i/J_i\in[t e^{-L},t].
```

For $`t\le 1`$ the backward solve is stable. For $`1\le t\le e^L`$, set

```math
\alpha=\log t,\qquad \beta=L-\alpha,
\qquad k=\lfloor n\beta/L\rfloor.
```

Fix $`z_k=0`$. Solve backward to the left and forward to the right. The left multipliers are at most $`e^\alpha`$, and the right multipliers are at most $`e^\beta`$. Thus the coefficient of any $`b_i`$ in any $`z_j`$ has magnitude at most

```math
2\exp\!\left(\max\{k\alpha,(n-k)\beta\}\right)
\le 2\exp(n\alpha\beta/L+L)
\le 2\exp(nL/4+L).
```

Thus on all three stages the right inverse $`B`$ sending $`b`$ to $`x`$ has Frobenius norm $`O(n e^{nL/4})`$. Since $`B^* A^*=I`$, we have $`\sigma_{\min}(A)\ge 1/\|B\|`$. For an absolute constant $`c\gt 0`$,

```math
g(u)=2\sigma_{\min}(A(u))\ge c n^{-1} e^{-nL/4}.
```

## Controlling the derivative of the transport matrix

Two regions have a uniform gap. If $`s\le 1/8`$, then $`\min d_i\ge 1/2`$ and $`\max sJ_i\le 1/4`$. If $`\max d_i\le 1/4`$, then $`s\ge 1/2`$. In either case, the reverse triangle inequality applied to $`A^*\!y`$ gives $`\sigma_{\min}(A)\ge 1/4`$. Here $`h,h',h''`$ are uniformly bounded in operator norm by their row sums. A fixed contour around the negative spectrum, separated from zero, bounds $`P',P''`$ in operator norm by constants. The lemma and its differentiated equations below then give $`\|X\|_F+\|X'\|_F=O(\sqrt n)`$ in these regions.

In the remaining region every subdiagonal entry $`e_j=K_{j,j-1}`$ is bounded away from zero, since $`s\ge 1/8`$ and $`\min d_i\ge 1/(4R)`$. Define a real diagonal matrix $`D`$ recursively by

```math
D_{00}=0,\qquad
D_{jj}=e'_j/e_j-D_{j-1,j-1}
\quad (1\le j\le 2n).
```

The first two logarithmic derivatives of each edge are uniformly bounded. The recursion therefore gives $`\|D\|+\|D'\|=O(n)`$, and entrywise we have

```math
h'=Dh+hD.
```

### Projector derivatives

Put $`C=[D,P]`$. Differentiating $`[h,P]=0`$ yields

```math
[h,P']=-hC-Ch.
```

For indices in opposite blocks, $`|\lambda_a+\lambda_b|\le |\lambda_a-\lambda_b|`$. Division by the eigenvalue difference gives $`\|P'\|_F\le \|C\|_F=O(n^{3/2})`$.

For the next derivative, rearrange the same identity as $`h(C+P')=-(C-P')h`$. After differentiating and substituting $`h'=Dh+hD`$, use this relation to move each middle factor of $`h`$ to an outer position. This gives

```math
[h,P'']=-hC'-C'h-h[D,C+P']-[C-P',D]h.
```

For example, $`Dh(C+P')=-D(C-P')h`$. Each term on the right now has the form $`hB`$ or $`Bh`$. In opposite blocks both $`|\lambda_a|`$ and $`|\lambda_b|`$ are at most $`|\lambda_a-\lambda_b|`$, so division bounds the Frobenius norm of its contribution by $`\|B\|_F`$. Since $`C'=[D',P]+[D,P']`$, the off-diagonal blocks of $`P''`$ have Frobenius norm $`O(n^{5/2})`$. The diagonal blocks satisfy

```math
PP''P=-2P(P')^2P,\qquad QP''Q=2Q(P')^2Q
```

by twice differentiating $`P^2=P`$. Hence $`\|P''\|_F=O(n^3)`$, uniformly in the gap.

### A single inverse gap

The lemma gives $`\|X\|_F=O(n^{3/2}/g)`$. Applying the same opposite-block eigenvalue inequalities to the entries of $`X`$ also gives

```math
\|hX\|_F,\ \|Xh\|_F\le\|P'\|_F.
```

Differentiate the commutator equation and expand

```math
\begin{aligned}
\left[h,X'\right]&=P''-[h',X],\\
\left[h',X\right]&=D(hX)+h(DX)-(XD)h-(Xh)D.
\end{aligned}
```

After division by the eigenvalue difference, the two terms with outer $`h`$ contribute at most $`2\|D\|\|X\|_F`$ to the off-diagonal Frobenius norm. The other two contribute at most $`2\|D\|\|P'\|_F/g`$. The term from $`P''`$ costs at most $`\|P''\|_F/g`$. For the diagonal blocks, differentiation of $`PXP=QXQ=0`$ gives

```math
PX'P=-P'XP-PXP',\qquad
QX'Q=P'XQ+QXP'.
```

These estimates yield $`\|X'\|_F=O(n^3/g)`$. In the uniform-gap regions one can use the unexpanded equation $`[h,X']=P''-[h',X]`$ directly, with the constant operator norm bounds there.

Combining the transport lemma and the path gap bound gives

```math
\|P(1)-U(1)P(0)U(1)^*\|_F
\le C_0 n^4 e^{nL/4}/T.
```

By the [readout bound](modes.md), the probability of failure is at most half the square of this error. A sufficiently large constant multiple of $`n^4 e^{nL/4}`$ therefore gives success probability at least $`2/3`$, uniformly over the bonds.
