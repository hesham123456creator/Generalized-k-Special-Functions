import mpmath as mp

mp.mp.dps = 80

TOL = mp.mpf("1e-65")


def log_gamma_k(k, x):
    """Logarithm of the k-Gamma function."""
    return (x / k - 1) * mp.log(k) + mp.loggamma(x / k)


def asymptotic_sum(k, x, N):
    """Truncated expansion in Relation (25), through N Bernoulli terms."""
    z = x / k

    main_term = (
        mp.log(2 * mp.pi / k) / 2
        + (z - mp.mpf("0.5")) * mp.log(x)
        - z
    )

    correction = mp.fsum(
        k ** (2 * n - 1) * mp.bernoulli(2 * n)
        / (2 * n * (2 * n - 1) * x ** (2 * n - 1))
        for n in range(1, N + 1)
    )

    return main_term + correction


def remainder_bound(k, x, N):
    """Theoretical strict upper bound for the remainder."""
    return (
        abs(mp.bernoulli(2 * N + 2))
        * k ** (2 * N + 1)
        / ((2 * N + 2) * (2 * N + 1) * x ** (2 * N + 1))
    )


def verify_case(k, z, N):
    x = k * z

    exact = log_gamma_k(k, x)
    approximation = asymptotic_sum(k, x, N)

    remainder = exact - approximation
    bound = remainder_bound(k, x, N)

    expected_sign = (-1) ** N

    sign_ok = expected_sign * remainder > 0
    bound_ok = abs(remainder) < bound

    passed = sign_ok and bound_ok

    return passed, remainder, bound


def main():
    k_values = [mp.mpf(v) for v in ("0.5", "1", "2", "5")]
    z_values = [mp.mpf(v) for v in ("2", "5", "10", "20")]
    orders = [1, 2, 3, 4]

    total = 0
    passed_count = 0
    failed_cases = []

    print("=" * 72)
    print("NUMERICAL VERIFICATION OF k-GAMMA ASYMPTOTIC EXPANSION")
    print("Relation (25): remainder sign and theoretical upper bound")
    print("=" * 72)
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print(f"Tolerance for numerical diagnostics: {mp.nstr(TOL, 5)}")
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
                    f"| N={N} | remainder={mp.nstr(remainder, 8)} "
                    f"| bound={mp.nstr(bound, 8)}"
                )

    print()
    print("=" * 72)
    print(f"TOTAL TESTS: {total}")
    print(f"PASSED:      {passed_count}")
    print(f"FAILED:      {total - passed_count}")

    if failed_cases:
        print("\nFAILED CASES:")
        for k, z, N, remainder, bound in failed_cases:
            print(
                f"k={k}, z={z}, N={N}, "
                f"remainder={mp.nstr(remainder, 15)}, "
                f"bound={mp.nstr(bound, 15)}"
            )

    print("=" * 72)

    if passed_count == total:
        print("FINAL RESULT: ALL NUMERICAL TESTS PASSED.")
    else:
        print("FINAL RESULT: VERIFICATION FAILED.")


if __name__ == "__main__":
    main()
