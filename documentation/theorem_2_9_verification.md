# Theorem 2.9 — An Inequality for the k-Nielsen Beta Function

## 1. Source and scope

**Source:** Kwara Nantomah, Kottakkaran Sooppy Nisar, and Kuldeep Singh Gehlot,
"On a k-extension of the Nielsen's beta-function",
International Journal of Nonlinear Analysis and Applications, 9 (2018), No. 2, pp. 191–201.
DOI: 10.22075/ijnaa.2018.12972.1668.

This document records the analytical and numerical verification of Theorem 2.9.

The numerical experiments described here were independently performed in this project. They are additional computational checks and are not numerical results reported by the original authors.

## 2. Definition and integral representation

For k > 0 and u > 0, the k-Nielsen beta function has the integral representation

\[
\boxed{
\beta_k(u)=
\int_0^\infty\frac{e^{-ut/k}}{1+e^{-t}}\,dt
=
\int_0^1\frac{t^{u/k-1}}{1+t}\,dt.
}
\]

In terms of the classical Nielsen beta function,

\[
\beta_k(u)=\beta(u/k).
\]

In particular,

\[
\boxed{
\beta_k(k)=
\int_0^1\frac{1}{1+t}\,dt
=\ln 2.
}
\]

Throughout this document, k > 0.

## 3. Statement of Theorem 2.9

The paper states that, for x,y >= 0,

\[
\boxed{
\beta_k(x+k)\beta_k(y+k)
\leq
(\ln 2)\beta_k(x+y+k).
}
\]

We define the residual

\[
\boxed{
R_k(x,y)=
(\ln 2)\beta_k(x+y+k)
-\beta_k(x+k)\beta_k(y+k).
}
\]

Thus, the required inequality is equivalent to

\[
R_k(x,y)\geq 0.
\]

We will prove the sharper equality characterization

\[
\boxed{
R_k(x,y)=0 \quad\text{if }xy=0,
\qquad
R_k(x,y)>0 \quad\text{if }x,y>0.
}
\]

## 4. Analytical verification

### 4.1 Strict convexity of the logarithm

Let

\[
g(u)=\ln\beta_k(u),\qquad u>0.
\]

The integral representation is

\[
\beta_k(u)=
\int_0^\infty w_u(t)\,dt,
\qquad
w_u(t)=\frac{e^{-ut/k}}{1+e^{-t}}.
\]

Differentiation under the integral sign is justified on every compact subinterval of u > 0 by exponential domination. We obtain

\[
\beta_k'(u)=
-\frac1k\int_0^\infty t w_u(t)\,dt,
\]

and

\[
\beta_k''(u)=
\frac1{k^2}\int_0^\infty t^2 w_u(t)\,dt.
\]

Consequently,

