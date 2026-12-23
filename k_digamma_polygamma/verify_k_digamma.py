"""
High-precision verification of the k-digamma and k-polygamma
series and integral representations.

Precision: 80 decimal digits
Library: mpmath
"""

import mpmath as mp


mp.mp.dps = 80


def psi_k(x, k):
    """k-digamma from the scaling relation."""
    return (mp.log(k) + mp.digamma(x / k)) / k


def psi_k_series(x, k):
    """Convergent series representation of k-digamma."""
    return (
        (mp.log(k) - mp.euler) / k
        - 1 / x
        + mp.nsum(
            lambda n: x / (n * k * (x + n * k)),
            [1, mp.inf],
        )
    )


def psi_k_integral(x, k):
    """Integral representation of k-digamma."""
    integrand = lambda u: (
        mp.exp(-k * u) - mp.exp(-x * u)
    ) / (1 - mp.exp(-k * u))

    return (
        (mp.log(k) - mp.euler) / k
        + mp.quad(integrand, [0, 1, mp.inf])
    )


def polygamma_k_series(m, x, k):
    """Series representation of the k-polygamma."""
    return (
        (-1) ** (m + 1)
        * mp.factorial(m)
        * mp.nsum(
            lambda n: 1 / (x + n * k) ** (m + 1),
            [0, mp.inf],
        )
    )


def polygamma_k_integral(m, x, k):
    """Integral representation of the k-polygamma."""
    integrand = lambda t: (
        t**m * mp.exp(-x * t) / (1 - mp.exp(-k * t))
    )

    return (
        (-1) ** (m + 1)
        * mp.quad(integrand, [0, 1, mp.inf])
    )


def check_close(name, value1, value2, tolerance=mp.mpf("1e-65")):
    """Compare two high-precision numerical values."""
    error = abs(value1 - value2)
    passed = error < tolerance

    print(f"{name:<42} {'PASS' if passed else 'FAIL'}")
    print(f"  Absolute error: {mp.nstr(error, 8)}")

    return passed

def verify_recurrence_relations():
    """Verify the first three k-digamma recurrence relations."""

    print()
    print("PART III: RECURRENCE RELATIONS")
    print("-" * 75)

    total = 0
    passed = 0

    for k in [
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("2"),
        mp.mpf("5"),
    ]:
        for x in [
            mp.mpf("0.7"),
            mp.mpf("2.3"),
            mp.mpf("5"),
        ]:

            # Digamma recurrence
            lhs = psi_k(x + k, k)
            rhs = psi_k(x, k) + 1 / x

            total += 1
            passed += check_close(
                f"Digamma recurrence (k={k}, x={x})",
                lhs,
                rhs,
            )

            # First derivative recurrence
            lhs = mp.polygamma(1, (x + k) / k) / k**2
            rhs = mp.polygamma(1, x / k) / k**2 - 1 / x**2

            total += 1
            passed += check_close(
                f"First derivative recurrence (k={k}, x={x})",
                lhs,
                rhs,
            )

            # Second derivative recurrence
            lhs = mp.polygamma(2, (x + k) / k) / k**3
            rhs = mp.polygamma(2, x / k) / k**3 + 2 / x**3

            total += 1
            passed += check_close(
                f"Second derivative recurrence (k={k}, x={x})",
                lhs,
                rhs,
            )

    print(f"\nRecurrence tests: {passed}/{total} passed.")
    return passed, total

def verify_derivative_signs():
    """Verify the strict alternating sign pattern of k-polygamma."""

    print()
    print("PART IV: POLYGAMMA DERIVATIVE SIGN VERIFICATION")
    print("-" * 75)

    total = 0
    passed = 0

    k_values = [
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("2"),
        mp.mpf("5"),
    ]

    x_values = [
        mp.mpf("0.7"),
        mp.mpf("2.3"),
        mp.mpf("5"),
    ]

    for m in range(1, 9):
        expected_sign = (-1) ** (m + 1)

        for k in k_values:
            for x in x_values:
                value = (
                    mp.polygamma(m, x / k)
                    / k ** (m + 1)
                )

                signed_value = expected_sign * value
                is_positive = signed_value > 0

                total += 1
                passed += int(is_positive)

                print(
                    f"m={m}, k={k}, x={x}: "
                    f"{'PASS' if is_positive else 'FAIL'}"
                )

    print(f"\nDerivative sign tests: {passed}/{total} passed.")
    return passed, total

def main():
    print("=" * 75)
    print("HIGH-PRECISION VERIFICATION OF k-DIGAMMA AND k-POLYGAMMA")
    print("=" * 75)
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print()

    k_values = [
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("2"),
        mp.mpf("5"),
    ]

    x_values = [
        mp.mpf("0.7"),
        mp.mpf("2.3"),
        mp.mpf("5"),
    ]

    total = 0
    passed = 0

    print("PART I: k-DIGAMMA REPRESENTATIONS")
    print("-" * 75)

    for k in k_values:
        for x in x_values:
            reference = psi_k(x, k)

            series = psi_k_series(x, k)
            total += 1
            passed += check_close(
                f"Digamma series (k={k}, x={x})",
                reference,
                series,
            )

            integral = psi_k_integral(x, k)
            total += 1
            passed += check_close(
                f"Digamma integral (k={k}, x={x})",
                reference,
                integral,
            )

    print()
    print("PART II: k-POLYGAMMA REPRESENTATIONS")
    print("-" * 75)

    for m in [1, 2, 3]:
        for k in k_values:
            for x in x_values:
                reference = (
                    mp.polygamma(m, x / k) / k ** (m + 1)
                )

                series = polygamma_k_series(m, x, k)
                total += 1
                passed += check_close(
                    f"Polygamma series (m={m}, k={k}, x={x})",
                    reference,
                    series,
                )

                integral = polygamma_k_integral(m, x, k)
                total += 1
                passed += check_close(
                    f"Polygamma integral (m={m}, k={k}, x={x})",
                    reference,
                    integral,
                )

    # Run recurrence verification
    recurrence_passed, recurrence_total = verify_recurrence_relations()
    passed += recurrence_passed
    total += recurrence_total

    # Run derivative sign verification
    sign_passed, sign_total = verify_derivative_signs()
    passed += sign_passed
    total += sign_total
    
    print()
    print("=" * 75)
    print(f"FINAL RESULT: {passed}/{total} tests passed.")

    if passed == total:
        print("ALL NUMERICAL VERIFICATIONS PASSED.")
    else:
        print("SOME TESTS FAILED. INVESTIGATION REQUIRED.")

    print("=" * 75)


if __name__ == "__main__":
    main()
