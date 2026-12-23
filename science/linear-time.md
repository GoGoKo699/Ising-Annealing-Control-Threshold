# A linear-time schedule with known couplings

For every $`n\ge 1`$ and every $`1\le J_i\le 2`$, the schedule below has failure probability at most $`C(n/T)^2`$, with one absolute constant $`C`$. Thus a sufficiently large constant times $`n`$ in physical time $`T`$ suffices for success probability at least $`2/3`$.

There are two ingredients. [Matching each field to the bond on its right](../references/RELATED_WORK.md) makes the entire low-energy spectrum comparable to that of a uniform chain. The number of modes near zero then determines how slowly we need to traverse the crossing.

## Matching the fields

Write $`u\in[0,1]`$ for physical time divided by $`T`$. A prime denotes differentiation in $`u`$. Set $`J_0=1`$ for the pin and $`J_n=1`$ for the last field. In the first quarter keep $`s=0`$ and use

```math
\begin{aligned}
p(x)&=10x^3-15x^4+6x^5,\\
d_i(u)&=1-(1-J_i/2)p(4u).
\end{aligned}
```

Only the commuting transverse fields act, so the initial state changes by a phase. On the remaining interval $`\mathcal I=[1/4,1]`$ use a path parameter $`t`$ increasing from zero to one and set

```math
s=t,\qquad f=(1-t)/2,\qquad d_i=fJ_i .
```

The controls have the prescribed endpoints and monotonicity. In the first quarter every field lies in $`[1/2,1]`$. On $`\mathcal I`$ all fields lie in $`[f,2f]`$ and $`s+\max_i d_i\ge t+f\ge 1/2`$. Thus the field ratio bound holds even in its undivided form $`\max_i d_i\le 2\min_i d_i`$ at the final endpoint.

## Counting the modes

Use the one-particle generator $`h=iK`$ from [the mode reduction](modes.md). The real skew matrix $`K`$ has subdiagonal $`2(s,d_1,sJ_1,d_2,\ldots,sJ_{n-1},d_n)`$. The positive energies $`\mu_k`$ in increasing order are twice the singular values of the $`n\times(n+1)`$ matrix $`A`$ with rows $`sJ_{i-1}e_{i-1}^{\mathsf T}-d_i e_i^{\mathsf T}`$ for $`1\le i\le n`$. The choice of fields gives a column factorization on $`\mathcal I`$.

```math
\begin{aligned}
A&=B\,\mathrm{diag}(J_0,\ldots,J_n),\\
B_{i,\cdot}&=t e_{i-1}^{\mathsf T}-f e_i^{\mathsf T}.
\end{aligned}
```

Hence $`BB^{\mathsf T}\preceq AA^{\mathsf T}\preceq 4BB^{\mathsf T}`$. The first matrix has diagonal $`t^2+f^2`$ and neighboring entries $`-tf`$. Its sine eigenvectors with components $`\sin(ik\pi/(n+1))`$ give eigenvalues

```math
\begin{aligned}
\lambda_k&=(t-f)^2+4tf\sin^2\theta_k,\\
\theta_k&=\frac{k\pi}{2(n+1)},\qquad 1\le k\le n .
\end{aligned}
```

Each $`\lambda_k`$ is at least both $`(t-f)^2`$ and $`(t+f)^2\sin^2\theta_k`$. Use $`t-f=3(t-1/3)/2`$, $`t+f\ge1/2`$ and $`\sin\theta_k\ge k/(n+1)`$. Eigenvalue monotonicity gives, up to absolute constants,

```math
\mu_k^2\gtrsim (t-1/3)^2+(k/n)^2 .
```

Define $`g(t)=\sqrt{(t-1/3)^2+n^{-2}}`$. The gap from the negative spectrum to the zero mode satisfies $`\Delta=\mu_1\gtrsim g`$. More importantly,

```math
\begin{aligned}
\sum_{k=1}^n\mu_k^{-2}
&\lesssim\sum_{k=1}^n\frac{1}{g^2+(k/n)^2}\\
&\le n\int_0^\infty\frac{dx}{g^2+x^2}
=\frac{\pi n}{2g}.
\end{aligned}
```

The first inequality uses $`n^{-2}\le(k/n)^2`$. The second uses that the integrand decreases. Counting each mode separately saves a factor of order $`n`$ in this sum at the crossing compared with assigning every mode the smallest gap.

