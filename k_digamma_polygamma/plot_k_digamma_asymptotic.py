import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 50


def psi_k(k, x):
    return (mp.log(k) + mp.digamma(x / k)) / k


def asymptotic_sum(k, x, N):
    result = mp.log(x) / k - mp.mpf(1) / (2 * x)

    for n in range(1, N + 1):
        result -= (
            k ** (2 * n - 1) * mp.bernoulli(2 * n)
            / (2 * n * x ** (2 * n))
        )

    return result


def remainder_bound(k, x, N):
    return (
        abs(mp.bernoulli(2 * N + 2)) * k ** (2 * N + 1)
        / ((2 * N + 2) * x ** (2 * N + 2))
    )


def main():
    k = mp.mpf("1")
    z_values = np.linspace(2, 20, 250)

    fig, ax = plt.subplots(figsize=(11, 7))

    for N in range(1, 5):
        actual = []
        theoretical = []

        for z_float in z_values:
            z = mp.mpf(str(z_float))
            x = k * z

            remainder = psi_k(k, x) - asymptotic_sum(k, x, N)
            bound = remainder_bound(k, x, N)

            actual.append(float(abs(remainder)))
            theoretical.append(float(bound))

        ax.plot(
            z_values,
            actual,
            linewidth=2,
            label=f"Actual |R_N(x)|, N={N}"
        )
        ax.plot(
            z_values,
            theoretical,
            linestyle="--",
            linewidth=1.8,
            label=f"Upper bound, N={N}"
        )

    ax.set_yscale("log")
    ax.set_xlabel(r"$z=x/k$ (with $k=1$)", fontsize=12)
    ax.set_ylabel("Absolute remainder and upper bound", fontsize=12)
    ax.set_title(
        r"$k$-Digamma Asymptotic Remainder: Actual Error vs. Bound ($k=1$)",
        fontsize=13
    )
    ax.grid(True, which="both", linestyle=":", alpha=0.7)
    ax.legend(fontsize=9, ncol=2)
    fig.tight_layout()

    output = "figures/k_digamma_asymptotic_remainder.png"
    fig.savefig(output, dpi=300, bbox_inches="tight")
    plt.show()

    print(f"Graph saved to: {output}")


if __name__ == "__main__":
    main()
