# Relation (27): k-Polygamma Asymptotic Expansion and Remainder

## Source statement

Moustafa, Almuashi, and Mahmoud (2021), *On Some Complete Monotonicity of
Functions Related to Generalized k-Gamma Function*, Journal of Mathematics,
Volume 2021, Article ID 9941377, page 3, Relation (27), state that for
`s` in the positive integers,

\[
\begin{aligned}
\psi_k^{(s)}(x)\sim {}&
\frac{(-1)^{s-1}(s-1)!}{kx^s}
-\frac{(-1)^s s!}{2x^{s+1}}\\
&+(-1)^{s+1}\sum_{i=1}^{\infty}
\frac{(s+2i-1)!\,k^{2i-1}B_{2i}}
{(2i)!\,x^{s+2i}},\qquad x\to\infty.
\end{aligned}
\]

## Derivation

The scaling relation and Hurwitz-zeta representation are

\[
\psi_k^{(s)}(x)=k^{-(s+1)}\psi^{(s)}(x/k),\qquad
\psi^{(s)}(z)=(-1)^{s+1}s!\zeta(s+1,z).
\]

For `q=s+1`, the finite Euler–Maclaurin expansion is

\[
\begin{aligned}
\zeta(q,z)={}&\frac{z^{1-q}}{q-1}+\frac{1}{2z^q}\\
&+\sum_{i=1}^{N}\frac{B_{2i}}{(2i)!}(q)_{2i-1}
z^{-q-2i+1}+\mathcal R_N(q,z),
\end{aligned}
\]

where

\[
\mathcal R_N(q,z)=-
\frac{(q)_{2N}}{(2N)!}
\int_0^\infty \widetilde B_{2N}(t)
(z+t)^{-q-2N}\,dt,
\]

and `B̃_(2N)(t)=B_(2N)(t-floor(t))` is the periodic Bernoulli
polynomial.

The Fourier-series estimate

\[
|\widetilde B_{2N}(t)|
\leq \frac{2(2N)!}{(2\pi)^{2N}}\zeta(2N)
\]

implies

\[
|\mathcal R_N(q,z)|
\leq
\frac{2\zeta(2N)}{(2\pi)^{2N}}
\frac{(q)_{2N}}{q+2N-1}z^{-q-2N+1}.
\]

Substitution of `q=s+1`, `z=x/k` gives

\[
\begin{aligned}
\psi_k^{(s)}(x)={}&
\frac{(-1)^{s-1}(s-1)!}{kx^s}
-\frac{(-1)^s s!}{2x^{s+1}}\\
&+(-1)^{s+1}\sum_{i=1}^{N}
\frac{(s+2i-1)!\,k^{2i-1}B_{2i}}
{(2i)!\,x^{s+2i}}
+R_{N,s,k}(x),
\end{aligned}
\]

with the explicit absolute bound

\[
\boxed{
|R_{N,s,k}(x)|
\leq
\frac{2s!\,\zeta(2N)}{(2\pi)^{2N}}
\frac{(s+1)_{2N}}{s+2N}
\frac{k^{2N-1}}{x^{s+2N}}.
}
\]

No fixed sign is asserted for this remainder.

## Numerical verification

The verification script uses `mpmath` at 80 decimal digits. It compares
the exact Hurwitz-zeta representation with the finite expansion and checks
the explicit remainder bound for:

- `s = 1, 2, 3, 4, 5`;
- `k = 0.5, 1, 2, 5`;
- `x/k = 2, 5, 10, 20`;
- truncation orders `N = 1, 2, 3, 4`.

The independent test run completed **320/320 PASS**. The maximum observed
ratio `|R| / bound` was approximately `0.497281952507`.

Numerical verification supports the derived estimate on the tested grid;
the proof of the estimate is the Euler–Maclaurin argument above.

## Graph

`k_polygamma_asymptotic_remainder.png` plots the actual absolute remainder
and its theoretical upper bound for `k=1`, `N=2`, and `s=1,2,3`, over
`2 <= x/k <= 20`. The vertical axis is logarithmic.