## From the spectrum to a transport bound

Let $`P`$ project onto the negative spectrum and $`Q=I-P`$. Write $`\|\cdot\|`$ for the operator norm and $`\|\cdot\|_F`$ for the Frobenius norm. All implicit constants below are absolute. Blocks refer to $`P,Q`$, so the zero mode belongs to $`Q`$.

For an off-diagonal right-hand side $`D`$, the off-diagonal solution of $`[h,Y]=D`$ obeys $`\|Y\|_F\le\|D\|_F/\Delta`$ by division by eigenvalue differences. When $`D=[P,E]`$ for Hermitian $`E`$, the row from energy $`-\mu_k`$ has all divisors at least $`\mu_k`$ in magnitude and squared row norm at most $`\|E\|^2`$ before division. Counting both blocks gives

```math
\|Y\|_F^2\le 2\|E\|^2\sum_k\mu_k^{-2}.
```

Differentiating $`P^2=P`$ and $`[h,P]=0`$ shows that $`P'`$ is off diagonal and $`[h,P']=[P,h']`$. Consequently,

```math
\|P'\|_F\lesssim\sqrt{n/g}\,\|h'\|,
\qquad \|P'\|\le\|h'\|/\Delta .
```

For the operator estimate, let $`h_P,h_Q`$ denote the restrictions of $`h`$ to the two subspaces. The block $`PP'Q`$ equals

```math
-\int_0^\infty e^{r h_P}(Ph'Q)e^{-r h_Q}\,dr .
```

The integrand has norm at most $`e^{-r\Delta}\|h'\|`$. The opposite block is the adjoint of $`PP'Q`$, so $`\|P'\|=\|PP'Q\|`$.

Differentiate a second time to obtain

```math
\begin{aligned}
\left[h,P''\right]&=[P,h'']+2[P',h'],\\
PP''P&=-2P(P')^2P,\\
QP''Q&=2Q(P')^2Q .
\end{aligned}
```

For the off-diagonal part use the mode sum on the first commutator and the gap bound on the second. The diagonal blocks cost at most $`4\|P'\|\|P'\|_F`$ together. Thus

```math
\|P''\|_F\lesssim\sqrt n
\left(\frac{\|h''\|}{g^{1/2}}+
\frac{\|h'\|^2}{g^{3/2}}\right).
```

Take the off-diagonal solution $`[h,X]=P'`$ from [the transport estimate](transport.md). Gap division gives $`\|X\|_F\lesssim\sqrt n\,\|h'\|g^{-3/2}`$. To estimate its derivative, use

```math
\begin{aligned}
\left[h,X'\right]&=P''-[h',X],\\
PX'P&=-P'XP-PXP'.
\end{aligned}
```

The other diagonal block is $`QX'Q=P'XQ+QXP'`$ because $`Q'=-P'`$. Dividing the off-diagonal blocks by the gap and bounding the diagonal blocks by $`4\|P'\|\|X\|_F`$ yields

```math
\|X'\|_F\lesssim\sqrt n
\left(\frac{\|h''\|}{g^{3/2}}+
\frac{\|h'\|^2}{g^{5/2}}\right).
```

These estimates use eigenbases only at a fixed point. Degeneracies among negative energies cause no singularity.

Let $`U`$ be the one-particle propagator from $`u=0`$, and write $`\mathcal E=\|P(1)-U(1)P(0)U(1)^*\|_F`$. The first quarter has constant $`P`$ because the pairs are fixed and their weights stay positive. On $`\mathcal I`$, $`h`$ is affine in $`t`$ with $`\|\partial_t h\|\le6`$ by the row and column sums. Integration by parts on $`\mathcal I`$ therefore gives

```math
\begin{aligned}
\frac{T\mathcal E}{\sqrt n}
&\lesssim \sum_{u\in\partial\mathcal I}\frac{t'}{g^{3/2}}\\
&\quad+\int_{\mathcal I}\left(
\frac{|t''|}{g^{3/2}}+\frac{(t')^2}{g^{5/2}}
\right)du .
\end{aligned}
```

## Choosing the speed

The last integral suggests slowing down near $`t=1/3`$. After changing variables from $`u`$ to $`t`$, one factor of $`t'`$ remains in the term with $`g^{-5/2}`$. A speed proportional to $`n^{1/4}g^{5/4}`$ there makes that term integrable at cost $`O(\sqrt n)`$. We also cap the speed to control acceleration away from the crossing. Define

