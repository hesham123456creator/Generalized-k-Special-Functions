# Theorem 2.10 — A Strict Inequality for the k-Nielsen Beta Function

## 1. Source and scope

**Source:** Kwara Nantomah, Kottakkaran Sooppy Nisar, and Kuldeep Singh Gehlot,  
"On a k-extension of the Nielsen's beta-function",  
International Journal of Nonlinear Analysis and Applications, 9 (2018), No. 2, pp. 191–201.  
DOI: 10.22075/ijnaa.2018.12972.1668.

This document records the analytical and numerical verification of Theorem 2.10.

The numerical experiments described here were independently performed in this project. They are additional computational checks and are not numerical results reported by the original authors.

## 2. Definition and integral representation

For \(k>0\) and \(u>0\), the k-Nielsen beta function has the integral representation

\[
\boxed{
\beta_k(u)
=
\int_0^\infty \frac{e^{-ut/k}}{1+e^{-t}}\,dt
=
\int_0^1 \frac{t^{u/k-1}}{1+t}\,dt.
}
\]

In terms of the classical Nielsen beta function,

\[
\boxed{\beta_k(u)=\beta(u/k).}
\]

Throughout this document, all parameters \(k,x,y,z\) are positive.

## 3. Statement of Theorem 2.10

The paper states that, for \(x,y,z>0\),

\[
\boxed{
\beta_k(x)\beta_k(x+y+z)
-
\beta_k(x+y)\beta_k(x+z)>0.
}
\]

Define the residual

\[
\boxed{
R_k(x,y,z)
=
\beta_k(x)\beta_k(x+y+z)
-
\beta_k(x+y)\beta_k(x+z).
}
\]

The theorem asserts that

\[
\boxed{R_k(x,y,z)>0,\qquad k,x,y,z>0.}
\]

## 4. Analytical verification

### 4.1 Strict log-convexity of the k-Nielsen beta function

Let

\[
g(u)=\ln\beta_k(u),\qquad u>0.
\]

Write

\[
w_u(t)=\frac{e^{-ut/k}}{1+e^{-t}},
\]

so that

\[
\beta_k(u)=\int_0^\infty w_u(t)\,dt.
\]

Differentiation under the integral sign is justified on compact subintervals of \(u>0\) by exponential domination. We obtain

\[
\beta_k'(u)
=
-\frac1k\int_0^\infty t\,w_u(t)\,dt
\]

and

\[
\beta_k''(u)
=
\frac1{k^2}\int_0^\infty t^2w_u(t)\,dt.
\]

Consequently,

