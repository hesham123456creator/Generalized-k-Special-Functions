# Numerical Verification Report: k-Digamma and k-Polygamma Functions

## 1. Objective

This report documents the high-precision numerical verification of the fundamental representations, recurrence relations, and derivative-sign properties of the k-digamma and k-polygamma functions.

The computations were performed using Python and the mpmath library.

## 2. Computational Environment

- Programming language: Python
- Arbitrary-precision library: mpmath 1.3.0
- Working precision: 80 decimal digits
- Numerical comparison tolerance: \(10^{-65}\)
- Tested k-values:

\[
k\in\{0.5,1,2,5\}.
\]

- Tested x-values:

\[
x\in\{0.7,2.3,5.0\}.
\]

## 3. Verification of k-Digamma Representations

The following representations were compared:

### Scaling representation

\[
\psi_k(x)=
\frac{\log k}{k}
+\frac{1}{k}\psi\left(\frac{x}{k}\right).
\]

### Series representation

\[
\psi_k(x)=
\frac{\log k-\gamma}{k}
-\frac{1}{x}
+\sum_{n=1}^{\infty}
\frac{x}{nk(x+nk)}.
\]

### Integral representation

\[
\psi_k(x)=
\frac{\log k-\gamma}{k}
+\int_0^\infty
\frac{e^{-kt}-e^{-xt}}{1-e^{-kt}}\,dt.
\]

Both the series and integral representations were checked against the scaling representation.

**Result: 24/24 tests passed.**

## 4. Verification of k-Polygamma Representations

For derivative orders

\[
m=1,2,3,
\]

the series and integral representations were compared:

### Series

\[
\psi_k^{(m)}(x)=
(-1)^{m+1}m!
\sum_{n=0}^{\infty}
\frac{1}{(x+nk)^{m+1}}.
\]

### Integral

\[
\psi_k^{(m)}(x)=
(-1)^{m+1}
\int_0^\infty
\frac{t^m e^{-xt}}{1-e^{-kt}}\,dt.
\]

The computations covered all four k-values and three x-values.

**Result: 72/72 tests passed.**

## 5. Verification of Recurrence Relations

The following identities were checked:

### k-Digamma recurrence

\[
\psi_k(x+k)=\psi_k(x)+\frac{1}{x}.
\]

### First derivative recurrence

\[
\psi_k'(x+k)=\psi_k'(x)-\frac{1}{x^2}.
\]

### Second derivative recurrence

\[
\psi_k''(x+k)=\psi_k''(x)+\frac{2}{x^3}.
\]

All three relations were tested for each combination of the four k-values and three x-values.

**Result: 36/36 tests passed.**

## 6. Verification of the Alternating Derivative-Sign Pattern

The analytical result is

\[
\boxed{
(-1)^{m+1}\psi_k^{(m)}(x)>0,
\qquad m\geq1.
}
\]

Numerical tests were performed for

\[
m=1,2,\ldots,8,
\]

using all four k-values and three x-values.

The sign of each scaled classical polygamma evaluation was checked against the expected alternating pattern.

**Result: 96/96 tests passed.**

These tests provide numerical confirmation at the selected parameter values. The integral representation establishes the sign property analytically for all \(x,k>0\) and integer \(m\geq1\).

## 7. Overall Results

| Verification category | Tests passed | Total tests |
|---|---:|---:|
| k-Digamma representations | 24 | 24 |
| k-Polygamma representations | 72 | 72 |
| Recurrence relations | 36 | 36 |
| Derivative-sign pattern | 96 | 96 |
| **Total** | **228** | **228** |

<badge color="success">228/228 passed</badge>

The terminal output confirmed:

```text
FINAL RESULT: 228/228 tests passed.
ALL NUMERICAL VERIFICATIONS PASSED.
```

## 8. Analytical Interpretation

The numerical results agree with the analytical identities.

In particular,

\[
\psi_k'(x)>0
\]

and

\[
\psi_k''(x)<0.
\]

Therefore, the k-digamma function is strictly increasing and strictly concave on \((0,\infty)\).

