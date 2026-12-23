import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 40

# Parameters
k_values = [0.5, 1.0, 2.0, 5.0]
x_values = np.linspace(0.15, 10, 500)

fig, axes = plt.subplots(3, 1, figsize=(11, 14))

for k in k_values:
    psi_values = []
    psi_prime_values = []
    psi_double_prime_values = []

    for x in x_values:
        x_mp = mp.mpf(str(x))
        k_mp = mp.mpf(str(k))

        psi = mp.digamma(x_mp / k_mp) / k_mp + mp.log(k_mp) / k_mp
        psi_prime = mp.polygamma(1, x_mp / k_mp) / k_mp**2
        psi_double_prime = mp.polygamma(2, x_mp / k_mp) / k_mp**3

        psi_values.append(float(psi))
        psi_prime_values.append(float(psi_prime))
        psi_double_prime_values.append(float(psi_double_prime))

    axes[0].plot(x_values, psi_values, label=f"k = {k}")
    axes[1].plot(x_values, psi_prime_values, label=f"k = {k}")
    axes[2].plot(x_values, psi_double_prime_values, label=f"k = {k}")

axes[0].set_title(r"$\psi_k(x)$: Strictly Increasing")
axes[0].set_ylabel(r"$\psi_k(x)$")

axes[1].set_title(r"$\psi_k'(x)$: Positive and Strictly Decreasing")
axes[1].set_ylabel(r"$\psi_k'(x)$")

axes[2].set_title(r"$\psi_k''(x)$: Strictly Negative")
axes[2].set_ylabel(r"$\psi_k''(x)$")
axes[2].set_xlabel("x")

for ax in axes:
    ax.grid(True, alpha=0.3)
    ax.legend()

fig.suptitle(
    "Monotonicity and Concavity of the k-Digamma Function",
    fontsize=14
)

fig.tight_layout(rect=[0, 0, 1, 0.97], h_pad=2.5)

plt.savefig(
    "figures/k_digamma_derivative_properties.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
