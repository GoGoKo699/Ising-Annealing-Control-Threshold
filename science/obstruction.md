# When the far spin cannot follow the pin

[Time theorem](model.md) · [Exact observable equations](modes.md)

A small spectral gap alone gives no lower bound on the time to succeed. The state might leave the ground level and return. We instead follow a signal that has to reach the last spin in every successful preparation.

## A speed bound for all controls

Write $`e_j`$ for the coordinate vectors of the observable path, $`x=U e_0`$, and $`D=\mathrm{diag}(0,1,\ldots,2n)`$. Because $`h=iK`$ couples neighbors with magnitudes at most four, $`\|[D,h]\|\le8`$ by the row and column sums. The initial mean position is zero. Its rate of change in physical time has magnitude at most eight. Thus

```math
2n|\langle Z_n\rangle_T|^2
\le x(1)^*D x(1)\le 8T .
```

Success probability at least $`2/3`$ implies $`\langle Z_n\rangle_T\ge1/3`$, hence $`T\ge n/36`$. This bound uses neither smoothness nor monotonicity.

## Separating the two ends

Fix $`1\le R\lt2`$. For $`n\ge4`$, set $`m=\lfloor n/2\rfloor`$. Take unit bonds up to but excluding bond $`m`$, then strength two from bond $`m`$ onward. Put $`\rho=\sqrt{R/2}\lt1`$. By the [schedule conditions](model.md) there is a point $`u_*`$ with

```math
\min_i d_i(u_*)=s(u_*)/\rho .
```

Before this point $`s/d_i\le\rho`$ for every site. After it $`d_i/(2s)\le\rho`$ because the largest field at the crossing is at most $`Rs/\rho=2s\rho`$. These statements use monotonicity. The lower bound on $`s+\max d_i`$ keeps the early fields and the late classical coefficient bounded away from zero. Indeed, at the crossing $`s\ge1/[2(1+2\rho)]`$.

Use two different restrictions of $`K`$, each for only part of the run.

| Interval | Coordinates retained | Direction |
| --- | --- | --- |
| Before the crossing | $`0,\ldots,2m-2`$ | Forward from $`e_0`$ |
| After the crossing | $`2m,\ldots,2n`$ | Backward from $`e_{2n}`$ |

The omitted coordinate $`2m-1`$ is odd. The two restrictions have disjoint support, even at the crossing.

### Localized vectors and a uniform auxiliary gap

Call either restricted matrix $`B`$. It has one normalized zero vector $`v`$, supported on the even coordinates. Choose its end component positive. On the left the zero equation is $`v_{2i}=(s/d_i)v_{2i-2}`$, for $`1\le i\le m-1`$. On the right it is $`v_{2i-2}=(d_i/(2s))v_{2i}`$, for $`m+1\le i\le n`$. Starting at the outer end, each step therefore reduces magnitude by a factor at most $`\rho`$.

Extending by zero, only the cut edge contributes to $`Kv`$. On the left the last component is at most $`\rho^{m-1}`$, on the right at most $`\rho^{n-m}`$. Thus

```math
\|Kv\|\le 4\rho^{m-1}.
```

All nonzero singular values of $`B`$ are bounded below by a positive constant depending only on $`R`$. On the left apply the reverse triangle inequality to the transpose of the rectangular block. The dominant entries are the fields, giving a lower bound $`2(\min d_i-s)`$. On the right the dominant entries are the strong bonds, giving $`2(2s-\max d_i)`$. These bounds stay positive on their respective intervals, including the endpoints.

Each of $`B,B',B''`$ has bounded norm by its row and column sums. Here derivatives are in $`u`$. The gap just established makes $`v',v''`$ and the derivative of the Moore–Penrose inverse $`B^+`$ uniformly bounded. To see this, take a fixed small circle about zero in the resolvent of $`B`$. Differentiating its contour projector $`P_0=vv^{\mathsf T}`$ once and twice gives bounded derivatives, since $`B`$ is normal. Use $`v'=P_0'v`$ and $`B^+=(B+P_0)^{-1}-P_0`$. These estimates use only the restricted matrix.

## A correction that survives reconnecting the chain

Since $`v'`$ is perpendicular to the kernel, put $`w=B^+v'`$. Then $`Bw=v'`$ and both $`w,w'`$ have bounded norm. The vector $`w`$ is odd in the coordinate decomposition because $`B`$ couples opposite sublattices and $`v'`$ is even. The cut touches an even coordinate on the retained side. Consequently the extended vector satisfies the **exact** equation $`Kw=v'`$, with no residual on the omitted site.

For $`y=v+w/T`$ this gives

```math
y'-TKy=w'/T-TKv .
```

At the initial endpoint the left zero vector is $`e_0`$. At the final endpoint the right zero vector is $`e_{2n}`$. The correction at either end costs at most $`C_R/T`$. Orthogonal evolution bounds the accumulated error by the integral of the residual norm. Hence at $`u_*`$, the forward evolution of $`e_0`$ and the backward evolution of $`e_{2n}`$ are each within

```math
C_R\left(T^{-1}+T\rho^{m-1}\right)
```

of their respective unit zero vectors. Those vectors are orthogonal. Taking the overlap of the two actual evolutions at the crossing yields

```math
|\langle Z_n\rangle_T|
\le C'_R\left(T^{-1}+T(R/2)^{n/4}\right).
```

The floor and the one-site offset cost only a constant factor. The estimate has no dependence on the minimum gap of the **full** chain.

## Consequence for the measured string

If success reaches $`2/3`$, the speed bound forces $`T\ge n/36`$, so the inverse-time term tends to zero. The other term must then stay bounded below, giving $`T\ge c_R(2/R)^{n/4}`$. More generally, if $`T`$ diverges and $`T(R/2)^{n/4}`$ tends to zero, success is at most $`1/2+o(1)`$. There may also be defects in the interior. The bound need not be an equality.

This reasoning uses bounded derivatives to control the auxiliary vectors and monotonicity to keep one end localized on each interval. It leaves open what faster changes of the normalized waveform can achieve. The [upper bound](transport.md) establishes the same exponential rate within the stated class.

## Why the bond order matters

Reverse the two blocks, putting all strong bonds next to the pin. Even at contrast one a uniform linear sweep has minimum gap at least a constant times $`1/n`$. Indeed, write $`g=(1-s)/s`$. In the range $`1\le g\le2`$, the [left recurrence](gap.md) multiplies by $`g/2`$ in the strong block, and the right recurrence by $`1/g`$ in the weak block. Omit the equation at the join. For $`g\le1`$ use a global left solve, and for $`g\ge2`$ a global right solve. All divisors used are at least $`1/3`$. A standard adiabatic estimate now gives polynomial time. The bond histogram by itself cannot predict the obstruction.