\[
g''(u)
=
\frac{\beta_k''(u)}{\beta_k(u)}
-
\left(\frac{\beta_k'(u)}{\beta_k(u)}\right)^2.
\]

Define

\[
p_u(t)=\frac{w_u(t)}{\beta_k(u)},\qquad t>0.
\]

This is a probability density, since it is positive and integrates to one. Substitution gives

\[
g''(u)
=
\frac1{k^2}
\left[
\int_0^\infty t^2p_u(t)\,dt
-
\left(\int_0^\infty tp_u(t)\,dt\right)^2
\right].
\]

The expression in brackets is the variance of \(t\) with respect to \(p_u\). The density is positive on the whole interval \((0,\infty)\), so the corresponding distribution is non-degenerate and its variance is strictly positive. Therefore,

\[
\boxed{g''(u)>0,\qquad u>0.}
\]

Thus \(g'\) is strictly increasing on \((0,\infty)\).

### 4.2 Proof of Theorem 2.10

Fix \(z>0\), and define

\[
h(x)=\frac{\beta_k(x+z)}{\beta_k(x)},\qquad x>0.
\]

Equivalently, let

\[
\eta(x)=\ln h(x)=g(x+z)-g(x).
\]

Differentiating, we obtain

\[
\eta'(x)=g'(x+z)-g'(x).
\]

Since \(z>0\) and \(g'\) is strictly increasing,

\[
g'(x+z)>g'(x).
\]

Hence

\[
\eta'(x)>0.
\]

It follows that \(h\) is strictly increasing on \((0,\infty)\). For every \(y>0\),

\[
h(x+y)>h(x).
\]

By the definition of \(h\),

\[
\frac{\beta_k(x+y+z)}{\beta_k(x+y)}
>
\frac{\beta_k(x+z)}{\beta_k(x)}.
\]

All factors are positive. Multiplying by
\(\beta_k(x)\beta_k(x+y)\) gives

\[
\beta_k(x)\beta_k(x+y+z)
>
\beta_k(x+y)\beta_k(x+z).
\]

Therefore,

\[
\boxed{
R_k(x,y,z)>0
\qquad\text{for all }k,x,y,z>0.
}
\]

This proves Theorem 2.10.

The strictness follows from the strict positivity of the variance in the log-convexity argument.

## 5. Numerical verification

### 5.1 Computational implementation

The numerical implementation evaluates the Laplace integral

\[
\beta_k(u)
=
\int_0^\infty
\frac{e^{-ut/k}}{1+e^{-t}}\,dt
\]

using Python and mpmath, with working precision set to 120 decimal digits.

The residual is evaluated as

\[
R_k(x,y,z)
=
\beta_k(x)\beta_k(x+y+z)
-
\beta_k(x+y)\beta_k(x+z).
\]

The tested parameter values are

\[
k\in\{0.25,0.5,1,2,4\}.
\]

The normalized test ratios are

\[
a,b,c\in\{0.1,0.25,0.5,1,2,5,10\},
\]

with

\[
x=ak,\qquad y=bk,\qquad z=ck.
\]

There are \(7^3=343\) positive triples for each value of \(k\), giving 1,715 evaluations in total.

### 5.2 Strict positivity verification

All computed residuals were strictly positive.

| \(k\) | Minimum residual | Maximum residual | Result |
|---:|---:|---:|:---:|
| 0.25 | 2.88216818507e-7 | 6.77665864316 | PASS |
| 0.5 | 2.88216818507e-7 | 6.77665864316 | PASS |
| 1 | 2.88216818507e-7 | 6.77665864316 | PASS |
| 2 | 2.88216818507e-7 | 6.77665864316 | PASS |
| 4 | 2.88216818507e-7 | 6.77665864316 | PASS |

The overall minimum computed residual was

\[
\boxed{
2.88216818507301\times10^{-7}>0.
}
\]

The overall maximum computed residual was

\[
\boxed{6.77665864315513.}
\]

**Numerical result: PASS.**

These finite tests provide computational evidence for strict positivity. The analytical proof establishes the inequality for every positive \(k,x,y,z\).

### 5.3 Scaling verification

Using

\[
\beta_k(u)=\beta(u/k)
\]

and setting

\[
x=ak,\qquad y=bk,\qquad z=ck,
\]

we obtain

\[
\begin{aligned}
R_k(ak,bk,ck)
={}&\beta(a)\beta(a+b+c)\\
&-\beta(a+b)\beta(a+c).
\end{aligned}
\]

Therefore, the normalized residual is independent of \(k\).

The numerical implementation compared the residuals for \(k=0.5,1,2,4\) with the reference value \(k=0.25\). The maximum computed difference was zero in every comparison.

| \(k\) | Maximum difference from reference | Result |
|---:|---:|:---:|
| 0.5 | 0 | PASS |
| 1 | 0 | PASS |
| 2 | 0 | PASS |
| 4 | 0 | PASS |

**Scaling verification: PASS.**

## 6. Graphical diagnostics

The following three-dimensional residual surface was generated by the 120-digit verification script.

### 6.1 Residual surface

![Theorem 2.10 residual surface](../k_nielsen_beta/theorem_2_10_residual.png)

File: `k_nielsen_beta/theorem_2_10_residual.png`

The surface represents

\[
R_1(x,y,1)
=
\beta(x)\beta(x+y+1)
-
\beta(x+y)\beta(x+1)
\]

over the plotted normalized coordinates \(x/k\) and \(y/k\), with \(z/k=1\).

The displayed surface is positive throughout the plotted region. Its shape is consistent with the strict inequality established analytically.

### 6.2 Interpretation and limitations

The graph is a visual diagnostic for the fixed normalized value \(z/k=1\) and the finite plotting range used in the script.

It does not establish positivity over the full three-dimensional positive domain. That conclusion follows from the analytical proof in Section 4.

## 7. Conclusion

Theorem 2.10 has been established analytically using the strict log-convexity of the k-Nielsen beta function, derived from its positive Laplace integral representation.

The proof shows that, for every fixed \(z>0\), the ratio

\[
\frac{\beta_k(x+z)}{\beta_k(x)}
\]

is strictly increasing in \(x\). This yields the required strict inequality for all positive \(k,x,y,z\).

The independent numerical verification at 120 decimal digits passed all 1,715 positivity tests and all scaling comparisons. The three-dimensional residual surface is consistent with the analytical result.

**Verification status: PASS — analytical proof and numerical checks.**
