# Finite-chain checks

Run [verify.py](verify.py) from the repository root with NumPy and SciPy installed.

```sh
OPENBLAS_NUM_THREADS=1 python3 verification/verify.py
```

Tested with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. The thread setting keeps small dense matrix operations inexpensive. The script uses a fixed random seed and reads no external data.

## Two ways to evolve the spins

For up to seven spins, the script builds the Hamiltonian in the computational basis and evolves all amplitudes. It independently solves the reduced real equations, then compares the gap, final magnetization and mean number of violated terms. The absolute tolerances are $`10^{-10}`$ for gaps and $`10^{-6}`$ for observables. The uniform chain at half field and unit bonds also checks the exact gap $`2\sin(\pi/(2n+2))`$.

Let $`V`$ count a down spin at the pinned end plus one for each disagreeing neighboring pair at readout. Only the all-up string has zero violations. Success also requires the far spin to point up. Hence

```math
1-\mathbb E[V]\le P_{\mathrm{all}}\le
\frac{1+\langle Z_n\rangle}{2}.
```

For 24 spins with bonds 1 through 11 of strength one and bonds 12 through 23 of strength two, both schedules run for 160 time units. Each uses the same three equal-duration stages, with quintic interpolation. The first stage ends at $`s=1/2`$ and $`d_i=\min(J_i,R)/R`$, taking $`J_n=1`$. The second removes the transverse fields and the third raises $`s`$ to one.

| Contrast | Estimated lower bound | Estimated upper bound |
| --- | ---: | ---: |
| 1 | 0.462698 | 0.501157 |
| 2 | 0.917192 | 0.918058 |

The inequalities are exact. The entries are rounded numerical evaluations without certified integration errors.

## The critical schedule

The final test uses the twofold field range with a separate clock that slows down near the critical point. It normalizes the clock by quadrature, solves its differential equation, checks the endpoints and the accumulated time at the join, and samples the first and second derivatives. The clock checks include chains of up to 8,192 spins. Only a scalar time variable is needed for this part.

The six-spin step chain also admits a direct comparison. At times 24 and 60 the full spin equation gives success probabilities of about 0.624 and 0.889. The script compares the two observables above against the reduced evolution at both times.

## Contraction and scale

The script enumerates the classical configurations for up to four dimers. Duplicating each merged spin recovers the original energy up to the constant $`-2m`$. It then compares the original and reduced gaps at the **same** global drive $`(1-s)/s=\sqrt{5/4}`$. For 128 dimers with a 128-spin tail these gaps are about 0.12747 and $`1.40\times10^{-7}`$, respectively. Each value is for this one point on the path.

For the moving front, the script checks the field range, monotonicity and joins numerically. It prints the smallest sampled gap divided by the predicted scale for three lengths and four contrast values. A sampled minimum upper-bounds the continuous minimum. These tests illustrate the [analytical results](../README.md) and cannot establish the asymptotic laws.
