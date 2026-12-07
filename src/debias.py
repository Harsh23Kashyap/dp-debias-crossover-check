"""M_U and M_SS standard deviations for a private mean (arXiv 2502.13314v4, Section 5), reimplemented from the text."""
import math

import mpmath as mp

mp.mp.dps = 60


def prior_weight_mean(prior, b, L):
    """Section 4.1 objective factorises for x < L <= q: the prior enters only through this weighted mean of 1/q."""
    num = sum(w * mp.e ** (-mp.mpf(q) / b) / q for q, w in prior.items() if q >= L)
    den = sum(w * mp.e ** (-mp.mpf(q) / b) for q, w in prior.items() if q >= L)
    return num / den


def fit_extension(cbar, b, L=1, k=10):
    """Coefficients p_r of g(x) = sum p_r (x - L)^r on x < L.

    h(x) = sum c_i (x - L)^i with c_0..c_2 fixed by h = 1/x to second order at L, and g = h - b^2 h''.
    c_3..c_k minimise int_{-inf}^0 (g(u) - cbar)^2 e^{u/b} du, a least-squares problem in closed form.
    """
    b, L, cbar = mp.mpf(b), mp.mpf(L), mp.mpf(cbar)
    n = k + 1
    A = mp.zeros(n, n)
    for i in range(n):
        A[i, i] = 1
        if i >= 2:
            A[i - 2, i] = -b ** 2 * i * (i - 1)
    fixed = [1 / L, -1 / L ** 2, 1 / L ** 3]
    moment = lambda r: (-1) ** r * mp.factorial(r) * b ** (r + 1)
    M = mp.matrix(n, n)
    for r in range(n):
        for s in range(n):
            M[r, s] = moment(r + s)
    p0 = mp.matrix(n, 1)
    for i, c in enumerate(fixed):
        for r in range(n):
            p0[r] += A[r, i] * c
    p0[0] -= cbar
    F = mp.matrix(n, n - 3)
    for j in range(3, n):
        for r in range(n):
            F[r, j - 3] = A[r, j]
    z = mp.lu_solve(F.T * M * F, -(F.T * M * p0))
    p = p0 + F * z
    p[0] += cbar
    return [p[r] for r in range(n)]


def _poly_mul(a, c):
    out = [mp.mpf(0)] * (len(a) + len(c) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(c):
            out[i + j] += x * y
    return out


def _poly_derivs(p, u):
    """Values of all derivatives of sum p_r u^r at u."""
    vals, cur = [], list(p)
    while cur:
        vals.append(sum(c * u ** r for r, c in enumerate(cur)))
        cur = [r * c for r, c in enumerate(cur)][1:]
    return vals


def g_moment(p, n, b, L, power):
    """E[g(n + Lap(0, b))^power] for the extended unbiased estimator of 1/n."""
    b, L, n = mp.mpf(b), mp.mpf(L), mp.mpf(n)
    poly = list(p) if power == 1 else _poly_mul(p, p)
    lo = min(n, L)
    # int_{-inf}^{lo} P(x - L) e^{(x - n)/b} dx / (2b) = e^{(lo - n)/b} sum_j (-1)^j b^{j+1} P^(j)(lo - L) / (2b)
    total = mp.e ** ((lo - n) / b) * sum((-1) ** j * b ** (j + 1) * d for j, d in enumerate(_poly_derivs(poly, lo - L))) / (2 * b)
    if n < L:
        # int_n^L P(x - L) e^{(n - x)/b} dx / (2b)
        dn, dL = _poly_derivs(poly, n - L), _poly_derivs(poly, mp.mpf(0))
        total += sum(b ** (j + 1) * (dn[j] - dL[j] * mp.e ** ((n - L) / b)) for j in range(len(dn))) / (2 * b)
    tail = lambda x: (1 / x - 2 * b ** 2 / x ** 3) ** power * mp.e ** (-abs(x - n) / b) / (2 * b)
    pts = [L, n, mp.inf] if n > L else [L, mp.inf]
    total += mp.quad(tail, pts)
    return total


def sd_mu(n, m, eps1, eps2, p, L=1):
    b = 1 / mp.mpf(eps1)
    s = mp.mpf(m) * n
    e1, e2 = g_moment(p, n, b, L, 1), g_moment(p, n, b, L, 2)
    var = (s ** 2 + 2 / mp.mpf(eps2) ** 2) * e2 - (s * e1) ** 2
    return float(mp.sqrt(var))


def sd_mss(n, eps2):
    beta, tau = eps2 / 12, math.sqrt(3) / eps2
    return math.sqrt(3) * tau * max(math.exp(-beta * (n - 1)), 1 / max(n, 1))


def crossover(rows):
    """Smallest n >= 1 from which SD(M_U) <= SD(M_SS) holds for every later n in rows."""
    ns = sorted(n for n in rows if n >= 1)
    first = None
    for n in ns:
        u, ss = rows[n]
        if u <= ss:
            first = n if first is None else first
        else:
            first = None
    return first