```math
\begin{aligned}
v(t)^{-1}&=g^{-1/2}+\tfrac1{100} n^{-1/4}g^{-5/4},\\
L&=\int_0^1\frac{dt}{v(t)} .
\end{aligned}
```

To start the motion smoothly on $`\mathcal I`$, set $`\tau(1/4)=0`$ and use

```math
\begin{aligned}
r&=\min\{1,(u-1/4)/0.3\},\\
\tau'&=(3r^2-2r^3)/0.6,\\
\frac{dt}{d\tau}&=L v(t),\qquad t\big|_{\tau=0}=0 .
\end{aligned}
```

The cubic has average $`1/2`$ over its ramp, so $`\tau(1)=(0.3/2+0.45)/0.6=1`$. Integrating the speed equation gives $`t=1`$ there.

For estimates put $`x=|t-1/3|`$. On each side of the crossing use $`g\ge\max(x,1/n)`$ and split the integral at $`1/n`$. This gives

```math
\begin{aligned}
\int_0^1g^{-5/4}dt
&\le 2\left(n^{1/4}+\int_{1/n}^\infty x^{-5/4}dx\right)\\
&=10n^{1/4}.
\end{aligned}
```

In particular $`L\le2(\sqrt{1/3}+\sqrt{2/3})+0.1\lt3`$. The two terms in $`1/v`$ give

```math
v\le\min\{\sqrt g,100n^{1/4}g^{5/4}\},
\qquad
|\partial_t v|\le \frac{5v}{4g}.
```

The derivative bound follows by logarithmic differentiation using $`|\partial_t g|\le1`$.

### Control derivatives

The quintic satisfies $`0\le p'\le15/8`$ and $`|p''|\le10/\sqrt3\lt6`$ in its argument, with both derivatives zero at either end. Thus the first quarter has $`|d_i'|\le3.75`$ and $`|d_i''|\lt48`$.

On $`\mathcal I`$ we have $`0\le\tau'\le5/3`$, $`0\le\tau''\le25/3`$ and $`v\le\sqrt g\lt1.1`$. By the chain rule,

```math
\begin{aligned}
t'&=Lv\tau',\\
t''&=L^2v(\partial_t v)(\tau')^2+Lv\tau'' .
\end{aligned}
```

Since $`|v\partial_t v|\le5/4`$, it follows that $`t'\le5.5`$ and

```math
|t''|\le 9\cdot\tfrac54(\tfrac53)^2
+3\cdot1.1\cdot\tfrac{25}3\lt59 .
```

Both derivatives vanish at the join, and $`\tau''`$ is continuous where the ramp ends. Because $`J_i/2\le1`$, all controls are $`C^2`$ and obey both bounds of $`100`$.

### Total error

The endpoint terms are bounded by an absolute constant since $`g\ge1/3`$ there. The chain rule also gives the more useful weighted estimate

```math
|t''|\le\tfrac54(t')^2/g+Lv\tau'' .
```

Changing variables and using $`L\tau'\le5`$, we get

```math
\begin{aligned}
\int_{\mathcal I}\frac{(t')^2}{g^{5/2}}du
&\le5\int_0^1\frac{v}{g^{5/2}}dt\\
&\le500n^{1/4}\int_0^1 g^{-5/4}dt\\
&\le5000\sqrt n .
\end{aligned}
```

For the remaining term, $`vg^{-3/2}\le100n^{1/4}g^{-1/4}\le100\sqrt n`$ and $`\int_{\mathcal I}\tau''du=5/3`$. Thus $`\int_{\mathcal I} Lv\tau''g^{-3/2}du\le500\sqrt n`$. Substitution into the transport estimate gives $`\mathcal E\lesssim n/T`$. The [projector-to-error inequality](modes.md) now gives

```math
\Pr(\mathrm{failure})\le\tfrac12\mathcal E^2
\lesssim (n/T)^2 .
```

## Limits of the schedule

The clock depends only on $`n`$, but the field amplitudes require the individual $`J_i`$. The proof uses their exact placement in the columns of $`A`$. It gives no uniform guarantee for a single coupling-independent choice of fields or for miscalibrated amplitudes. The bound establishes the time scale for fixed success probability and leaves the best prefactor open.
