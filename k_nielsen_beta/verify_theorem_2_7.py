import mpmath as mp
import matplotlib.pyplot as plt

mp.mp.dps = 120


def beta_k(x, k):
    """Integral representation of the k-Nielsen beta function."""
    return mp.quad(
        lambda t: mp.exp(-x * t / k) / (1 + mp.exp(-t)),
        [0, mp.inf]
    )


def signed_derivative(n, x, k):
    """
    Compute (-1)^n beta_k^(n)(x) from its positive integral.
    """
    return mp.quad(
        lambda t: (
            t**n * mp.exp(-x * t / k)
            / (k**n * (1 + mp.exp(-t)))
        ),
        [0, mp.inf]
    )


# ------------------------------------------------------------
# Parameters
# ------------------------------------------------------------

k_values = [
    mp.mpf("0.25"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("4"),
]

ratios = [
    mp.mpf("0.2"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
    mp.mpf("10"),
]

lambdas = [
    mp.mpf("0.2"),
    mp.mpf("0.5"),
    mp.mpf("0.8"),
]

derivative_orders = range(7)


# ------------------------------------------------------------
# Part (a): Logarithmic convexity
# ------------------------------------------------------------

print("THEOREM 2.7(a): LOGARITHMIC CONVEXITY")
print("-" * 65)

convexity_results = []
maximum_positive_residual = mp.mpf("0")

for k in k_values:
    residuals = []

    for a in ratios:
        for b in ratios:
            if a == b:
                continue

            x = a * k
            y = b * k

            beta_x = beta_k(x, k)
            beta_y = beta_k(y, k)

            for lam in lambdas:
                z = lam * x + (1 - lam) * y

                residual = (
                    beta_k(z, k)
                    - beta_x**lam * beta_y**(1 - lam)
                )

                residuals.append(residual)
                maximum_positive_residual = max(
                    maximum_positive_residual,
                    residual
                )

    convexity_results.append((k, residuals))

    print(
        f"k = {mp.nstr(k, 5):>6} | "
        f"maximum residual = {mp.nstr(max(residuals), 12)}"
    )

convexity_pass = maximum_positive_residual < mp.mpf("1e-100")

print("\nMaximum positive residual:",
      mp.nstr(maximum_positive_residual, 12))
print("LOGARITHMIC CONVEXITY:",
      "PASS" if convexity_pass else "CHECK REQUIRED")


# ------------------------------------------------------------
# Part (b): Complete monotonicity
# ------------------------------------------------------------

print("\nTHEOREM 2.7(b): COMPLETE MONOTONICITY")
print("-" * 65)

complete_results = {}
minimum_value = mp.inf
all_positive = True

for n in derivative_orders:
    values = []

    for k in k_values:
        for ratio in ratios:
            x = ratio * k
            value = signed_derivative(n, x, k)
            values.append((k, ratio, value))

            if value <= 0:
                all_positive = False

            minimum_value = min(minimum_value, value)

    complete_results[n] = values

    print(
        f"n = {n} | "
        f"minimum signed derivative = "
        f"{mp.nstr(min(v[2] for v in values), 12)}"
    )

print("\nOverall minimum signed derivative:",
      mp.nstr(minimum_value, 12))
print("COMPLETE MONOTONICITY:",
      "PASS" if all_positive else "CHECK REQUIRED")


# ------------------------------------------------------------
# Plot 1: Positive logarithmic-convexity gaps

plt.figure(figsize=(9, 5))

plot_floor = mp.mpf("1e-120")

for k, residuals in convexity_results:
    gaps = [-r for r in residuals]
    plotted_gaps = [
        max(gap, plot_floor) for gap in gaps
    ]

    plt.plot(
        range(len(plotted_gaps)),
        [float(mp.log10(gap)) for gap in plotted_gaps],
        label=f"k = {mp.nstr(k, 4)}"
    )

plt.xlabel("Test index")
plt.ylabel(r"$\log_{10}(G(x,y,\lambda,k))$")
plt.title("Theorem 2.7(a): Positive Log-Convexity Gap")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig(
    "k_nielsen_beta/theorem_2_7_log_convexity.png",
    dpi=300
)
plt.close()


# Plot 2: Complete monotonicity
# ------------------------------------------------------------

plt.figure(figsize=(9, 5))

for n in derivative_orders:
    x_values = [float(r) for r in ratios]
    y_values = []

    for ratio in ratios:
        values = [
            signed_derivative(n, ratio * k, k)
            for k in k_values
        ]
        y_values.append(float(mp.log10(min(values))))

    plt.plot(
        x_values,
        y_values,
        marker="o",
        label=f"n = {n}"
    )

plt.xlabel("x/k")
plt.ylabel(r"$\log_{10}\left((-1)^n\beta_k^{(n)}(x)\right)$")
plt.title("Theorem 2.7(b): Complete Monotonicity")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig(
    "k_nielsen_beta/theorem_2_7_complete_monotonicity.png",
    dpi=300
)
plt.close()


# ------------------------------------------------------------
# Final summary
# ------------------------------------------------------------

print("\nFINAL SUMMARY")
print("-" * 65)
print("Working precision: 120 decimal digits")
print("Logarithmic convexity:",
      "PASS" if convexity_pass else "CHECK REQUIRED")
print("Complete monotonicity:",
      "PASS" if all_positive else "CHECK REQUIRED")
print("Plots saved successfully.")
