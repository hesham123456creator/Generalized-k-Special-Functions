# Theorem 2.7 — Logarithmic Convexity and Complete Monotonicity of the k-Nielsen Beta Function

## 1. Source and scope

**Source:** Kwara Nantomah, Kottakkaran Sooppy Nisar, and Kuldeep Singh Gehlot,
"On a k-extension of the Nielsen's beta-function",
International Journal of Nonlinear Analysis and Applications, 9 (2018), No. 2, pp. 191–201.
DOI: 10.22075/ijnaa.2018.12972.1668.

This document records the analytical and numerical verification of Theorem 2.7 in the paper.

The numerical experiments described here were independently performed in this project. They are additional computational checks and are not numerical results reported by the original authors.

## 2. Definition and integral representations

For \(k>0\) and \(x>0\), the k-Nielsen beta function is defined by

\[
\beta_k(x)=\frac{k}{2}\left[
\psi_k\left(\frac{x+k}{2}\right)
-\psi_k\left(\frac{x}{2}\right)
\right],
\]

where \(\psi_k\) denotes the k-digamma function.

We use the integral representations

\[
\boxed{
\beta_k(x)=
\int_0^\infty\frac{e^{-xt/k}}{1+e^{-t}}\,dt
=
\int_0^1\frac{t^{x/k-1}}{1+t}\,dt.
}
\]

In terms of the classical Nielsen beta function,

\[
\beta(u)=\int_0^1\frac{t^{u-1}}{1+t}\,dt,
\qquad u>0,
\]

we have

\[
\boxed{\beta_k(x)=\beta(x/k).}
\]

In particular, \(\beta_1(x)=\beta(x)\).

## 3. Statement of Theorem 2.7

The paper states that the function \(\beta_k(x)\) is:

**(a)** logarithmically convex on \((0,\infty)\);

**(b)** completely monotonic on \((0,\infty)\).

Throughout, \(k>0\).

Logarithmic convexity means that, for \(x,y>0\) and \(0<\lambda<1\),

\[
\boxed{
\beta_k(\lambda x+(1-\lambda)y)
\leq
\beta_k(x)^\lambda\beta_k(y)^{1-\lambda}.
}
\]

Complete monotonicity means that \(\beta_k\) has derivatives of every order and

\[
\boxed{
(-1)^n\beta_k^{(n)}(x)\geq0,
\qquad n=0,1,2,\ldots,\quad x>0.
}
\]

In fact, the integral representation below gives strict positivity.

## 4. Analytical verification

### 4.1 Logarithmic convexity

Let \(r,s>1\) satisfy

\[
\frac1r+\frac1s=1.
\]

For \(x,y>0\), the integral representation on \((0,1)\) gives

\[
\begin{aligned}
\beta_k\left(\frac{x}{r}+\frac{y}{s}\right)
&=
\int_0^1
\frac{t^{(x/r+y/s)/k-1}}{1+t}\,dt\\
&=
\int_0^1
\left(\frac{t^{x/k-1}}{1+t}\right)^{1/r}
\left(\frac{t^{y/k-1}}{1+t}\right)^{1/s}
\,dt.
\end{aligned}
\]

Applying Hölder's inequality, we obtain

\[
\begin{aligned}
\beta_k\left(\frac{x}{r}+\frac{y}{s}\right)
&\leq
\left(\int_0^1\frac{t^{x/k-1}}{1+t}\,dt\right)^{1/r}\\
&\quad\times
\left(\int_0^1\frac{t^{y/k-1}}{1+t}\,dt\right)^{1/s}\\
&=
\beta_k(x)^{1/r}\beta_k(y)^{1/s}.
\end{aligned}
\]

Setting \(\lambda=1/r\), so that \(1/s=1-\lambda\), yields

\[
\boxed{
\beta_k(\lambda x+(1-\lambda)y)
\leq
\beta_k(x)^\lambda\beta_k(y)^{1-\lambda},
\quad 0<\lambda<1.
}
\]

Therefore, \(\beta_k\) is logarithmically convex on \((0,\infty)\).

### 4.2 Complete monotonicity

Start from the Laplace integral representation

\[
\beta_k(x)=
\int_0^\infty
\frac{e^{-xt/k}}{1+e^{-t}}\,dt.
\]

Differentiating formally \(n\) times with respect to \(x\) gives

\[
\beta_k^{(n)}(x)
=
\frac{(-1)^n}{k^n}
\int_0^\infty
\frac{t^n e^{-xt/k}}{1+e^{-t}}\,dt.
\]

We justify differentiation under the integral sign. Fix a compact interval
\([a,b]\subset(0,\infty)\). For \(x\in[a,b]\),

\[
0\leq
\frac{t^n e^{-xt/k}}{k^n(1+e^{-t})}
\leq
\frac{t^n e^{-at/k}}{k^n}.
\]

The right-hand side is integrable on \((0,\infty)\), since \(a/k>0\). Thus differentiation under the integral sign is justified for every nonnegative integer \(n\), for example by dominated convergence.

Consequently,

\[
\boxed{
(-1)^n\beta_k^{(n)}(x)
=
\frac1{k^n}
\int_0^\infty
\frac{t^n e^{-xt/k}}{1+e^{-t}}\,dt.
}
\]

For \(x,k>0\), the integrand is positive for \(t>0\). Hence

\[
\boxed{
(-1)^n\beta_k^{(n)}(x)>0
\quad
(n=0,1,2,\ldots).
}
\]

Therefore, \(\beta_k\) is completely monotonic on \((0,\infty)\).

