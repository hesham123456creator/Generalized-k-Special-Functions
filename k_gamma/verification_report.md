# k-Gamma Function: Verification Report

## 1. Overview

This report records the analytical properties and high-precision numerical verification of the k-Gamma function.

The normalization used throughout is

\[
\Gamma_k(x)=k^{x/k-1}\Gamma(x/k),
\qquad k>0,\quad x>0.
\]

Numerical computations were performed using Python and `mpmath`.

- Working precision: 80 decimal digits.
- Numerical library: mpmath 1.3.0.
- Plotting library: Matplotlib 3.11.2.
- Verification script: `verify_k_gamma.py`.

## 2. Verified Properties

### 2.1 Scaling identity

\[
\Gamma_k(x)=k^{x/k-1}\Gamma(x/k).
\]

This identity follows from the integral representation

\[
\Gamma_k(x)=
\int_0^\infty t^{x-1}e^{-t^k/k}\,dt
\]

by the substitution \(u=t^k/k\).

Numerical verification: 4 cases — PASS.

### 2.2 Normalization

\[
\Gamma_k(k)=1.
\]

This follows directly from the scaling identity and \(\Gamma(1)=1\).

Numerical verification: 8 cases — PASS.

### 2.3 Recurrence relation

\[
\Gamma_k(x+k)=x\Gamma_k(x).
\]

This follows from the scaling identity and the classical Gamma recurrence.

Numerical verification: 4 cases — PASS.

### 2.4 Reflection formula

\[
\Gamma_k(x)\Gamma_k(k-x)
=
\frac{\pi}{k\sin(\pi x/k)},
\qquad 0<x<k.
\]

This follows from the classical Gamma reflection formula.

Numerical verification: 4 cases — PASS.

**Source clarification:** Mansour (2009), equation (13), prints the reflection formula without the factor \(1/k\). That printed expression is inconsistent with the scaling identity. The formula recorded here includes the necessary factor \(1/k\), also present in Nantomah, Nisar and Gehlot (2018), equation (2.1).

### 2.5 Duplication formula

\[
\Gamma_k(x/2)\Gamma_k((x+k)/2)
=
\sqrt{\frac{\pi}{k}}\,
2^{1-x/k}\Gamma_k(x).
\]

This follows from the classical Gamma duplication formula.

Numerical verification: 4 cases — PASS.

### 2.6 Strict logarithmic convexity

\[
\frac{d^2}{dx^2}\log\Gamma_k(x)
=
\frac{1}{k^2}\psi_1(x/k)>0,
\qquad x>0.
\]

Here \(\psi_1\) is the trigamma function, with

\[
\psi_1(z)=
\sum_{n=0}^{\infty}\frac{1}{(n+z)^2}>0,
\qquad z>0.
\]

Numerical verification: 4 cases — PASS.

### 2.7 Convexity inequality

For \(x,y>0\) and \(0<\lambda<1\),

\[
\Gamma_k(\lambda x+(1-\lambda)y)
\leq
\Gamma_k(x)^\lambda
\Gamma_k(y)^{1-\lambda}.
\]

This follows from logarithmic convexity.

Numerical verification: 3 cases — PASS.

## 3. Numerical Verification Summary

| Property | Number of tests | Result |
|---|---:|---|
| Scaling identity | 4 | PASS |
| Normalization | 8 | PASS |
| Recurrence | 4 | PASS |
| Reflection | 4 | PASS |
| Duplication | 4 | PASS |
| Strict logarithmic convexity | 4 | PASS |
| Convexity inequality | 3 | PASS |
| **Total** | **31** | **31/31 PASS** |

The largest absolute residual in the integral scaling tests was approximately \(4.20\times10^{-68}\).

The largest absolute residual in the duplication tests was approximately \(4.22\times10^{-81}\).

All numerical tests passed the prescribed tolerance of \(10^{-65}\) for identity residuals.

## 4. Graphical Verification

The figure

`figures/k_gamma_log_convexity.png`

plots \(\log\Gamma_k(x)\) for

\[
k\in\{0.5,1,2,5\},
\qquad 0.15\leq x\leq10.
\]

