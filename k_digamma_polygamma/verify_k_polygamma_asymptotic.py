#!/usr/bin/env python3
"""High-precision verification of the k-polygamma asymptotic expansion (Relation 27)."""

import mpmath as mp

mp.mp.dps = 80
TOL = mp.mpf("1e-65")


def finite_expansion(s, k, x, n_terms):
    """Finite expansion through B_(2N)."""
    value = (
        (-1) ** (s - 1) * mp.factorial(s - 1) / (k * x**s)
        - (-1) ** s * mp.factorial(s) / (2 * x ** (s + 1))
    )
    for i in range(1, n_terms + 1):
        value += (
            (-1) ** (s + 1)
            * mp.factorial(s + 2 * i - 1)
            * k ** (2 * i - 1)
            * mp.bernoulli(2 * i)
            / (mp.factorial(2 * i) * x ** (s + 2 * i))
        )
    return value


def remainder_bound(s, k, x, n_terms):
    """Euler–Maclaurin absolute remainder bound."""
    return (
        2
        * mp.factorial(s)
        * mp.zeta(2 * n_terms)
        / (2 * mp.pi) ** (2 * n_terms)
        * mp.rf(s + 1, 2 * n_terms)
        / (s + 2 * n_terms)
        * k ** (2 * n_terms - 1)
        / x ** (s + 2 * n_terms)
    )


def exact_k_polygamma(s, k, x):
    """Exact value via the Hurwitz-zeta representation."""
    z = x / k
    return (-1) ** (s + 1) * mp.factorial(s) * mp.zeta(
        s + 1, z
    ) / k ** (s + 1)


def main():
    s_values = range(1, 6)
    k_values = (mp.mpf("0.5"), mp.mpf("1"), mp.mpf("2"), mp.mpf("5"))
    z_values = (2, 5, 10, 20)  # z=x/k
    n_values = range(1, 5)

    total = 0
    worst_ratio = mp.mpf("0")
    for s in s_values:
        for k in k_values:
            for z in z_values:
                x = k * z
                exact = exact_k_polygamma(s, k, x)
                for n_terms in n_values:
                    approximation = finite_expansion(s, k, x, n_terms)
                    remainder = exact - approximation
                    bound = remainder_bound(s, k, x, n_terms)
                    if abs(remainder) > bound * (1 + TOL):
                        raise AssertionError(
                            f"FAIL: s={s}, k={k}, x={x}, N={n_terms}; "
                            f"|R|={mp.nstr(abs(remainder), 20)}, "
                            f"bound={mp.nstr(bound, 20)}"
                        )
                    worst_ratio = max(worst_ratio, abs(remainder) / bound)
                    total += 1

    print("RELATION (27): HIGH-PRECISION VERIFICATION")
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print(f"Orders s: {list(s_values)}")
    print(f"k values: {[str(v) for v in k_values]}")
    print(f"x/k values: {list(z_values)}")
    print(f"Bernoulli truncation orders N: {list(n_values)}")
    print(f"PASS: {total}/{total} remainder-bound tests")
    print(f"Maximum observed |R|/bound: {mp.nstr(worst_ratio, 16)}")


if __name__ == "__main__":
    main()
