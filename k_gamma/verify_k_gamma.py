"""
High-precision verification of fundamental k-Gamma properties.

Precision: 80 decimal digits
Library: mpmath
"""

import mpmath as mp

mp.mp.dps = 80


def gamma_k(k, x):
    """Return the k-Gamma function using its scaling identity."""
    return k ** (x / k - 1) * mp.gamma(x / k)


def report(name, residual, tolerance):
    """Print a numerical verification result."""
    passed = abs(residual) < tolerance
    status = "PASS" if passed else "FAIL"

    print(f"{name}: {status}")
    print(f"    Residual: {mp.nstr(residual, 12)}")

    return passed


def main():
    tolerance = mp.mpf("1e-65")
    results = []

    print("=" * 65)
    print("HIGH-PRECISION k-GAMMA VERIFICATION")
    print("=" * 65)
    print(f"Working precision: {mp.mp.dps} decimal digits\n")

    cases = [
        (mp.mpf("0.5"), mp.mpf("1.3")),
        (mp.mpf("2.0"), mp.mpf("3.7")),
        (mp.mpf("5.0"), mp.mpf("0.8")),
        (mp.mpf("0.25"), mp.mpf("10.0")),
    ]

    # 1. Scaling identity: integral representation versus formula.
    print("1. SCALING IDENTITY")
    for k, x in cases:
        integral = mp.quad(
            lambda t: t ** (x - 1) * mp.exp(-t**k / k),
            [0, mp.inf],
        )
        formula = gamma_k(k, x)
        results.append(
            report(f"   k={k}, x={x}", integral - formula, tolerance)
        )

    # 2. Normalization.
    print("\n2. NORMALIZATION")
    k_values = [
        mp.mpf("0.01"), mp.mpf("0.25"), mp.mpf("0.5"),
        mp.mpf("1"), mp.mpf("2"), mp.mpf("5"),
        mp.mpf("10"), mp.mpf("100"),
    ]

    for k in k_values:
        results.append(
            report(f"   k={k}", gamma_k(k, k) - 1, tolerance)
        )

    # 3. Recurrence.
    print("\n3. RECURRENCE")
    for k, x in cases:
        residual = gamma_k(k, x + k) - x * gamma_k(k, x)
        results.append(
            report(f"   k={k}, x={x}", residual, tolerance)
        )

    # 4. Reflection formula.
    print("\n4. REFLECTION FORMULA")
    reflection_cases = [
        (mp.mpf("0.5"), mp.mpf("0.2")),
        (mp.mpf("2"), mp.mpf("0.7")),
        (mp.mpf("5"), mp.mpf("3.1")),
        (mp.mpf("0.25"), mp.mpf("0.1")),
    ]

    for k, x in reflection_cases:
        lhs = gamma_k(k, x) * gamma_k(k, k - x)
        rhs = mp.pi / (k * mp.sin(mp.pi * x / k))
        results.append(
            report(f"   k={k}, x={x}", lhs - rhs, tolerance)
        )

    # 5. Duplication formula.
    print("\n5. DUPLICATION FORMULA")
    for k, x in cases:
        lhs = gamma_k(k, x / 2) * gamma_k(k, (x + k) / 2)
        rhs = (
            mp.sqrt(mp.pi / k)
            * 2 ** (1 - x / k)
            * gamma_k(k, x)
        )
        results.append(
            report(f"   k={k}, x={x}", lhs - rhs, tolerance)
        )

    # 6. Strict logarithmic convexity.
    print("\n6. STRICT LOGARITHMIC CONVEXITY")
    for k, x in cases:
        second_derivative = mp.polygamma(1, x / k) / k**2
        passed = second_derivative > 0
        status = "PASS" if passed else "FAIL"

        print(f"   k={k}, x={x}: {status}")
        print(
            "       Second derivative:",
            mp.nstr(second_derivative, 20),
        )
        results.append(passed)

    # 7. Convexity inequality.
    print("\n7. CONVEXITY INEQUALITY")
    convexity_cases = [
        (mp.mpf("0.5"), mp.mpf("0.7"),
         mp.mpf("2.3"), mp.mpf("0.3")),
        (mp.mpf("2"), mp.mpf("1.1"),
         mp.mpf("5.2"), mp.mpf("0.6")),
        (mp.mpf("5"), mp.mpf("0.2"),
         mp.mpf("4.8"), mp.mpf("0.75")),
    ]

    for k, x, y, lam in convexity_cases:
        lhs = gamma_k(k, lam * x + (1 - lam) * y)
        rhs = gamma_k(k, x) ** lam * gamma_k(k, y) ** (1 - lam)

        difference = rhs - lhs
        passed = difference >= 0

        print(f"   k={k}: {'PASS' if passed else 'FAIL'}")
        print("       RHS - LHS:", mp.nstr(difference, 20))
        results.append(passed)

    print("\n" + "=" * 65)
    passed_count = sum(results)
    total_count = len(results)

    print(f"FINAL RESULT: {passed_count}/{total_count} tests passed.")

    if all(results):
        print("ALL NUMERICAL VERIFICATIONS PASSED.")
    else:
        print("WARNING: SOME TESTS FAILED.")

    print("=" * 65)


if __name__ == "__main__":
    main()