Resolution: 300 DPI.

The curves illustrate strict convexity. Their initial decrease does not contradict strict convexity, since strict convexity is determined by the positivity of the second derivative, not by monotonic increase.

## 5. Bohr–Mollerup Characterization

The established properties

\[
\Gamma_k(k)=1,
\]

\[
\Gamma_k(x+k)=x\Gamma_k(x),
\]

and strict logarithmic convexity provide the hypotheses of the generalized Bohr–Mollerup characterization stated in Mansour (2009), Theorem 1.1.

Consequently, \(\Gamma_k\) is uniquely characterized by these properties among positive logarithmically convex functions on \((0,\infty)\).

## 6. Verification Limitations

The numerical tests provide computational evidence at selected parameter values. They do not establish identities for all positive real parameters.

The general identities and inequalities above are supported by the analytical derivations recorded in the project documentation.

## 7. Conclusion

The fundamental k-Gamma properties considered in this stage have been established analytically and checked numerically.

The verification script completed successfully:

**31/31 numerical tests passed at 80 decimal digits.**

This completes the initial computational verification stage of the k-Gamma project.


## 8. Asymptotic Expansion and Remainder Verification

The asymptotic expansion of the logarithm of the k-Gamma function is

\[
\begin{aligned}
\ln\Gamma_k(x)\sim {}&
\frac12\ln\left(\frac{2\pi}{k}\right)
+\left(\frac{x}{k}-\frac12\right)\ln x
-\frac{x}{k}\\
&+\sum_{n=1}^{\infty}
\frac{k^{2n-1}B_{2n}}
{2n(2n-1)x^{2n-1}},
\qquad x\to\infty,
\end{aligned}
\]

where \(B_{2n}\) denotes the Bernoulli numbers.

### 8.1 Exact remainder properties

After truncation at \(N\) Bernoulli terms, write

\[
\ln\Gamma_k(x)=S_{N,k}(x)+R_{N,k}(x),
\]

where \(S_{N,k}(x)\) denotes the truncated expansion.

The Binet integral representation and the integral remainder formula for the arctangent give

\[
\operatorname{sgn}R_{N,k}(x)=(-1)^N
\]

and

\[
|R_{N,k}(x)|
<
\frac{|B_{2N+2}|k^{2N+1}}
{(2N+2)(2N+1)x^{2N+1}},
\qquad x,k>0.
\]

These are analytical remainder properties, not merely numerical observations.

### 8.2 Numerical verification

A separate high-precision verification script was implemented:

`k_gamma/verify_k_gamma_asymptotic.py`

The script compares the exact logarithm, evaluated using the classical log-Gamma function and the scaling identity, with the truncated asymptotic expansion.

Verification parameters:

- Working precision: 80 decimal digits.
- Numerical library: mpmath 1.3.0.
- \(k\in\{0.5,1,2,5\}\).
- \(x/k\in\{2,5,10,20\}\).
- Truncation orders: \(N=1,2,3,4\).

The tests check both the predicted sign and the strict upper bound for every computed remainder.

### 8.3 Numerical results

| Test | Number | Result |
|---|---:|---|
| Remainder sign | 64 | PASS |
| Remainder upper bound | 64 | PASS |
| **Combined cases** | **64** | **64/64 PASS** |

No failed cases were reported.

### 8.4 Conclusion

The numerical experiments agree with the analytical remainder formula for all tested parameters and truncation orders.

The results provide high-precision computational corroboration of the asymptotic expansion and its remainder estimates. They do not replace the analytical proof.


### 8.5 Graphical verification

The figure

`figures/k_gamma_asymptotic_remainder.png`

compares the actual absolute remainder with its theoretical upper bound for

\[
k=1,\qquad 2\leq x/k\leq20,
\]

and truncation orders

\[
N\in\{1,2,3,4\}.
\]

The vertical axes use logarithmic scales.

The plots illustrate that:

1. The actual absolute remainder remains below the theoretical upper bound.
2. Both quantities decrease as \(x/k\) increases.
3. Higher truncation orders produce substantially smaller remainders over the displayed interval.

The figure provides a graphical illustration of the analytically established remainder estimate.
