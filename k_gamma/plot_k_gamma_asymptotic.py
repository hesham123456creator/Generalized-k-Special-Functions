import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 80


def log_gamma_k(k, x):
    z = x / k
    return (z - 1) * mp.log(k) + mp.loggamma(z)


def asymptotic_sum(k, x, N):
    z = x / k

    main = (
        mp.mpf("0.5") * mp.log(2 * mp.pi / k)
        + (z - mp.mpf("0.5")) * mp.log(x)
        - z
    )

    correction = mp.fsum(
        k ** (2 * n - 1) * mp.bernoulli(2 * n)
        / (2 * n * (2 * n - 1) * x ** (2 * n - 1))
        for n in range(1, N + 1)
    )

    return main + correction


def remainder_bound(k, x, N):
    return (
        abs(mp.bernoulli(2 * N + 2)) * k ** (2 * N + 1)
        / ((2 * N + 2) * (2 * N + 1) * x ** (2 * N + 1))
    )


def actual_remainder(k, x, N):
    return log_gamma_k(k, x) - asymptotic_sum(k, x, N)


def main():
    k = mp.mpf("1")
    orders = [1, 2, 3, 4]

    z_values = np.linspace(2, 20, 300)

    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    axes = axes.flatten()

    for ax, N in zip(axes, orders):
        actual_values = []
        bound_values = []

        for z_float in z_values:
            z = mp.mpf(str(z_float))
            x = k * z

            remainder = actual_remainder(k, x, N)
            bound = remainder_bound(k, x, N)

            actual_values.append(float(abs(remainder)))
            bound_values.append(float(bound))

        ax.plot(
            z_values,
            actual_values,
            linewidth=2,
            label=r"$|R_{N,k}(x)|$"
        )

        ax.plot(
            z_values,
            bound_values,
            "--",
            linewidth=2,
            label="Theoretical upper bound"
        )

        ax.set_yscale("log")
        ax.set_xlabel(r"$x/k$")
        ax.set_ylabel("Absolute remainder")
        ax.set_title(f"Truncation order N = {N}")
        ax.grid(True, which="both", alpha=0.3)
        ax.legend()

    fig.suptitle(
        r"k-Gamma asymptotic remainder verification ($k=1$)",
        fontsize=14
    )

    fig.tight_layout(rect=[0, 0, 1, 0.96])

    output_path = "figures/k_gamma_asymptotic_remainder.png"
    fig.savefig(output_path, dpi=300, bbox_inches="tight")

    print(f"Graph saved to: {output_path}")
    print("Parameter: k = 1")
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print(f"Truncation orders: {orders}")
    print("The graph compares the actual absolute remainder")
    print("with its theoretical upper bound.")

    plt.show()


if __name__ == "__main__":
    main()
