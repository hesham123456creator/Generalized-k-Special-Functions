import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

mp.mp.dps = 120


def beta_k(u, k):
    """Integral representation of the k-Nielsen beta function."""
    return mp.quad(
        lambda t: mp.exp(-u * t / k) / (1 + mp.exp(-t)),
        [0, mp.inf]
    )


def residual(x, y, z, k):
    """Residual in Theorem 2.10."""
    return (
        beta_k(x, k) * beta_k(x + y + z, k)
        - beta_k(x + y, k) * beta_k(x + z, k)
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
    mp.mpf("0.1"),
    mp.mpf("0.25"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("5"),
    mp.mpf("10"),
]


# ------------------------------------------------------------
# Strict positivity verification
# ------------------------------------------------------------

print("THEOREM 2.10: STRICT POSITIVITY VERIFICATION")
print("-" * 75)

positivity_pass = True
minimum_residual_overall = mp.inf
maximum_residual_overall = mp.mpf("0")

for k in k_values:
    values = []

    for a in ratios:
        for b in ratios:
            for c in ratios:
                value = residual(a * k, b * k, c * k, k)
                values.append(value)

                if value <= 0:
                    positivity_pass = False

    minimum_residual = min(values)
    maximum_residual = max(values)

    minimum_residual_overall = min(
        minimum_residual_overall, minimum_residual
    )
    maximum_residual_overall = max(
        maximum_residual_overall, maximum_residual
    )

    print(
        f"k = {mp.nstr(k, 5):>6} | "
        f"minimum residual = {mp.nstr(minimum_residual, 12)} | "
        f"maximum residual = {mp.nstr(maximum_residual, 12)} | "
        f"{'PASS' if minimum_residual > 0 else 'CHECK REQUIRED'}"
    )


# ------------------------------------------------------------
# Scaling invariance verification
# ------------------------------------------------------------

print("\nTHEOREM 2.10: SCALING VERIFICATION")
print("-" * 75)

scaling_pass = True
reference_k = k_values[0]

for k in k_values[1:]:
    maximum_difference = mp.mpf("0")

    for a in ratios:
        for b in ratios:
            for c in ratios:
                r1 = residual(a * k, b * k, c * k, k)
                r2 = residual(
                    a * reference_k,
                    b * reference_k,
                    c * reference_k,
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
# Three-dimensional residual surface
# ------------------------------------------------------------

k_plot = mp.mpf("1")
c_plot = mp.mpf("1")

plot_ratios = [
    mp.mpf(str(v))
    for v in np.linspace(0.1, 5, 31)
]

X, Y = np.meshgrid(
    [float(v) for v in plot_ratios],
    [float(v) for v in plot_ratios]
)

Z = np.zeros_like(X)

for i, a in enumerate(plot_ratios):
    for j, b in enumerate(plot_ratios):
        Z[j, i] = float(
            residual(
                a * k_plot,
                b * k_plot,
                c_plot * k_plot,
                k_plot
            )
        )

fig = plt.figure(figsize=(11, 8))
ax = fig.add_subplot(111, projection="3d")

surface = ax.plot_surface(
    X, Y, Z,
    cmap="viridis",
    edgecolor="none",
    antialiased=True
)

fig.colorbar(
    surface,
    ax=ax,
    shrink=0.65,
    label=r"$R_k(x,y,z)$"
)

ax.set_xlabel(r"$x/k$")
ax.set_ylabel(r"$y/k$")
ax.set_zlabel(r"$R_k(x,y,z)$")
ax.set_title(
    r"Theorem 2.10: Residual Surface ($z/k=1$)"
)

plt.tight_layout()

plt.savefig(
    "k_nielsen_beta/theorem_2_10_residual.png",
    dpi=300
)

plt.close()


# ------------------------------------------------------------
# Final summary
# ------------------------------------------------------------

print("\nFINAL SUMMARY")
print("-" * 75)
print("Working precision: 120 decimal digits")
print(
    "Strict interior positivity:",
    "PASS" if positivity_pass else "CHECK REQUIRED"
)
print(
    "Scaling invariance:",
    "PASS" if scaling_pass else "CHECK REQUIRED"
)
print(
    "Overall minimum residual:",
    mp.nstr(minimum_residual_overall, 15)
)
print(
    "Overall maximum residual:",
    mp.nstr(maximum_residual_overall, 15)
)
print("Residual surface saved successfully.")
