"""
Plot of log Gamma_k(x) for several k-values.

The figure illustrates the strict logarithmic convexity
of the k-Gamma function on (0, infinity).
"""

import os

import numpy as np
import matplotlib.pyplot as plt
import mpmath as mp

mp.mp.dps = 40


def gamma_k(k, x):
    """Compute the k-Gamma function using its scaling identity."""
    return k ** (x / k - 1) * mp.gamma(x / k)


def log_gamma_k(k, x):
    """Compute log(Gamma_k(x))."""
    return float(mp.log(gamma_k(mp.mpf(str(k)), mp.mpf(str(x)))))


def main():
    k_values = [0.5, 1.0, 2.0, 5.0]
    x_values = np.linspace(0.15, 10.0, 500)

    plt.figure(figsize=(10, 6))

    for k in k_values:
        y_values = [log_gamma_k(k, x) for x in x_values]

        plt.plot(
            x_values,
            y_values,
            linewidth=2,
            label=rf"$k={k}$",
        )

    plt.xlabel(r"$x$", fontsize=13)
    plt.ylabel(r"$\log \Gamma_k(x)$", fontsize=13)

    plt.title(
        r"Strict Logarithmic Convexity of $\Gamma_k(x)$",
        fontsize=15,
    )

    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)

    plt.xlim(0.15, 10.0)

    plt.tight_layout()

    output_dir = "figures"
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(
        output_dir,
        "k_gamma_log_convexity.png",
    )

    plt.savefig(output_path, dpi=300, bbox_inches="tight")

    print("Graph successfully generated.")
    print("Output:", output_path)
    print("k-values:", k_values)
    print("x-interval: [0.15, 10]")
    print("Resolution: 300 DPI")

    plt.show()


if __name__ == "__main__":
    main()
