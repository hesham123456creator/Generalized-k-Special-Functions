import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 120


def beta_k(x, k):
    """Integral representation of the k-Nielsen beta function."""
    return mp.quad(
        lambda t: mp.exp(-x * t / k) / (1 + mp.exp(-t)),
        [0, mp.inf]
    )


def residual(x, y, k):
    """Residual in Theorem 2.9."""
    return (
        mp.log(2) * beta_k(x + y + k, k)
        - beta_k(x + k, k) * beta_k(y + k, k)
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
    mp.mpf("0"),
    mp.mpf("0.1"),
    mp.mpf("0.25"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
    mp.mpf("10"),
]


# ------------------------------------------------------------
# Boundary verification
# ------------------------------------------------------------

print("THEOREM 2.9: BOUNDARY VERIFICATION")
print("-" * 70)

boundary_pass = True

for k in k_values:
    boundary_residuals = []

    for a in ratios:
        x = a * k

        r_x0 = residual(x, mp.mpf("0"), k)
        r_0x = residual(mp.mpf("0"), x, k)

        boundary_residuals.extend([r_x0, r_0x])

    maximum_boundary_error = max(
        abs(r) for r in boundary_residuals
    )

    passed = maximum_boundary_error < mp.mpf("1e-100")
    boundary_pass = boundary_pass and passed

    print(
        f"k = {mp.nstr(k, 5):>6} | "
        f"maximum boundary error = "
        f"{mp.nstr(maximum_boundary_error, 12)} | "
        f"{'PASS' if passed else 'CHECK REQUIRED'}"
    )


# ------------------------------------------------------------
# Interior verification
# ------------------------------------------------------------

print("\nTHEOREM 2.9: INTERIOR VERIFICATION")
print("-" * 70)

interior_ratios = ratios[1:]
interior_results = {}
all_positive = True

for k in k_values:
    values = []

    for a in interior_ratios:
        for b in interior_ratios:
            x = a * k
            y = b * k

            value = residual(x, y, k)
            values.append((a, b, value))

            if value <= 0:
                all_positive = False

    interior_results[k] = values

    minimum_residual = min(v[2] for v in values)
    maximum_residual = max(v[2] for v in values)

    print(
        f"k = {mp.nstr(k, 5):>6} | "
        f"minimum residual = {mp.nstr(minimum_residual, 12)} | "
        f"maximum residual = {mp.nstr(maximum_residual, 12)}"
    )


# ------------------------------------------------------------
# Scaling verification
# ------------------------------------------------------------

print("\nTHEOREM 2.9: SCALING VERIFICATION")
print("-" * 70)

scaling_pass = True
reference_k = k_values[0]

for k in k_values[1:]:
    maximum_difference = mp.mpf("0")

    for a in interior_ratios:
        for b in interior_ratios:
            r1 = residual(a * k, b * k, k)
            r2 = residual(
                a * reference_k,
                b * reference_k,
                reference_k
            )

            maximum_difference = max(
                maximum_difference,
                abs(r1 - r2)
            )

    passed = maximum_difference < mp.mpf("1e-100")
    scaling_pass = scaling_pass and passed

    print(
        f"k = {mp.nstr(k, 5):>6} | "
        f"maximum difference = "
        f"{mp.nstr(maximum_difference, 12)} | "
        f"{'PASS' if passed else 'CHECK REQUIRED'}"
    )


# ------------------------------------------------------------
# Two-dimensional residual plot
# ------------------------------------------------------------

k_plot = mp.mpf("1")

plot_ratios = [
    mp.mpf(str(v))
    for v in np.linspace(0, 5, 61)
]

X, Y = np.meshgrid(
    [float(v) for v in plot_ratios],
    [float(v) for v in plot_ratios]
)

Z = np.zeros_like(X)

for i, a in enumerate(plot_ratios):
    for j, b in enumerate(plot_ratios):
        Z[j, i] = float(
            residual(a * k_plot, b * k_plot, k_plot)
        )

plt.figure(figsize=(9, 7))

contour = plt.contourf(X, Y, Z, levels=30)
plt.colorbar(contour, label=r"$R_k(x,y)$")

plt.xlabel(r"$x/k$")
plt.ylabel(r"$y/k$")
plt.title("Theorem 2.9: Nonnegative Residual")
plt.tight_layout()

plt.savefig(
    "k_nielsen_beta/theorem_2_9_residual.png",
    dpi=300
)

plt.close()


# ------------------------------------------------------------
# Final summary
# ------------------------------------------------------------

print("\nFINAL SUMMARY")
print("-" * 70)
print("Working precision: 120 decimal digits")
print("Boundary equality:", "PASS" if boundary_pass else "CHECK REQUIRED")
print("Interior positivity:", "PASS" if all_positive else "CHECK REQUIRED")
print("Scaling invariance:", "PASS" if scaling_pass else "CHECK REQUIRED")
print("Residual plot saved successfully.")
