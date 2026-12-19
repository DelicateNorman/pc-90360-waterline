"""Exact integer certificate. No special-function or floating-point library."""

from fractions import Fraction as Q

N = 31558664627678479963689093710764477813701358984464
K = 45138252394037694230557669754410228396241873147242
S = 10**160


# Enclosures are pairs [lo,hi], in units of 1/S.
def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def neg(x):
    return -x[1], -x[0]


def scale(x, n, d=1):
    assert n >= 0 and d > 0
    return (n * x[0]) // d, -((-n * x[1]) // d)


def mult(x, y):
    assert x[0] >= 0 and y[0] >= 0
    return x[0] * y[0] // S, -((-x[1] * y[1]) // S)


def div(x, y):
    assert x[0] >= 0 and y[0] > 0
    return x[0] * S // y[1], -((-x[1] * S) // y[0])


one = S, S


def atan_inv(n):
    total = (0, 0)
    for i in range(130):
        term = scale(one, 1, (2 * i + 1) * n ** (2 * i + 1))
        total = add(total, term if i % 2 == 0 else neg(term))
    tail = scale(one, 1, 261 * n**261)
    return total[0], total[1] + tail[1]


def trig(y, shift):
    assert 0 < y[0] <= y[1] < S
    term = y if shift else one
    total = (0, 0)
    for j in range(60):
        total = add(total, term if j % 2 == 0 else neg(term))
        m = shift + 2 * j
        term = scale(mult(mult(term, y), y), 1, (m + 1) * (m + 2))
    return total[0], total[1] + term[1]


def certificate(n, k):
    pi = add(scale(atan_inv(5), 16), neg(scale(atan_inv(239), 4)))
    assert n > 10**40 and k > 10**40 and 2 * k < 3 * n
    x = scale(pi, k, n)
    y = scale(pi, 3 * n - 2 * k, 2 * n)
    assert 4 * S < x[0] < x[1] < 5 * S
    sin, cos = trig(y, 1), trig(y, 0)
    ratio = div(cos, x)
    numerator = add(one, neg(mult(x, div(sin, cos))))
    g = div(scale(numerator, n * n), mult(pi, pi))
    assert Q(2172, 10000) < Q(ratio[0], S) <= Q(ratio[1], S) < Q(2173, 10000)
    assert Q(33118, 100000) < Q(g[0], S) <= Q(g[1], S) < Q(33120, 100000)
    return ratio, g


def display(interval):
    d = 10**50
    lo, hi = interval
    print(lo * d // S, -((-hi * d) // S), "in units of 1e-50")


if __name__ == "__main__":
    print("N", N, "k", K)
    r, g = certificate(N, K)
    print("absolute sinc and detuning:")
    display(r)
    display(g)
    # Simple rational bounds for the two margins, using only the stated boxes.
    p = Q(2172, 10000)
    q = Q(2173, 10000)
    left = p / 2 * (Q(1, 3) - Q(33120, 100000) - (q / 2) ** 2 / 8)
    right = 3 * p / 4 * (Q(33118, 100000) + (3 * p / 4) ** 2 / 8 - Q(1, 3))
    assert min(left, right) > Q(7, 100000)
    print("lower margins", left, right)
    for name, n, k in [
        ("N+1", N + 1, K),
        ("k-1", N, K - 1),
        ("double", 2 * N, 2 * K),
        ("half", N // 2, K // 2),
    ]:
        try:
            certificate(n, k)
        except AssertionError:
            print("reject", name)
        else:
            raise AssertionError(name)
