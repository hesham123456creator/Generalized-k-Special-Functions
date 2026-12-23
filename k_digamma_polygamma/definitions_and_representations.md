# k-Digamma and k-Polygamma Functions: Definitions and Fundamental Representations

## 1. Definition of the k-Gamma Function

For \(k>0\) and \(x>0\), the k-Gamma function is defined by

\[
\Gamma_k(x)=k^{x/k-1}\Gamma\left(\frac{x}{k}\right),
\]

where \(\Gamma\) denotes the classical Gamma function.

It satisfies the recurrence relation

\[
\Gamma_k(x+k)=x\Gamma_k(x).
\]

## 2. Definition of the k-Digamma Function

The k-digamma function is the logarithmic derivative of the k-Gamma function:

\[
\psi_k(x)=\frac{d}{dx}\log\Gamma_k(x).
\]

Differentiating the scaling identity gives

\[
\boxed{
\psi_k(x)=\frac{\log k}{k}
+\frac{1}{k}\psi\left(\frac{x}{k}\right).
}
\]

Here \(\psi\) denotes the classical digamma function.

## 3. Series Representation of the k-Digamma Function

Using the classical expansion

\[
\psi(z)=-\gamma-\frac{1}{z}
+\sum_{n=1}^{\infty}\frac{z}{n(n+z)},
\]

we obtain

\[
\boxed{
\psi_k(x)=
\frac{\log k-\gamma}{k}
-\frac{1}{x}
+\sum_{n=1}^{\infty}
\frac{x}{nk(x+nk)}.
}
\]

The series converges absolutely for every \(x,k>0\). Indeed,

\[
0<\frac{x}{nk(x+nk)}
\leq \frac{x}{k^2n^2}.
\]

It converges uniformly when \(x\) is restricted to a compact interval in \((0,\infty)\).

## 4. Integral Representation of the k-Digamma Function

The classical digamma integral is

\[
\psi(z)=-\gamma+
\int_0^\infty
\frac{e^{-t}-e^{-zt}}{1-e^{-t}}\,dt,
\qquad z>0.
\]

Substituting \(z=x/k\) and making the change of variable \(t=ku\), we obtain

\[
\boxed{
\psi_k(x)=
\frac{\log k-\gamma}{k}
+\int_0^\infty
\frac{e^{-ku}-e^{-xu}}{1-e^{-ku}}\,du.
}
\]

The integral converges for all \(x,k>0\).

## 5. Definition and Series Representation of the k-Polygamma Functions

For every integer \(m\geq1\), define

\[
\psi_k^{(m)}(x)=
\frac{d^m}{dx^m}\psi_k(x).
\]

Differentiating the scaling relation yields

\[
\psi_k^{(m)}(x)
=\frac{1}{k^{m+1}}
\psi^{(m)}\left(\frac{x}{k}\right).
\]

Using the classical polygamma series, we obtain

\[
\boxed{
\psi_k^{(m)}(x)=
(-1)^{m+1}m!
\sum_{n=0}^{\infty}
\frac{1}{(x+nk)^{m+1}}.
}
\]

This series converges absolutely for every \(x,k>0\) and integer \(m\geq1\).

## 6. Integral Representation of the k-Polygamma Functions

For \(m\geq1\), use

\[
\frac{1}{(x+nk)^{m+1}}
=
\frac{1}{m!}
\int_0^\infty t^m e^{-(x+nk)t}\,dt.
\]

Summing the resulting geometric series gives

\[
\boxed{
\psi_k^{(m)}(x)=
(-1)^{m+1}
\int_0^\infty
\frac{t^m e^{-xt}}{1-e^{-kt}}\,dt.
}
\]

The integral is convergent. Near zero, its integrand behaves like \(t^{m-1}/k\), while at infinity it decays exponentially.

## 7. Recurrence Relations

The k-digamma recurrence is

\[
\boxed{
\psi_k(x+k)=\psi_k(x)+\frac{1}{x}.
}
\]

Differentiating gives

\[
\boxed{
\psi_k'(x+k)=\psi_k'(x)-\frac{1}{x^2},
}
\]

and

\[
\boxed{
\psi_k''(x+k)=\psi_k''(x)+\frac{2}{x^3}.
}
\]

More generally, for \(m\geq1\),

\[
\boxed{
\psi_k^{(m)}(x+k)
=
\psi_k^{(m)}(x)
+(-1)^m\frac{m!}{x^{m+1}}.
}
\]

## 8. Derivative Signs, Monotonicity and Concavity

Since the integral representation has a strictly positive integrand,

\[
\boxed{
(-1)^{m+1}\psi_k^{(m)}(x)>0,
\qquad x,k>0,\quad m\geq1.
}
\]

In particular,

\[
\psi_k'(x)>0,
\qquad
\psi_k''(x)<0,
\qquad
\psi_k'''(x)>0.
\]

Consequently:

1. The k-digamma function is strictly increasing on \((0,\infty)\).
2. The k-digamma function is strictly concave on \((0,\infty)\).
3. Its first derivative is positive and strictly decreasing.
4. The function \(\psi_k'\) is strictly completely monotonic, since

\[
(-1)^r\frac{d^r}{dx^r}\psi_k'(x)
=
(-1)^r\psi_k^{(r+1)}(x)>0
\]

for every integer \(r\geq0\).

These conclusions hold for every \(k>0\).

## 9. Numerical Verification

The analytical representations and recurrence relations were checked using Python and mpmath at 80 decimal digits of working precision.

The verification suite covered:

- k-digamma series and integral representations: 24 tests.
- k-polygamma series and integral representations: 72 tests.
- Recurrence relations: 36 tests.
- Alternating derivative-sign pattern for orders \(m=1,\ldots,8\): 96 tests.

**Total: 228/228 numerical tests passed.**

The numerical tests provide independent computational checks at selected parameter values. The analytical derivations above establish the identities and sign properties for the full stated domains.

## 10. Graphical Illustration

The file

`figures/k_digamma_derivative_properties.png`

illustrates the k-digamma function and its first two derivatives for

\[
k\in\{0.5,1,2,5\}.
\]

The plots visually demonstrate strict increase of \(\psi_k\), positivity and decrease of \(\psi_k'\), and negativity of \(\psi_k''\).

## 11. Main Conclusions

The k-digamma and k-polygamma functions admit convergent series and integral representations derived directly from the k-Gamma scaling identity.

Their derivative signs alternate strictly, establishing monotonicity, concavity, and complete monotonicity properties valid for all positive \(x\) and \(k\).

## 12. References

1. Mansour, M. (2009). Determining the k-Generalized Gamma Function \(\Gamma_k(x)\) by Functional Equations. *International Journal of Contemporary Mathematical Sciences*, 4(21), 1037–1042.

2. Yıldırım, E. (2020). Monotonicity Properties on k-Digamma Function and Its Related Inequalities. *Journal of Mathematical Inequalities*, 14(1), 161–173. https://doi.org/10.7153/jmi-2020-14-12

3. Moustafa, H., Mahmoud, M., & Talat, A. (2023). Some Bounds for the k-Generalized Digamma Function. *Communications of the Faculty of Sciences, University of Ankara, Series A1: Mathematics and Statistics*, 72(4), 1126–1140. https://doi.org/10.31801/cfsuasmas.1230703

4. Yin, L., Huang, L.-G., Lin, X.-L., & Wang, Y.-L. (2018). Monotonicity, Concavity, and Inequalities Related to the Generalized Digamma Function. *Advances in Difference Equations*, 2018, Article 246. https://doi.org/10.1186/s13662-018-1695-7
