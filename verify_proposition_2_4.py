import mpmath as mp

# Set high precision
mp.mp.dps = 80


def beta_k(x, k):
    """Nantomah et al. k-extension of Nielsen's beta function."""
    return mp.mpf("0.5") * (
        mp.digamma((x + k) / 2 / k)
        - mp.digamma(x / 2 / k)
    )


# Test cases
functional_cases = [
    (mp.mpf("0.5"), mp.mpf("0.7")),
    (mp.mpf("1.0"), mp.mpf("2.0")),
    (mp.mpf("2.5"), mp.mpf("3.0")),
    (mp.mpf("5.0"), mp.mpf("0.25")),
    (mp.mpf("10.0"), mp.mpf("4.0")),
]

reflection_cases = [
    (mp.mpf("0.5"), mp.mpf("1.0")),
    (mp.mpf("1.0"), mp.mpf("2.5")),
    (mp.mpf("1.5"), mp.mpf("3.0")),
    (mp.mpf("2.0"), mp.mpf("5.0")),
    (mp.mpf("0.25"), mp.mpf("0.75")),
]

print("=" * 72)
print("PROPOSITION 2.4 — 80-DIGIT NUMERICAL VERIFICATION")
print("=" * 72)

# Functional equation
print("\n1. FUNCTIONAL EQUATION")
print("beta_k(x+k) = k/x - beta_k(x)\n")

functional_errors = []

for x, k in functional_cases:
    lhs = beta_k(x + k, k)
    rhs = k / x - beta_k(x, k)
    error = abs(lhs - rhs)
    functional_errors.append(error)

    print(f"x = {mp.nstr(x, 6)}, k = {mp.nstr(k, 6)}")
    print(f"Absolute error = {mp.nstr(error, 8)}")
    print()

# Reflection formula
print("\n2. REFLECTION FORMULA")
print("beta_k(x) + beta_k(k-x) = pi/sin(pi*x/k)\n")

reflection_errors = []

for x, k in reflection_cases:
    lhs = beta_k(x, k) + beta_k(k - x, k)
    rhs = mp.pi / mp.sin(mp.pi * x / k)
    error = abs(lhs - rhs)
    reflection_errors.append(error)

    print(f"x = {mp.nstr(x, 6)}, k = {mp.nstr(k, 6)}")
    print(f"Absolute error = {mp.nstr(error, 8)}")
    print()

# Final assessment
tol = mp.mpf("1e-70")

functional_pass = all(e < tol for e in functional_errors)
reflection_pass = all(e < tol for e in reflection_errors)

print("=" * 72)
print("FINAL RESULTS")
print("=" * 72)
print("Functional equation:", "PASS" if functional_pass else "FAIL")
print("Reflection formula:", "PASS" if reflection_pass else "FAIL")
print("Tolerance:", mp.nstr(tol))

if functional_pass and reflection_pass:
    print("\nPROPOSITION 2.4: NUMERICAL VERIFICATION PASSED")
else:
    print("\nPROPOSITION 2.4: NUMERICAL VERIFICATION FAILED")
