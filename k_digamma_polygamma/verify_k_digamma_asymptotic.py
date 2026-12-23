import mpmath as mp

mp.mp.dps = 80


def psi_k(k, x):
    """Exact k-digamma function from the scaling identity."""
    return (mp.log(k) + mp.digamma(x / k)) / k


def asymptotic_sum(k, x, N):
    """Relation (26), truncated after N Bernoulli terms."""
    result = mp.log(x) / k - mp.mpf(1) / (2 * x)

    for n in range(1, N + 1):
        result -= (
            k ** (2 * n - 1) * mp.bernoulli(2 * n)
            / (2 * n * x ** (2 * n))
        )

    return result


def exact_remainder(k, x, N):
    """Difference between the exact function and its expansion."""
    return psi_k(k, x) - asymptotic_sum(k, x, N)


def remainder_bound(k, x, N):
    """Theoretical strict upper bound."""
    return (
        abs(mp.bernoulli(2 * N + 2))
        * k ** (2 * N + 1)
        / ((2 * N + 2) * x ** (2 * N + 2))
    )


def verify_case(k, z, N):
    x = k * z

    remainder = exact_remainder(k, x, N)
    bound = remainder_bound(k, x, N)

    expected_sign = (-1) ** (N + 1)

    sign_ok = expected_sign * remainder > 0
    bound_ok = abs(remainder) < bound

    return sign_ok and bound_ok, remainder, bound


def main():
    k_values = [
        mp.mpf("0.5"),
        mp.mpf("1"),
        mp.mpf("2"),
        mp.mpf("5"),
    ]

    z_values = [
        mp.mpf("2"),
        mp.mpf("5"),
        mp.mpf("10"),
        mp.mpf("20"),
    ]

    orders = [1, 2, 3, 4]

    total = 0
    passed_count = 0
    failed_cases = []

    print("=" * 76)
    print("NUMERICAL VERIFICATION OF k-DIGAMMA ASYMPTOTIC EXPANSION")
    print("Relation (26): remainder sign and theoretical upper bound")
    print("=" * 76)
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print()

    for k in k_values:
        for z in z_values:
            for N in orders:
                total += 1

                passed, remainder, bound = verify_case(k, z, N)

                if passed:
                    passed_count += 1
                    status = "PASS"
                else:
                    status = "FAIL"
                    failed_cases.append((k, z, N, remainder, bound))

                print(
                    f"{status} | k={str(k):>4} | z={str(z):>4} "
                    f"| N={N} | remainder={mp.nstr(remainder, 10)} "
                    f"| bound={mp.nstr(bound, 10)}"
                )

    print()
    print("=" * 76)
    print(f"TOTAL TESTS: {total}")
    print(f"PASSED:      {passed_count}")
    print(f"FAILED:      {total - passed_count}")

    if failed_cases:
        print("\nFAILED CASES:")
        for k, z, N, remainder, bound in failed_cases:
            print(
                f"k={k}, z={z}, N={N}, "
                f"remainder={mp.nstr(remainder, 20)}, "
                f"bound={mp.nstr(bound, 20)}"
            )

    print("=" * 76)

    if passed_count == total:
        print("FINAL RESULT: ALL NUMERICAL TESTS PASSED.")
    else:
        print("FINAL RESULT: VERIFICATION FAILED.")


if __name__ == "__main__":
    main()
