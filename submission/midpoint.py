"""Independent sign test: differentiate the curvature at the chord endpoints.
Use ball arithmetic and one explicit iteration, not Fourier projection of sine.
"""

from flint import arb as R, ctx

N = 31558664627678479963689093710764477813701358984464
K = 45138252394037694230557669754410228396241873147242


def run(precision):
    ctx.prec = precision
    a = R.pi() / N
    x = a * K
    c = (1 - x * x.cos() / x.sin()) / a**2
    r = x.sin() / x
    print("precision", precision, "detuning", c.str(33), "sinc", r.str(26))
    assert R("0.33118") < c < R("0.33120")
    assert R("-0.2173") < r < R("-0.2172")
    for A, sign in [(R(1) / 2, -1), (R(3) / 4, 1)]:
        coeff = [R(1), A, A**2 / (4 * K**2), A**3 / (64 * K**2)]
        f = sum(C * (i * x).cos() for i, C in enumerate(coeff))
        df = -sum(i * C * (i * x).sin() for i, C in enumerate(coeff))
        ddf = -sum(i * i * C * (i * x).cos() for i, C in enumerate(coeff))
        beta = a + sum(coeff[i] * (i * x).sin() / i for i in [1, 2, 3]) / K
        phi = f * df * beta.cos() - K * ddf * beta.sin()
        err = R(10000) / K**4
        assert df > R(".4") and sign * phi > err + a**2 / 5000
        B = A * r
        projected = B * (R(1) / 3 - c - B**2 / 8)
        assert abs(phi / a**2 - x * projected) < R("1e-65")
        print("amplitude", A.str(4), "scaled midpoint test", (phi / a**2).str(30))
    print("analytic error on the scaled midpoint test at most", (err / a**2).str(6))


if __name__ == "__main__":
    for bits in [640, 896]:
        run(bits)
