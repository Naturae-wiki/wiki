---
id: functional-analysis/operators/compact-operators
title: "Compact operators"
summary: "Operators that behave almost like matrices, their spectrum, and the Fredholm alternative."
prerequisites: [functional-analysis/operators/riesz-representation-theorem, real-analysis/metric-spaces/arzela-ascoli-theorem]
tags: [functional-analysis, operators, integral-equations]
aliases: ["Operatori compatti", "Alternativa di Fredholm"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-approximate.tex, section on Arzelà-Ascoli: definition of compact operator and integral operators with continuous kernel, on C([0,1]). It does not cover the spectral part, proved on the page."
---

In finite dimension a bounded sequence always has a convergent subsequence, and much of linear algebra rests on this fact. In infinite dimension it fails: the vectors of an orthonormal sequence stay at mutual distance $\sqrt2$ for ever. A compact operator repairs the damage. It squeezes the unit ball so strongly in all but finitely many directions that every bounded sequence, after passing through the operator, has a convergent subsequence again. Such operators can be approximated by matrices, and their spectral theory looks like that of matrices, with a list of eigenvalues that shrinks to zero.

## Definition and first examples

Let $H$ be a Hilbert space and $T:H\to H$ linear. $T$ is **compact** if for every bounded sequence $(x_n)$ the sequence $(Tx_n)$ has a convergent subsequence. Equivalently, the image of the unit ball has compact closure. A compact operator is bounded: otherwise there would be unit vectors with $\|Tx_n\|\to\infty$, and no subsequence of the images could converge.

- **Finite rank.** A bounded operator whose range has finite dimension is compact, because bounded sequences in a finite-dimensional space have convergent subsequences.
- **The identity** is not compact when $\dim H=\infty$, by the orthonormal sequence above.
- **Products.** If $T$ is compact and $B$ is bounded, $TB$ and $BT$ are compact: $B$ sends bounded sequences to bounded ones and convergent ones to convergent ones. So a compact operator on an infinite-dimensional space has no bounded inverse, otherwise the identity would be compact.
- **Integral operators.** Let $k$ be continuous on the square $[0,1]^2$ and

$$
(Tf)(x)=\int_0^1k(x,t)f(t)\,\dd t,\qquad f\in L^2(0,1).
$$

By Cauchy-Schwarz, $|Tf(x)|\le\max|k|\,\|f\|$ and $|Tf(x)-Tf(y)|\le\max_t|k(x,t)-k(y,t)|\,\|f\|$. Since $k$ is uniformly continuous, the images of a bounded set of functions are uniformly bounded and equicontinuous. The [Arzelà-Ascoli theorem](../../real-analysis/metric-spaces/arzela-ascoli-theorem.md) gives a uniformly convergent subsequence, which converges in $L^2(0,1)$ too.

## Limits of compact operators

**Proposition.** If $T_n$ are compact and $\|T_n-T\|\to0$, then $T$ is compact.

*Proof.* Let $\|x_j\|\le C$. Choose a subsequence along which $T_1x_j$ converges, from it a further one along which $T_2x_j$ converges, and so on; the diagonal subsequence $(y_j)$ makes $T_ny_j$ converge for every $n$. Given $\varepsilon>0$, fix $n$ with $\|T_n-T\|\le\varepsilon$. Then

$$
\|Ty_i-Ty_j\|\le\|(T-T_n)y_i\|+\|T_ny_i-T_ny_j\|+\|(T_n-T)y_j\|\le2C\varepsilon+\|T_ny_i-T_ny_j\| ,
$$

and the last term is below $\varepsilon$ for large $i,j$. So $(Ty_j)$ is Cauchy, hence convergent. $\blacksquare$

As a consequence, a diagonal operator $Te_n=\lambda_ne_n$ in a countable orthonormal basis $(e_n)$, with $(\lambda_n)$ bounded, is compact exactly when $\lambda_n\to0$. If $\lambda_n\to0$, cutting the list after $n$ terms gives finite-rank operators at distance $\sup_{j>n}|\lambda_j|\to0$. If it does not, some subsequence has $|\lambda_n|\ge\delta>0$, and the images $\lambda_ne_n$ stay at mutual distance at least $\sqrt2\,\delta$.

## The spectrum of a compact self-adjoint operator

Let $T$ be self-adjoint, $\langle Tu,v\rangle=\langle u,Tv\rangle$; adjoints come from the [Riesz representation theorem](riesz-representation-theorem.md).

**Theorem.** If $T$ is compact and self-adjoint on $H$, there is a finite or countable orthonormal set of eigenvectors $e_n$, with real non-zero eigenvalues $\lambda_n$, such that $Tx=\sum_n\lambda_n\langle e_n,x\rangle e_n$ for every $x$. If the list is infinite, $\lambda_n\to0$.

**Step 1: $\|T\|$ or $-\|T\|$ is an eigenvalue.** If $T=0$ the list is empty. Otherwise let $m=\|T\|>0$ and choose unit vectors with $\|Tx_n\|\to m$. Expanding the square and using $\langle T^2x_n,x_n\rangle=\|Tx_n\|^2$,

$$
\|T^2x_n-m^2x_n\|^2=\|T^2x_n\|^2-2m^2\|Tx_n\|^2+m^4\le m^4-m^2\|Tx_n\|^2\to0 .
$$

Since $T^2$ is compact, a subsequence of $T^2x_n$ converges; then $x_n$ converges along it to a unit vector $x$ with $T^2x=m^2x$, that is $(T-m)(T+m)x=0$. Either $(T+m)x=0$ and $x$ is an eigenvector for $-m$, or $(T+m)x\neq0$ is an eigenvector for $m$.

**Step 2: repeat.** Let $e_1$ be the unit eigenvector found, with eigenvalue $\lambda_1$. If $x\perp e_1$ then $\langle e_1,Tx\rangle=\lambda_1\langle e_1,x\rangle=0$, so $T$ maps the orthogonal complement of $e_1$ to itself, where it is again compact and self-adjoint. Apply Step 1 there, and continue until the restriction is zero, or for ever. This produces $|\lambda_1|\ge|\lambda_2|\ge\cdots$.

**Step 3: the tail vanishes.** If the list is infinite, $\lambda_n\to0$, otherwise the images $\lambda_ne_n$ would have no convergent subsequence. The restriction of $T$ to the complement of $e_1,\dots,e_n$ has norm $|\lambda_{n+1}|$, so

$$
\Big\|Tx-\sum_{j\le n}\lambda_j\langle e_j,x\rangle e_j\Big\|\le|\lambda_{n+1}|\,\|x\|\to0 .\qquad\blacksquare
$$

Without self-adjointness, the non-zero spectrum of a compact operator still consists of eigenvalues of finite multiplicity that can accumulate at zero alone; we do not prove this. There may be no eigenvalues: for $(Vf)(x)=\int_0^xf\,\dd t$, the equation $Vf=\lambda f$ with $\lambda\ne0$ gives $f=\lambda f'$ and $f(0)=0$, so $f=0$, and $\lambda=0$ gives $f=0$ as well.

## Worked example

Take $k(x,t)=\min(x,t)$. Splitting the integral at $t=x$ and differentiating twice, $g=Tf$ satisfies $-g''=f$, $g(0)=0$, $g'(1)=0$. So $Tf=\lambda f$ means $-\lambda f''=f$ with the same end conditions, and

$$
\lambda_n=\frac{1}{(n-\tfrac12)^2\pi^2},\qquad e_n(x)=\sqrt2\,\sin\big((n-\tfrac12)\pi x\big),\qquad n=1,2,\dots
$$

The first values are 0.4053, 0.0450 and 0.0162. A check: $\sum_n\lambda_n^2$ must equal the integral of $k^2$ over the square (Parseval for the kernel), which is $1/6$. Indeed $\lambda_1^2=0.16426$, $\lambda_2^2=0.00203$ and $\lambda_3^2=0.00026$ already add up to 0.1665.

![Left: the first three eigenfunctions of the operator with kernel min(x, t). Right: its first eight eigenvalues on a logarithmic scale, falling towards zero.](../../../figures/functional-analysis/operators/min-kernel-spectrum.svg)

## The Fredholm alternative

For a square matrix, $Ax=b$ is solvable for every $b$ exactly when $Ax=0$ has the zero solution alone. The same holds for the identity minus a compact operator.

**Theorem.** Let $T$ be compact and self-adjoint, $\mu\neq0$ real. Either $\mu x-Tx=f$ has a unique solution for every $f\in H$, or $\mu$ is an eigenvalue, and then a solution exists if and only if $f$ is orthogonal to its eigenvectors.

*Proof.* Write $x=\sum_nx_ne_n+x_0$ and $f=\sum_nf_ne_n+f_0$, where $x_0,f_0$ are orthogonal to all $e_n$. The equation says $\mu x_0=f_0$ and $(\mu-\lambda_n)x_n=f_n$. If $\mu$ is none of the $\lambda_n$, then $|\mu-\lambda_n|$ stays above some positive number, because $\lambda_n\to0\ne\mu$; so $x_n=f_n/(\mu-\lambda_n)$ is square-summable and is the unique solution. If $\mu=\lambda_n$ for some $n$, necessarily finitely many, the corresponding $f_n$ must vanish, those $x_n$ are free, and the others are found as before. $\blacksquare$

For compact $T$ that is not self-adjoint the condition is orthogonality to the kernel of $\bar\mu-T^*$; we state this without proof.

With the kernel above, take $f(x)=x$. For $\mu=1$, not an eigenvalue, $u-Tu=x$ becomes $u''=-u$, $u(0)=0$, $u'(1)=1$, so $u=\sin x/\cos1$. For $\mu=4/\pi^2=\lambda_1$ there is no solution, because $\int_0^1x\sin(\pi x/2)\,\dd x=4/\pi^2\ne0$.

## Common mistakes and where it leads

- The value $\mu=0$ is excluded from the alternative. The equation $Tx=f$ is typically ill-behaved: small errors in $f$ are divided by tiny $\lambda_n$.
- Bounded is weaker than compact: the identity of an infinite-dimensional space is the standard counterexample.
- Compactness of the operator does not mean that the image of the closed ball is compact in every Banach space; its closure is.

When compactness is dropped, eigenvectors may disappear altogether, and the [spectral theorem for bounded self-adjoint operators](spectral-theorem-for-bounded-operators.md) replaces the sum by an integral. In finite dimension the result above is the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) of linear algebra. Compact embeddings of [Sobolev spaces](sobolev-spaces.md) explain why vibrating bounded bodies have a discrete list of frequencies.