\[
g''(u)=
\frac{\beta_k''(u)}{\beta_k(u)}
-\left(\frac{\beta_k'(u)}{\beta_k(u)}\right)^2.
\]

Define the probability density

\[
p_u(t)=\frac{w_u(t)}{\beta_k(u)},\qquad t>0.
\]

Then

\[
g''(u)=\frac1{k^2}
\left[
\int_0^\infty t^2p_u(t)\,dt
-\left(\int_0^\infty tp_u(t)\,dt\right)^2
\right].
\]

The expression in brackets is the variance of the random variable t under the density p_u. Since p_u is positive on (0,infinity), this distribution is non-degenerate. Its variance is strictly positive. Hence

\[
\boxed{g''(u)>0,\qquad u>0.}
\]

Therefore, g' is strictly increasing on (0,infinity).

### 4.2 Proof of the inequality

For x,y >= 0, define

\[
L(x,y)=
g(x+k)+g(y+k)-g(x+y+k).
\]

Since all arguments are positive, L is well-defined.

Differentiating with respect to x gives

\[
\frac{\partial L}{\partial x}
=
g'(x+k)-g'(x+y+k).
\]

If y >= 0, then x+k <= x+y+k. Since g' is increasing,

\[
\frac{\partial L}{\partial x}\leq0.
\]

Thus L is nonincreasing as a function of x. It follows that

\[
L(x,y)\leq L(0,y).
\]

But

\[
\begin{aligned}
L(0,y)
&=g(k)+g(y+k)-g(y+k)\\
&=g(k)\\
&=\ln(\ln 2).
\end{aligned}
\]

Therefore,

\[
\ln\left(
\frac{\beta_k(x+k)\beta_k(y+k)}
{\beta_k(x+y+k)}
\right)
\leq \ln(\ln 2).
\]

Exponentiating yields

\[
\boxed{
\beta_k(x+k)\beta_k(y+k)
\leq
(\ln 2)\beta_k(x+y+k).
}
\]

This proves Theorem 2.9.

### 4.3 Equality cases and strictness

If x = 0, then

\[
\begin{aligned}
R_k(0,y)
&=(\ln 2)\beta_k(y+k)
-\beta_k(k)\beta_k(y+k)\\
&=0.
\end{aligned}
\]

Similarly,

\[
R_k(x,0)=0.
\]

If x > 0 and y > 0, strict increase of g' gives

\[
g'(x+k)<g'(x+y+k).
\]

Hence

\[
\frac{\partial L}{\partial x}<0.
\]

Integrating this strict inequality from 0 to x gives

\[
L(x,y)<L(0,y)=\ln(\ln 2).
\]

Exponentiating gives

\[
\beta_k(x+k)\beta_k(y+k)
<
(\ln 2)\beta_k(x+y+k).
\]

Thus

\[
\boxed{
R_k(x,y)=0 \text{ on the coordinate boundaries},
\qquad
R_k(x,y)>0 \text{ in the positive interior}.
}
\]

## 5. Numerical verification

### 5.1 Computational implementation

The numerical implementation uses the Laplace integral representation

\[
\beta_k(u)=
\int_0^\infty
\frac{e^{-ut/k}}{1+e^{-t}}\,dt.
\]

The residual is evaluated as

\[
R_k(x,y)=
(\ln 2)\beta_k(x+y+k)
-\beta_k(x+k)\beta_k(y+k).
\]

The implementation uses Python, mpmath, NumPy, and Matplotlib, with working precision set to 120 decimal digits.

The tested parameter values are

\[
k\in\{0.25,0.5,1,2,4\}.
\]

The normalized test ratios are

\[
a,b\in\{0,0.1,0.25,0.5,1,2,5,10\}.
\]

The test points are

\[
x=ak,\qquad y=bk.
\]

Boundary tests include a zero coordinate. Interior tests use

\[
a,b\in\{0.1,0.25,0.5,1,2,5,10\}.
\]

For each k, this gives 16 boundary evaluations (counting both coordinate boundaries) and 49 interior evaluations.

### 5.2 Boundary verification

The theoretical equality is

\[
R_k(0,y)=R_k(x,0)=0.
\]

The maximum absolute boundary residual computed for each tested k was:

| k | Maximum absolute boundary residual |
|---:|---:|
| 0.25 | 0 |
| 0.5 | 0 |
| 1 | 0 |
| 2 | 0 |
| 4 | 0 |

**Numerical result: PASS.**

### 5.3 Interior verification

All tested interior residuals were strictly positive.

| k | Minimum residual | Maximum residual |
|---:|---:|---:|
| 0.25 | 0.00321085937645 | 0.0397207708399 |
| 0.5 | 0.00321085937645 | 0.0397207708399 |
| 1 | 0.00321085937645 | 0.0397207708399 |
| 2 | 0.00321085937645 | 0.0397207708399 |
| 4 | 0.00321085937645 | 0.0397207708399 |

The minimum computed interior residual was

\[
0.00321085937645>0.
\]

**Numerical result: PASS.**

These finite tests illustrate the strict interior inequality. The analytical proof establishes it for every x,y > 0.

### 5.4 Scaling verification

Using

\[
\beta_k(u)=\beta(u/k),
\]

and setting x = ak and y = bk, we obtain

\[
R_k(ak,bk)=
(\ln 2)\beta(a+b+1)
-\beta(a+1)\beta(b+1).
\]

Thus the normalized residual is independent of k.

The numerical implementation compared the residuals for k = 0.5, 1, 2, and 4 with the reference k = 0.25. The maximum computed differences were zero in all cases.

**Numerical result: PASS.**

## 6. Graphical diagnostics

The following figure was generated by the 120-digit verification script.

### 6.1 Nonnegative residual

![Theorem 2.9 residual](../k_nielsen_beta/theorem_2_9_residual.png)

File: `k_nielsen_beta/theorem_2_9_residual.png`

The contour plot displays the residual for k = 1, using normalized coordinates x/k and y/k over the square [0,5] x [0,5].

The plot illustrates:

- Vanishing residual along both coordinate axes.
- Positive residual throughout the plotted interior.
- Symmetry with respect to interchange of x and y.
- An interior region where the residual reaches relatively large values.

### 6.2 Interpretation and limitations

The graph provides a visual diagnostic of the numerical experiment. It does not replace the analytical proof.

The numerical tests cover a finite grid and a bounded plotting region. The analytical argument establishes the theorem on the full domain x,y >= 0.

## 7. Conclusion

Theorem 2.9 has been established analytically using the strict convexity of ln(beta_k), derived from the positive Laplace integral representation.

The equality cases are exactly the coordinate boundaries x = 0 or y = 0. The inequality is strict whenever x,y > 0.

The independent numerical verification at 120 decimal digits passed all boundary, interior, and scaling tests. The residual contour plot is consistent with the analytical result.

**Verification status: PASS — analytical proof and numerical checks.**