## 5. Numerical verification

### 5.1 Computational implementation

The numerical implementation uses the integral representation

\[
\beta_k(x)=
\int_0^\infty
\frac{e^{-xt/k}}{1+e^{-t}}\,dt.
\]

The signed derivatives are evaluated independently from their positive integral representation:

\[
(-1)^n\beta_k^{(n)}(x)
=
\frac1{k^n}
\int_0^\infty
\frac{t^n e^{-xt/k}}{1+e^{-t}}\,dt.
\]

The implementation uses Python, mpmath, and Matplotlib, with working precision set to 120 decimal digits.

The tested parameter values are

\[
k\in\{0.25,0.5,1,2,4\}.
\]

The normalized test ratios are

\[
a,b\in\{0.2,0.5,1,2,5,10\},
\]

and the interpolation parameters are

\[
\lambda\in\{0.2,0.5,0.8\}.
\]

For logarithmic convexity, the test points are

\[
x=ak,\qquad y=bk,
\]

with \(a\ne b\). All ordered pairs of distinct ratios are tested.

For complete monotonicity, the derivative orders are

\[
n=0,1,\ldots,6,
\]

and the points are \(x=ak\), for all tested \(a\) and \(k\).

### 5.2 Logarithmic-convexity residual

Define

\[
R(x,y,\lambda,k)=
\beta_k(\lambda x+(1-\lambda)y)
-\beta_k(x)^\lambda\beta_k(y)^{1-\lambda}.
\]

The required inequality is equivalent to

\[
R(x,y,\lambda,k)\leq0.
\]

For convenience, define the positive gap

\[
G(x,y,\lambda,k)=-R(x,y,\lambda,k).
\]

Thus, a positive gap corresponds to a strict numerical satisfaction of the logarithmic-convexity inequality.

There are 30 ordered pairs of distinct ratios and three interpolation parameters, giving 90 tests for each \(k\), or 450 tests in total.

### 5.3 Logarithmic-convexity results

The maximum residual was the same for every tested value of \(k\):

| \(k\) | Maximum residual |
|---:|---:|
| 0.25 | \(-0.0022150200972\) |
| 0.5 | \(-0.0022150200972\) |
| 1 | \(-0.0022150200972\) |
| 2 | \(-0.0022150200972\) |
| 4 | \(-0.0022150200972\) |

Across the tested grid, the gap satisfies

\[
0.00221502009720125
\leq G(x,y,\lambda,k)
\leq 1.54750322343052.
\]

The number of nonpositive gaps was zero for every tested \(k\).

**Numerical result: PASS.**

The identical results for the different \(k\)-values are consistent with the scaling identity \(\beta_k(x)=\beta(x/k)\), because the test points and interpolation are normalized by \(k\).

### 5.4 Complete-monotonicity results

For each derivative order, the minimum computed signed derivative over all tested \(k\) and normalized points is:

| Derivative order \(n\) | Minimum of \((-1)^n\beta_k^{(n)}(x)\) |
|---:|---:|
| 0 | \(0.052487740075\) |
| 1 | \(0.00137378554672\) |
| 2 | \(7.17248806548\times10^{-5}\) |
| 3 | \(5.60276905945\times10^{-6}\) |
| 4 | \(5.82102697839\times10^{-7}\) |
| 5 | \(7.54170058655\times10^{-8}\) |
| 6 | \(1.16983022294\times10^{-8}\) |

The overall minimum among these computed values is

\[
1.16983022294\times10^{-8}>0.
\]

All tested signed derivatives were positive.

**Numerical result: PASS.**

These computations test derivative orders through six; the analytical proof establishes the assertion for every nonnegative integer order.

## 6. Graphical diagnostics

The following figures were generated by the 120-digit verification script.

### 6.1 Positive logarithmic-convexity gap

![Positive logarithmic-convexity gap](../k_nielsen_beta/theorem_2_7_log_convexity.png)

File: `k_nielsen_beta/theorem_2_7_log_convexity.png`

The vertical axis displays

\[
\log_{10}(G(x,y,\lambda,k)).
\]

All five curves overlap, consistently with the scaling identity and the normalized test points. Positive plotted values are possible when the gap exceeds one; they do not indicate a failure of the inequality.

### 6.2 Complete monotonicity

![Complete monotonicity](../k_nielsen_beta/theorem_2_7_complete_monotonicity.png)

File: `k_nielsen_beta/theorem_2_7_complete_monotonicity.png`

The vertical axis displays the base-10 logarithm of the minimum signed derivative over the five tested \(k\)-values, at each normalized point \(x/k\), for each derivative order \(n=0,\ldots,6\).

The plotted values are consistent with the positive signed-derivative values reported in Section 5.4.

### 6.3 Interpretation and limitations

The figures provide visual diagnostics of the numerical experiments. They do not replace the analytical proofs.

The numerical tests cover finite parameter grids and derivative orders from zero through six. They are not, by themselves, a proof for all positive \(x,k\) or all derivative orders.

The universal conclusions follow from the Hölder inequality argument and the positive integral formula established in Section 4.

## 7. Conclusion

Both parts of Theorem 2.7 have been independently verified analytically.

- Logarithmic convexity follows from Hölder's inequality applied to the integral representation.
- Complete monotonicity follows by differentiation under the integral sign and positivity of the resulting integral.

The numerical experiments at 120-decimal-digit precision passed on the specified parameter grids. Both graphical diagnostics were generated and visually inspected.

**Verification status: PASS — analytical proof and numerical checks.**
