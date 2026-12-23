"""Finite checks for the pinned Ising chain. Run with Python, NumPy and SciPy."""

import platform

import numpy as np
import scipy
from numpy.testing import assert_allclose
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigvalsh, svdvals


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def gap(J, s, d):
    """Twice the least row singular value, including the left boundary field."""
    n = len(J) + 1
    B = np.zeros((n, n + 1))
    i = np.arange(n)
    B[i, i] = s * np.r_[1.0, J]
    B[i, i + 1] = -d
    return 2 * svdvals(B)[-1]


def basis(n):
    """One column per bit string, spin 1 in the least significant bit."""
    b = np.arange(1 << n)
    masks = 1 << np.arange(n)[:, None]
    return 1 - 2 * ((b & masks) != 0), b ^ masks


def classical(J, z):
    return -z[0] - J @ (z[:-1] * z[1:])


def dense_gap(J, s, d):
    z, flips = basis(len(d))
    H = np.diag(s * classical(J, z))
    for h, row in zip(d, flips):
        H[np.arange(len(H)), row] -= h
    levels = eigvalsh(H, subset_by_index=[0, 1])
    return levels[1] - levels[0]


def linear(n):
    return lambda u: (u, np.full(n, 1 - u))


def informed(J, R):
    """Smooth monotone schedule. It uses at most twofold contrast."""
    r = min(R, 2.0)
    c = np.minimum(np.r_[J, 1.0], r) / r

    def schedule(u):
        k = min(int(3 * u), 2)
        v = 3 * u - k
        a = v**3 * (10 + v * (-15 + 6 * v))
        if k == 0:
            return a / 2, 1 - a * (1 - c)
        if k == 1:
            return 0.5, (1 - a) * c
        return (1 + a) / 2, np.zeros_like(c)

    return schedule


def front(n, R):
    """Bond-independent path. Each interior segment moves past one spin."""
    L = np.log(2.0 / R)
    q = min(2.0, np.sqrt(R / 2)) if R > 2 else 1.0
    s0 = 1 / (2 * q)
    low_end = 1 / (2 * q**2)

    def schedule(u):
        if u < 1 / 3:
            return 3 * u * s0, np.ones(n)
        if u >= 2 / 3:
            v = 3 * u - 2
            return s0 + (1 - s0) * v, np.full(n, (1 - v) * low_end)
        x = 3 * u - 1
        if R <= 2:
            low, high = 0.5 * np.exp(L * (1 - x)), np.exp(-L * x)
        else:
            low, high = low_end, 1.0
        fraction = np.clip(n * x - np.arange(n), 0, 1)
        return s0, high - fraction * (high - low)

    return schedule


def integrate(rhs, initial, T):
    result = solve_ivp(lambda u, y: T * rhs(u, y), (0, 1), initial,
                       method="DOP853", atol=2e-12, rtol=2e-10, t_eval=[1.0])
    require(result.success, result.message)
    return result.y[:, -1]


def spin_dynamics(J, path, T):
    """Direct evolution of all computational-basis amplitudes."""
    n = len(J) + 1
    z, flips = basis(n)
    energy = classical(J, z)
    violations = (1 - z[0]) / 2 + (z[:-1] != z[1:]).sum(axis=0)

    def rhs(u, psi):
        s, d = path(u)
        return -1j * (s * energy * psi - d @ psi[flips])

    psi = integrate(rhs, np.full(1 << n, 2.0**(-n / 2), complex), T)
    p = abs(psi)**2
    assert_allclose(p.sum(), 1, atol=2e-8, rtol=0)
    return z[-1] @ p, violations @ p, p[0]


def chain_dynamics(J, path, T):
    """Endpoint magnetization and expected number of violated final terms."""
    n = len(J) + 1
    h = np.r_[1.0, J]
    size = 2 * n + 1

    def rhs(u, flat):
        s, d = path(u)
        edges = np.empty(2 * n)
        edges[::2], edges[1::2] = 2 * s * h, 2 * d
        y = flat.reshape(size, size)
        dy = np.zeros_like(y)
        dy[1:] = edges[:, None] * y[:-1]
        dy[:-1] -= edges[:, None] * y[1:]
        return dy.ravel()

    O = integrate(rhs, np.eye(size).ravel(), T).reshape(size, size)
    assert_allclose(O @ O.T, np.eye(size), atol=2e-6, rtol=0)
    # The initially paired axes are (1,2), (3,4), ..., (2n-1,2n).
    # Read out (0,1), (2,3), ..., (2n-2,2n-1) after rotating both indices.
    a, b = O[:-1:2], O[1::2]
    pairs = (a[:, 1::2] * b[:, 2::2] - a[:, 2::2] * b[:, 1::2]).sum(axis=1)
    return O[-1, 0], (1 - pairs).sum() / 2


