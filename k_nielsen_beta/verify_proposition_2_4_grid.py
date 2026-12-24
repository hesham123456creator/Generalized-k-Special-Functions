import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

mp.mp.dps = 120

def beta_k(x, k):
    return mp.mpf("0.5") * (
        mp.digamma((x + k) / (2 * k))
        - mp.digamma(x / (2 * k))
    )

def functional_residual(x, k):
    return beta_k(x + k, k) + beta_k(x, k) - k / x

def reflection_residual(x, k):
    return (
        beta_k(x, k)
        + beta_k(k - x, k)
        - mp.pi / mp.sin(mp.pi * x / k)
    )

k_values = [
    mp.mpf("0.25"),
    mp.mpf("0.5"),
    mp.mpf("1"),
    mp.mpf("2"),
    mp.mpf("4"),
]

ratios_functional = [
    mp.mpf("0.05") + i * mp.mpf("9.95") / 199
    for i in range(200)
]

ratios_reflection = [
    mp.mpf("0.01") + i * mp.mpf("0.98") / 199
    for i in range(200)
]

functional_errors = []
reflection_errors = []

print("FUNCTIONAL EQUATION GRID VERIFICATION")
print("-" * 55)

for k in k_values:
    errors = [abs(functional_residual(r * k, k))
              for r in ratios_functional]
    functional_errors.extend(errors)
    print(f"k = {mp.nstr(k, 5):>6} | "
          f"maximum residual = {mp.nstr(max(errors), 8)}")

print("\nREFLECTION FORMULA GRID VERIFICATION")
print("-" * 55)

for k in k_values:
    errors = [abs(reflection_residual(r * k, k))
              for r in ratios_reflection]
    reflection_errors.extend(errors)
    print(f"k = {mp.nstr(k, 5):>6} | "
          f"maximum residual = {mp.nstr(max(errors), 8)}")

max_functional = max(functional_errors)
max_reflection = max(reflection_errors)

print("\nOVERALL RESULTS")
print("-" * 55)
print("Number of functional tests:", len(functional_errors))
print("Number of reflection tests:", len(reflection_errors))
print("Maximum functional residual:", mp.nstr(max_functional, 12))
print("Maximum reflection residual:", mp.nstr(max_reflection, 12))

tolerance = mp.mpf("1e-100")

print("\nFUNCTIONAL EQUATION:",
      "PASS" if max_functional < tolerance else "FAIL")
print("REFLECTION FORMULA:",
      "PASS" if max_reflection < tolerance else "FAIL")

# Plot 1: Functional equation residuals
plt.figure(figsize=(9, 5))

for k in k_values:
    errors = [
        max(abs(functional_residual(r * k, k)), mp.mpf("1e-120"))
        for r in ratios_functional
    ]
    plt.plot(
        [float(r) for r in ratios_functional],
        [float(mp.log10(e)) for e in errors],
        label=f"k = {mp.nstr(k, 4)}"
    )

plt.xlabel("x/k")
plt.ylabel(r"$\log_{10}|R_1(x,k)|$")
plt.title("Proposition 2.4: Functional Equation Residual")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("k_nielsen_beta/proposition_2_4_functional_residual.png",
            dpi=300)
plt.close()

# Plot 2: Reflection formula residuals
plt.figure(figsize=(9, 5))

for k in k_values:
    errors = [
        max(abs(reflection_residual(r * k, k)), mp.mpf("1e-120"))
        for r in ratios_reflection
    ]
    plt.plot(
        [float(r) for r in ratios_reflection],
        [float(mp.log10(e)) for e in errors],
        label=f"k = {mp.nstr(k, 4)}"
    )

plt.xlabel("x/k")
plt.ylabel(r"$\log_{10}|R_2(x,k)|$")
plt.title("Proposition 2.4: Reflection Formula Residual")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("k_nielsen_beta/proposition_2_4_reflection_residual.png",
            dpi=300)
plt.close()

print("\nPlots saved successfully.")
