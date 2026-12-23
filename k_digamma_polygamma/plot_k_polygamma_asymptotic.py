#!/usr/bin/env python3
"""Plot actual remainders and Euler–Maclaurin bounds for Relation (27)."""

from pathlib import Path
import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 80


def finite_expansion(s, k, x, n_terms):
    value = (
        (-1) ** (s - 1) * mp.factorial(s - 1) / (k * x**s)
        - (-1) ** s * mp.factorial(s) / (2 * x ** (s + 1))
    )
    for i in range(1, n_terms + 1):
        value += (
            (-1) ** (s + 1)
            * mp.factorial(s + 2 * i - 1)
            * k ** (2 * i - 1)
            * mp.bernoulli(2 * i)
            / (mp.factorial(2 * i) * x ** (s + 2 * i))
        )
    return value


def remainder_bound(s, k, x, n_terms):
    return (
        2 * mp.factorial(s) * mp.zeta(2 * n_terms)
        / (2 * mp.pi) ** (2 * n_terms)
        * mp.rf(s + 1, 2 * n_terms) / (s + 2 * n_terms)
        * k ** (2 * n_terms - 1) / x ** (s + 2 * n_terms)
    )


def exact_value(s, k, x):
    z = x / k
    return (-1) ** (s + 1) * mp.factorial(s) * mp.zeta(
        s + 1, z
    ) / k ** (s + 1)


def main():
    k = mp.mpf("1")
    n_terms = 2
    z_values = np.linspace(2.0, 20.0, 300)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    for ax, s in zip(axes, (1, 2, 3)):
        actual = []
        bounds = []
        for z_float in z_values:
            z = mp.mpf(str(z_float))
            x = k * z
            rem = exact_value(s, k, x) - finite_expansion(s, k, x, n_terms)
            actual.append(float(abs(rem)))
            bounds.append(float(remainder_bound(s, k, x, n_terms)))

        ax.plot(z_values, actual, label=r"Actual $|R_{N,s,k}(x)|$")
        ax.plot(z_values, bounds, "--", label="Euler–Maclaurin bound")
        ax.set_yscale("log")
        ax.set_xlabel(r"$z=x/k$")
        ax.set_title(fr"$s={s},\ k=1,\ N={n_terms}$")
        ax.grid(True, which="both", alpha=0.3)
        ax.legend(fontsize=8)

    fig.suptitle("Relation (27): actual remainder and rigorous upper bound")
    fig.tight_layout()
    output = Path(__file__).resolve().parents[1] / "figures" / "k_polygamma_asymptotic_remainder.png"
    fig.savefig(output, dpi=220, bbox_inches="tight")
    print(f"Saved: {output}")


if __name__ == "__main__":
    main()
