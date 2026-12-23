# The best gap at every contrast

[Model and quantifiers](model.md) · [Mode reduction](modes.md)

Write $`L=\log(2/R)`$. We prove that the optimal worst-case gap is comparable, uniformly in length and contrast, to

```math
F(n,L)=\left(1+\int_0^n e^{Lx/4}\,dx\right)^{-1}.
```

For $`L\ge0`$ this is comparable to $`(1/n+L)e^{-nL/4}`$. For $`L\le0`$ it is comparable to $`\min(1,1/n+|L|)`$. Both statements follow by integrating and separating $`n|L|\le1`$ from $`n|L|\gt1`$.

An interface between weak and strong bonds forces a small singular value for **any** continuous path. A field front sweeping from the pin to the far end matches its order for **every** bond sequence.

## A compulsory crossing

Take $`m=\lfloor n/2\rfloor`$ for $`n\ge2`$. Put $`J_i=1`$ for $`i\lt m`$ and $`J_i=2`$ for $`m\le i\lt n`$. The pin is $`J_0=1`$.

Let $`q=e^{L/2}`$. Continuity forces a point with $`\min_i d_i=sq`$. If $`s=0`$ there, the gap is zero. Otherwise the contrast condition gives

```math
q\le d_i/s\le 2/q .
```

In the transpose of the [rectangular mode matrix](modes.md), the interior residuals are $`sJ_i y_{i+1}-d_i y_i`$. Choose a positive profile $`a`$ that makes all of them vanish, normalized by $`a_m=1`$. Then

```math
\begin{aligned}
a_{i+1}&\ge q a_i &&(i\lt m),\\
a_i&\ge q a_{i+1} &&(m\le i\lt n).
\end{aligned}
```

For $`q\gt1`$ this profile is peaked at the interface. To get the correct prefactor as $`q`$ approaches one, taper the ends instead of cutting off the profile abruptly.

## Controlling the two endpoints

Take $`n\ge12`$, $`|L|\le1`$ and

```math
w=\max\{1,\lfloor\min(n/6,1/|L|)\rfloor\}.
```

At zero use $`1/|L|=\infty`$. Put $`y_i=a_i\min(1,i/w,(n+1-i)/w)`$. In an interior residual the common factor $`d_i a_i=sJ_i a_{i+1}`$ multiplies the difference of adjacent tapers. Its absolute value is bounded by either $`a_i`$ or $`2a_{i+1}`$. The endpoint residuals have magnitudes $`s a_1/w`$ and $`d_n a_n/w`$. If $`B`$ consists of the first and last $`w`$ sites,

```math
\|A^{\mathsf T}y\|\le C\|a_B\|/w .
```

For $`L\ge0`$, translate the first layer to the $`w`$ sites ending at $`m`$, and the last layer to the $`w`$ starting at $`m`$. All translated sites have unit taper, with multiplicity at most two. Each translation has length at least $`n/2-w-1`$. Thus

```math
\|a_B\|\le\sqrt2\,q^{-n/2+w+1}\|y\|
\le C e^{-nL/4}\|y\|.
```

For $`L\lt0`$, move the layers inward by just $`w`$ sites. Both stay on their own side. The loss $`q^{-w}`$ is bounded by an absolute constant. Because $`1/w`$ is comparable to $`1/n+|L|`$, these trial vectors give the upper bound in both regimes. For $`L\lt-1`$ or bounded $`n`$, the initial gap of two suffices after enlarging the constant. The allowed positive $`L`$ never exceeds $`\log 2`$.

## A lower bound by propagation from both ends

For arbitrary $`y`$, write $`z=A^{\mathsf T}y`$. Solve from the left using $`z_0=sy_1`$ and

```math
y_{i+1}=(d_i y_i+z_i)/(sJ_i).
```

From the right use $`z_n=-d_n y_n`$ and $`y_i=(sJ_i y_{i+1}-z_i)/d_i`$. To bound the first $`k`$ entries and the remaining $`n-k`$ entries separately, omit the equation for $`z_k`$. Empty sides contribute zero. We use only directions whose divisors are bounded below.

On a side of length $`a`$ with recurrence multiplier at most $`e^b`$, the norm amplification is bounded by a constant times

```math
\sum_{j=0}^{a-1}e^{bj}.
```

Indeed, expand the recurrence into shifted copies of the absolute residuals and use the Euclidean triangle inequality. This estimates $`\|y\|/\|A^{\mathsf T}y\|`$ and therefore gives a lower gap bound.

### At and below the threshold

Increase $`s`$ from zero to $`1/2`$ with all fields one. Sweep a parameter $`x`$ from zero to one at that fixed $`s`$. The low and high values of $`d_i/s`$ are

```math
a(x)=e^{L(1-x)},\qquad b(x)=2e^{-Lx}.
```

Their ratio is $`R`$. For $`k=\lfloor nx\rfloor`$, give sites $`1,\ldots,k`$ the low value, sites after $`k+1`$ the high value, and interpolate site $`k+1`$ from high to low with fraction $`nx-k`$. At $`x=1`$ all sites are low. Finish by decreasing all fields to zero and raising $`s`$ to one.

During the sweep solve through site $`k+1`$ from the left and the rest from the right, omitting the equation containing the interpolated field. For $`k=n`$ use the left solve alone. The lengths are bounded by $`nx+1`$ and $`n(1-x)`$. The logarithms of the multipliers are bounded by $`L(1-x)`$ and $`Lx`$ respectively. For either length $`a`$ and its exponent $`b`$,

```math
ab\le nLx(1-x)+L\le nL/4+L.
```

Since $`b\ge0`$, the geometric sum is at most $`a\int_0^1 e^{abu}\,du`$, hence at most $`2\int_0^n e^{Lx/4}\,dx`$. The initial right solve and final left solve cost only $`O(n)`$. This proves the claimed order including $`R=2`$.

### Above the threshold

Take $`q_*=\min(2,\sqrt{R/2})`$. Raise $`s`$ to $`1/(2q_*)`$ with all fields one. Hold $`s`$ fixed and lower the fields from one to $`1/(2q_*^2)`$ one site at a time, starting at the pin. Then decrease the fields together to zero and raise $`s`$ to one. The contrast never exceeds $`2q_*^2`$.

On the converted side the forward multiplier is at most $`1/q_*`$. On the unconverted side the backward multiplier is also at most $`1/q_*`$. Omit the equation using the currently moving field as before. The initial and final legs satisfy the corresponding one-sided bounds. All used divisors are at least $`1/4`$. Thus amplification is at most a constant times

```math
\min\{n,(1-1/q_*)^{-1}\}.
```

Taking reciprocals proves the lower bound. Neither construction needs a bond measurement. The fronts need not obey the derivative budget of the [preparation problem](model.md).