Furthermore, \(\psi_k'\) is strictly completely monotonic:

\[
(-1)^r(\psi_k')^{(r)}(x)>0,
\qquad r=0,1,2,\ldots.
\]

These conclusions hold for every \(k>0\).

## 9. Graphical Verification

The graphical illustration is saved at:

`figures/k_digamma_derivative_properties.png`

It displays the k-digamma function and its first two derivatives for four representative values of k.

The figure is consistent with the analytically established monotonicity and concavity properties.

## 10. Conclusion

All 228 numerical tests passed at 80 decimal digits of working precision.

The computational verification supports the derived series, integral, recurrence, and derivative-sign identities.

The analytical arguments, rather than the finite numerical tests, establish the general mathematical results over their stated domains.


## k-Digamma Asymptotic Expansion and Remainder Estimate — Relation (26)

### 1. Asymptotic expansion

The k-digamma function satisfies

\[
\psi_k(x)=\frac{\ln k}{k}+\frac{1}{k}\psi(x/k).
\]

Using the classical asymptotic expansion of the digamma function, we obtain

\[
\boxed{
\psi_k(x)\sim
\frac{\ln x}{k}-\frac{1}{2x}
-\sum_{n=1}^{\infty}
\frac{k^{2n-1}B_{2n}}{2n\,x^{2n}},
\qquad x\to\infty.
}
\tag{26}
\]

Here \(B_{2n}\) denotes the Bernoulli numbers.

### 2. Exact remainder representation

After truncating the expansion after N Bernoulli terms, write

\[
\psi_k(x)=S_{N,k}(x)+R_{N,k}(x),
\]

where

\[
S_{N,k}(x)=
\frac{\ln x}{k}-\frac{1}{2x}
-\sum_{n=1}^{N}
\frac{k^{2n-1}B_{2n}}{2n\,x^{2n}}.
\]

The classical Binet integral representation gives

\[
r_N(z)=
\frac{2(-1)^{N+1}}{z^{2N}}
\int_0^\infty
\frac{t^{2N+1}}
{(t^2+z^2)(e^{2\pi t}-1)}\,dt,
\]

with

\[
R_{N,k}(x)=\frac{1}{k}r_N(x/k).
\]

Consequently,

\[
\boxed{
\operatorname{sgn}R_{N,k}(x)=(-1)^{N+1}.
}
\]

### 3. Explicit remainder bound

Since

\[
t^2+z^2>z^2 \qquad (t>0,\ z>0),
\]

we have

\[
|r_N(z)|
<
\frac{2}{z^{2N+2}}
\int_0^\infty
\frac{t^{2N+1}}{e^{2\pi t}-1}\,dt.
\]

Using the Bose integral and the Bernoulli-number identity,

\[
2\int_0^\infty
\frac{t^{2N+1}}{e^{2\pi t}-1}\,dt
=
\frac{|B_{2N+2}|}{2N+2},
\]

we obtain

\[
|r_N(z)|
<
\frac{|B_{2N+2}|}{(2N+2)z^{2N+2}}.
\]

Therefore, after applying the k-scaling,

\[
\boxed{
|R_{N,k}(x)|
<
\frac{|B_{2N+2}|k^{2N+1}}
{(2N+2)x^{2N+2}},
\qquad x,k>0.
}
\]

### 4. First-order explicit inequalities

For N = 1, the remainder is positive and satisfies

\[
0<R_{1,k}(x)<\frac{k^3}{120x^4}.
\]

Hence,

\[
\boxed{
\frac{\ln x}{k}-\frac{1}{2x}-\frac{k}{12x^2}
<
\psi_k(x)
<
\frac{\ln x}{k}-\frac{1}{2x}
-\frac{k}{12x^2}+\frac{k^3}{120x^4}.
}
\]

### 5. Numerical verification

The script `verify_k_digamma_asymptotic.py` was executed using mpmath with 80 decimal digits of working precision.

The verification covered:

- k = 0.5, 1, 2, 5.
- z = x/k = 2, 5, 10, 20.
- Truncation orders N = 1, 2, 3, 4.

Results:

| Verification | Result |
|---|---:|
| Total test cases | 64 |
| Passed | 64 |
| Failed | 0 |
| Remainder sign | PASS |
| Theoretical upper bound | PASS |

**Conclusion:** All 64 numerical tests passed. The computed remainders have the predicted alternating signs and satisfy the explicit theoretical upper bound in every tested case.

The numerical verification supports the analytical remainder estimate; it does not replace its proof.

### 6. Graphical verification of the asymptotic remainder

The script `plot_k_digamma_asymptotic.py` generates a comparison between the actual absolute remainder and its theoretical upper bound for \(k=1\), over \(2\leq z=x/k\leq20\), for truncation orders \(N=1,2,3,4\).

The resulting figure is saved as:

`figures/k_digamma_asymptotic_remainder.png`

The vertical axis is logarithmic to display the rapid decay of the remainders. For each truncation order, the actual remainder curve lies below its corresponding theoretical upper-bound curve.

The graph illustrates two important features:

1. The absolute remainder decreases rapidly as \(z\) increases.
2. Increasing the truncation order substantially reduces the remainder over the displayed interval.

This graphical comparison complements the analytical remainder estimate and the 64 successful high-precision numerical tests.
