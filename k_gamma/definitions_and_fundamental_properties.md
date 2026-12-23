# The k-Gamma Function: Definitions and Fundamental Properties

## 1. The k-Pochhammer Symbol

For \(k>0\), the k-Pochhammer symbol is defined by

\[
(x)_{0,k}=1,
\]

and, for \(n\in\mathbb N\),

\[
(x)_{n,k}
=\prod_{j=0}^{n-1}(x+jk)
=x(x+k)(x+2k)\cdots(x+(n-1)k).
\]

It is related to the ordinary Pochhammer symbol by

\[
\boxed{(x)_{n,k}=k^n(x/k)_n.}
\]

## 2. Definition of the k-Gamma Function

For \(k>0\) and \(x>0\), the k-Gamma function is defined by the limit

\[
\boxed{
\Gamma_k(x)=
\lim_{n\to\infty}
\frac{n!k^n(nk)^{x/k-1}}{(x)_{n,k}}.
}
\tag{2.1}
\]

This is the definition given in Mansour (2009), equation (3).

## 3. Integral Representation

For \(k>0\) and \(x>0\),

\[
\boxed{
\Gamma_k(x)=
\int_0^\infty t^{x-1}e^{-t^k/k}\,dt.
}
\tag{3.1}
\]

Using the substitution \(u=t^k/k\), we obtain

\[
t=(ku)^{1/k},
\qquad
dt=k^{1/k-1}u^{1/k-1}\,du.
\]

Therefore,

\[
\Gamma_k(x)
=k^{x/k-1}
\int_0^\infty u^{x/k-1}e^{-u}\,du.
\]

Hence,

\[
\boxed{
\Gamma_k(x)=k^{x/k-1}\Gamma(x/k).
}
\tag{3.2}
\]

This is the fundamental scaling identity.

## 4. Fundamental Functional Equations

### 4.1 Normalization

\[
\boxed{\Gamma_k(k)=1.}
\tag{4.1}
\]

### 4.2 Recurrence Relation

For \(k>0\) and \(x>0\),

\[
\boxed{
\Gamma_k(x+k)=x\Gamma_k(x).
}
\tag{4.2}
\]

### 4.3 Reflection Formula

For \(k>0\) and \(0<x<k\),

\[
\boxed{
\Gamma_k(x)\Gamma_k(k-x)
=
\frac{\pi}{k\sin(\pi x/k)}.
}
\tag{4.3}
\]

### 4.4 Duplication Formula

For \(k>0\) and \(x>0\),

\[
\boxed{
\Gamma_k\left(\frac{x}{2}\right)
\Gamma_k\left(\frac{x+k}{2}\right)
=
\sqrt{\frac{\pi}{k}}\,
2^{1-x/k}\Gamma_k(x).
}
\tag{4.4}
\]

The normalization, recurrence, reflection, and duplication identities follow from the scaling identity and the corresponding classical Gamma-function formulas.

## 5. Classical Limit

For every fixed \(x>0\),

\[
\boxed{
\lim_{k\to1}\Gamma_k(x)=\Gamma(x).
}
\tag{5.1}
\]

This follows directly from the scaling identity and continuity of the classical Gamma function.

## 6. Logarithmic Convexity and Uniqueness

The k-Gamma function is logarithmically convex on \((0,\infty)\).

The generalized Bohr–Mollerup theorem quoted by Mansour (2009) states that if \(f:(0,\infty)\to(0,\infty)\) satisfies

\[
f(k)=1,\qquad f(x+k)=xf(x),
\]

and is logarithmically convex, then

\[
f(x)=\Gamma_k(x),\qquad x>0.
\]

This provides a characterization of the k-Gamma function.

## 7. Source Information

M. Mansour (2009).

"Determining the k-Generalized Gamma Function \(\Gamma_k(x)\) by Functional Equations."

*International Journal of Contemporary Mathematical Sciences*, 4(21), 1037–1042.

Relevant source locations:

- Definition of the k-Pochhammer symbol and limit definition: equation (3), page 1037.
- Scaling identity: equation (8), page 1038.
- Normalization, recurrence, multiplication, duplication, and reflection identities: equations (9)–(13), page 1038.
- Integral representation: equation (14), page 1038.
- Generalized Bohr–Mollerup theorem: Theorem 1.1, page 1038.

## 8. Research and Verification Status

The identities in this document are established formulas, not claims of novelty.

The scaling identity provides a common basis for deriving the fundamental properties. The next stage will independently verify the limit and integral representations, and then verify the functional equations numerically at high precision.

Numerical verification will support, but never replace, analytical proofs.

Graphs and visualizations will be added alongside verified results where they provide useful mathematical insight.

**Current status:** Foundational definitions and identities documented; independent computational verification pending.
