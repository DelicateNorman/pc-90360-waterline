"""Discovery aid only. The integer proof takes no approximated root as input."""

from mpmath import mp

mp.dps = 230
x = mp.findroot(lambda z: mp.sin(z) - z * mp.cos(z), (mp.mpf("4.4"), mp.mpf("4.6")))
u = x / mp.pi
a = u
n0, n, k0, k = 1, 0, 0, 1
for j in range(130):
    i = int(a)
    n0, n = n, i * n + n0
    k0, k = k, i * k + k0
    a = 1 / (a - i)
    if k - u * n <= 0:
        continue
    h = x * n * (k - u * n) / mp.pi
    mul = int(mp.sqrt(1 / (3 * h)))
    if not mul:
        continue
    N = n * mul
    K = k * mul
    if N < 100:
        continue
    mu = mp.pi / N
    detuning = (1 - K * mu / mp.tan(K * mu)) / mu**2
    z = (mp.mpf(1) / 3 - detuning) * 8 * (1 + x * x)
    if mp.mpf(".25") < z < mp.mpf(".5625"):
        print("convergent index, multiplier:", j, mul)
        print("N", N, "k", K)
        print("predicted amplitude", mp.nstr(mp.sqrt(z), 20))
        break
else:
    raise ArithmeticError("no candidate")