def step(n, b=2.0):
    return np.where(np.arange(1, n) < n // 2, 1.0, b)


def dimers(m):
    return np.r_[np.tile([2.0, 1.0], m - 1), 2.0, np.full(m, 1.25)]


def check_spins():
    for n in (1, 2, 5, 16, 64):
        actual = gap(np.ones(n - 1), 0.5, np.full(n, 0.5))
        assert_allclose(actual, 2 * np.sin(np.pi / (2 * n + 2)), atol=1e-12, rtol=0)

    g_error = dyn_error = 0.0
    rng = np.random.default_rng(4921)
    for n in (1, 2, 3, 5, 7):
        J = rng.uniform(1, 2, n - 1)
        for s, d in [(0, np.ones(n)), (1, np.zeros(n)), (0.47, rng.uniform(0.4, 0.9, n))]:
            g_error = max(g_error, abs(gap(J, s, d) - dense_gap(J, s, d)))
        for path in (linear(n), informed(J, 1.7)):
            t = 3.5 + n
            z, v, p = spin_dynamics(J, path, t)
            zr, vr = chain_dynamics(J, path, t)
            dyn_error = max(dyn_error, abs(z - zr), abs(v - vr))
            require(1 - vr - 1e-6 <= p <= (1 + zr) / 2 + 1e-6, "probability bounds")
    print(f"Spin comparisons: largest gap error {g_error:.2e}, observable error {dyn_error:.2e}")
    require(g_error < 1e-10 and dyn_error < 1e-6, "direct spin comparison")


def check_contraction():
    for m in (1, 2, 3, 4):
        z, _ = basis(2 * m)
        lifted = np.vstack((z[:m].repeat(2, axis=0), z[m:]))
        J = dimers(m)
        original = classical(J, basis(3 * m)[0])
        reduced = classical(step(2 * m, 1.25), z)
        assert_allclose(classical(J, lifted), reduced - 2 * m, atol=0, rtol=0)
        for e in (original, reduced):
            require(np.array_equal(np.flatnonzero(e == e.min()), [0]), "unique all-up minimum")

    print("Dimer contraction at g=sqrt(5/4): m, original gap, reduced gap")
    q = np.sqrt(1.25)
    star = 1 / (1 + q)
    for m in (8, 16, 32, 64, 128):
        J = dimers(m)
        for s in np.linspace(0, 1, 11):
            before = gap(J, s, np.full(3 * m, 1 - s))
            require(before >= 2 / ((2 + np.sqrt(2)) * 3 * m) - 1e-12, "pre-merge bound")
        before = gap(J, star, np.full(3 * m, 1 - star))
        after = gap(step(2 * m, 1.25), star, np.full(2 * m, 1 - star))
        x = q ** (-abs(np.arange(1, 2 * m + 1) - m))
        upper = 2 * np.sqrt(2) * star * q**(1 - m) / np.linalg.norm(x)
        require(0 < after <= upper + 1e-12, "post-merge trial vector")
        print(f"  {m:3d}  {before:.8g}  {after:.8g}")


def check_front():
    print("Bond-blind path on the step chain: sampled minimum gap / scaling function")
    print("    n      R=1     R=1.8     R=2     R=3")
    for n in (16, 32, 64):
        ratios = []
        # Sample knots, midpoints and both connecting segments.
        points = np.r_[np.linspace(0, 1/3, 17)[:-1], np.linspace(1/3, 2/3, 2*n + 1),
                       np.linspace(2/3, 1, 17)[1:]]
        for R in (1.0, 1.8, 2.0, 3.0):
            path = front(n, R)
            for u in np.linspace(1/3, 2/3, n + 1):
                sl, dl = path(u - 1e-12)
                sr, dr = path(u + 1e-12)
                assert_allclose(np.r_[sl, dl], np.r_[sr, dr], atol=1e-9, rtol=0)
            old_s, old_d = 0.0, np.ones(n)
            sampled = []
            for u in points:
                s, d = path(u)
                require(old_s - 1e-12 <= s <= 1 and np.all(d <= old_d + 1e-12), "monotonicity")
                require(d.min() >= 0 and d.max() <= R * d.min() + 1e-12, "contrast")
                sampled.append(gap(step(n), s, d))
                old_s, old_d = s, d
            assert_allclose([sampled[0], sampled[-1]], [2, 2], atol=1e-12, rtol=0)
            L = np.log(2 / R)
            integral = n if L == 0 else 4 * np.expm1(n * L / 4) / L
            ratios.append(min(sampled) * (1 + integral))
        print(f"  {n:3d}  " + "  ".join(f"{x:7.3f}" for x in ratios))


def critical_clock(n):
    """Normalize dt/dτ by quadrature, then solve for t as a function of u."""
    def density(t):
        g = np.hypot(t - 1 / 3, 1 / n)
        return g**(-0.5) + 0.01 * n**(-0.25) * g**(-1.25)

    L = quad(density, 0, 1, points=[1 / 3], epsabs=2e-12, epsrel=2e-12)[0]

    def rates(u):
        r = np.minimum(1, (u - 0.25) / 0.3)
        return r**2 * (3 - 2 * r) / 0.6, 6 * r * (1 - r) / 0.18

    clock = solve_ivp(lambda u, t: L * rates(u)[0] / density(t), (0.25, 1), [0.0],
                      method="DOP853", dense_output=True, rtol=1e-12, atol=1e-14)
    require(clock.success, clock.message)
    u = np.linspace(0.25, 1, 2001)
    t = clock.sol(u)[0]
    require(np.all(np.diff(t) >= 0), "clock reversed")
    assert_allclose(t[[0, -1]], [0, 1], rtol=0, atol=1e-8)
    # At u=0.55, integrating the cubic rate gives τ=1/4.
    middle = quad(density, 0, clock.sol(0.55)[0], epsabs=2e-12, epsrel=2e-12)[0]
    assert_allclose(middle / L, 0.25, rtol=0, atol=1e-8)

    # Compare analytic rates on a grid with the derivative budget.
    g = np.hypot(t - 1 / 3, 1 / n)
    h = 0.01 * n**(-0.25) * g**(-0.75)
    v = 1 / density(t)
    v_dv = ((t - 1 / 3) / g) * (0.5 + 1.25 * h) / (1 + h)**3
    first, second = rates(u)
    dt = L * v * first
    d2t = L**2 * v_dv * first**2 + L * v * second
    require(0 < L < 2.89 and np.max(dt) < 6 and np.max(abs(d2t)) < 40,
            "critical ramp derivative budget")
    return clock.sol


def check_critical_ramp():
    # d moves from one to J/2, so the initial quintic's amplitude is at most 1/2.
    a = np.linspace(0, 1, 2001)
    require(2 * np.max(30 * a**2 * (1 - a)**2) < 4, "initial slope")
    require(8 * np.max(abs(60 * a * (1 - a) * (1 - 2 * a))) < 47, "initial curvature")
    for n in (1, 8, 64, 1024, 8192):
        critical_clock(n)

    J = step(6)
    c = np.r_[J, 1] / 2
    clock = critical_clock(len(c))

    def path(u):
        if u < 0.25:
            v = 4 * u
            return 0, 1 - (1 - c) * v**3 * (10 + v * (-15 + 6 * v))
        t = clock(u)[0]
        return t, (1 - t) * c

    for T in (24, 60):
        z, v, p = spin_dynamics(J, path, T)
        zr, vr = chain_dynamics(J, path, T)
        assert_allclose([zr, vr], [z, v], rtol=0, atol=1e-6)
        require(1 - vr - 1e-6 <= p <= (1 + zr) / 2 + 1e-6, "critical probability bounds")
        print(f"Critical schedule at n=6, T={T}: direct success {p:.6f}")


def check_preparation():
    n, T = 24, 160
    J = step(n)
    print(f"Informed schedules at n={n}, T={T}: R, lower and upper success estimates")
    for R in (1, 2):
        z, v = chain_dynamics(J, informed(J, R), T)
        lo, hi = 1 - v, (1 + z) / 2
        require(lo <= hi + 1e-6, "inconsistent probability estimates")
        require(hi < 0.52 if R == 1 else lo > 0.9, "finite preparation example")
        print(f"  {R}  {lo:.6f}  {hi:.6f}")


if __name__ == "__main__":
    print(f"Python {platform.python_version()}, NumPy {np.__version__}, SciPy {scipy.__version__}")
    check_spins()
    check_contraction()
    check_front()
    check_preparation()
    check_critical_ramp()
    print("All finite checks passed.")
