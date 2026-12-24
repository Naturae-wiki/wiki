---
id: functional-analysis/banach-spaces/bounded-linear-maps
title: "Bounded linear maps"
summary: "Linear maps between normed spaces, why bounded means continuous, and the operator norm."
prerequisites: [functional-analysis/banach-spaces/normed-and-banach-spaces, algebra/linear-algebra/linear-operators]
tags: [functional-analysis, operators, operator-norm]
aliases: [Applicazioni lineari limitate, Operatori lineari continui, Norma operatoriale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-several-vars-ders.tex, section on norms of linear maps: operator norm, equivalence of finite norm and continuity, derivative as unbounded example, product inequality"
---

A linear map can stretch vectors, and the useful question is by how much at most. If there is a finite bound on the stretching factor, the map sends nearby vectors to nearby vectors, so it is continuous. If there is no bound, some very short vectors are sent to long ones, and continuity fails. For linear maps these are the two cases, with nothing in between. The largest stretching factor is itself a length, now for the map, so that linear maps become points of a new normed space.

## Definition and the operator norm

Let $X$ and $Y$ be [normed spaces](normed-and-banach-spaces.md) over the same field, $\mathbb R$ or $\mathbb C$, with $X\ne\{0\}$. A [linear map](../../algebra/linear-algebra/linear-operators.md) $T\colon X\to Y$ is **bounded** if there is a constant $M\ge0$ with

$$
\|Tx\|\le M\|x\|\qquad\text{for all }x\in X .
$$

Its **operator norm** is

$$
\|T\|=\sup_{x\ne0}\frac{\|Tx\|}{\|x\|}=\sup_{\|x\|=1}\|Tx\| .
$$

The two suprema agree because $\|Tx\|/\|x\|=\|T(x/\|x\|)\|$ by linearity. The norm is the smallest admissible $M$, and $\|Tx\|\le\|T\|\,\|x\|$ for every $x$. Bounded here refers to the image of the unit ball. A nonzero linear map never has a bounded image on the whole space, since $T(\lambda x)=\lambda Tx$.

## Bounded means continuous

**Theorem.** For a linear map $T\colon X\to Y$ the following are equivalent: (a) $T$ is bounded; (b) $T$ is continuous on $X$; (c) $T$ is continuous at $0$.

*Proof.* If (a) holds, linearity gives

$$
\|Tx-Ty\|=\|T(x-y)\|\le\|T\|\,\|x-y\| ,
$$

so $T$ is Lipschitz, and in particular continuous. That (b) implies (c) is immediate from the definition. Assume (c). Since $T0=0$, taking $\varepsilon=1$ there is $\delta>0$ such that $\|z\|\le\delta$ implies $\|Tz\|\le1$. For $x\ne0$ put $z=\delta x/\|x\|$, which has norm $\delta$. Then

$$
\|Tx\|=\frac{\|x\|}{\delta}\,\|Tz\|\le\frac1\delta\,\|x\| ,
$$

so $T$ is bounded with $\|T\|\le1/\delta$. $\square$

If $X$ has finite dimension, every linear map on it is bounded. With a basis $e_1,\dots,e_n$ we have $\|Tx\|\le\sum|x_i|\,\|Te_i\|\le\bigl(\max_i\|Te_i\|\bigr)\sum|x_i|$, and $\sum|x_i|$ is a norm on $X$, so it is at most a constant times $\|x\|$, because all norms in finite dimension are equivalent.

In infinite dimension the argument breaks down, because a basis is infinite: the numbers $\|Te_i\|$ need not be bounded, and even when they are, $\sum|x_i|$ need not be at most a constant times $\|x\|$.

The theorem also has a practical side. To check that a linear map is continuous everywhere one looks for a single inequality, and to show that it is discontinuous one looks for a sequence of unit vectors whose images grow without limit.

## Computing a norm

Finding an operator norm usually takes two steps. First prove an upper bound, an inequality valid for every vector. Then show that no smaller constant will do, either with a vector for which equality holds or with a sequence of vectors for which the ratio approaches the bound. An upper bound alone gives an estimate and not the norm.

Take the matrix

$$
A=\begin{pmatrix}1&2\\0&2\end{pmatrix}
$$

acting on $\mathbb R^2$. The value of $\|A\|$ depends on the norm chosen for the vectors.

With the Euclidean norm on both sides, $\|Ax\|^2=x^{\mathsf T}A^{\mathsf T}Ax$, and its maximum on the unit circle is the largest eigenvalue of

$$
A^{\mathsf T}A=\begin{pmatrix}1&2\\2&8\end{pmatrix},\qquad \lambda^2-9\lambda+4=0,\qquad \lambda=\frac{9\pm\sqrt{65}}2 .
$$

The larger root is about $8.531$, so $\|A\|\approx2.921$: the largest [singular value](../../algebra/linear-algebra/singular-value-decomposition.md). The figure shows it as the long semi-axis of the image of the unit circle.

![The unit circle (dashed) and its image under $A$ (solid). The arrow is a longest vector of the image (its opposite is equally long); its length is $\|A\|\approx2.92$.](../../../figures/functional-analysis/banach-spaces/operator-norm-ellipse.svg)

With the maximum norm on both sides, $|(Ax)_i|\le\sum_j|a_{ij}|$ whenever $\|x\|_\infty\le1$. The bound is attained by choosing the signs of the $x_j$, so the norm is the largest row sum, here $3$, reached at $x=(1,1)$. With $\|\cdot\|_1$ it is the largest column sum, here $4$, reached at $x=(0,1)$. The eigenvalues of $A$ are $1$ and $2$; no one of the three norms equals the largest eigenvalue, though each is at least as large.

An example in infinite dimension: on $C[0,1]$ with the uniform norm let $(Vf)(t)=\int_0^tf(s)\,\dd s$. Then $|(Vf)(t)|\le t\|f\|_\infty\le\|f\|_\infty$, and $f=1$ gives $Vf(1)=1$. Hence $\|V\|=1$.

## An unbounded map

Let $X$ be the space of continuously differentiable functions on $[0,1]$ with the uniform norm, $Y=C[0,1]$, and $Df=f'$. For $f_n(t)=\sin(nt)$ with $n\ge2$ we have $\|f_n\|_\infty=1$, because $nt$ passes through $\pi/2$, while $f_n'(0)=n$. So $\|Df_n\|_\infty/\|f_n\|_\infty=n$ and $D$ is not bounded. Continuity fails visibly: $f_n/\sqrt n$ tends to $0$ uniformly, but its derivative has maximum $\sqrt n$.

The conclusion depends on the norm. If $X$ carries $\|f\|_\infty+\|f'\|_\infty$ instead, then $\|Df\|_\infty\le\|f\|_\infty+\|f'\|_\infty$ and the same map is bounded.

## The space of bounded maps

Write $B(X,Y)$ for the set of bounded linear maps from $X$ to $Y$. It is a vector space and the operator norm is a norm on it; the triangle inequality follows from $\|(S+T)x\|\le\|Sx\|+\|Tx\|\le(\|S\|+\|T\|)\|x\|$. For $T\in B(X,Y)$ and $S\in B(Y,Z)$,

$$
\|STx\|\le\|S\|\,\|Tx\|\le\|S\|\,\|T\|\,\|x\|,\qquad\text{so}\qquad\|ST\|\le\|S\|\,\|T\| .
$$

The inequality may be strict: if $N$ is the matrix sending $e_2$ to $e_1$ and $e_1$ to $0$, then $\|N\|=1$ but $N^2=0$.

**Theorem.** If $Y$ is a Banach space, so is $B(X,Y)$.

*Proof.* Let $(T_n)$ be Cauchy in $B(X,Y)$. For each $x$, $\|T_nx-T_mx\|\le\|T_n-T_m\|\,\|x\|$, so $(T_nx)$ is Cauchy in $Y$ and has a limit, called $Tx$. Limits respect sums and scalar multiples, so $T$ is linear. Given $\varepsilon>0$ choose $N$ with $\|T_n-T_m\|\le\varepsilon$ for $n,m\ge N$. Letting $m\to\infty$ in $\|T_nx-T_mx\|\le\varepsilon\|x\|$ and using continuity of the norm,

$$
\|T_nx-Tx\|\le\varepsilon\|x\|\qquad\text{for all }x\text{ and all }n\ge N .
$$

Hence $T_N-T$ is bounded, so $T=T_N-(T_N-T)$ is bounded, and $\|T_n-T\|\le\varepsilon$ for $n\ge N$. $\square$

The theorem says that a sequence of operators whose mutual distances shrink has a limit operator, and that the limit is approached uniformly on the unit ball. This is stronger than convergence at each vector separately.

Completeness of $X$ was not used. In particular, the bounded functionals $X\to\mathbb K$ always form a Banach space, the continuous counterpart of the algebraic [dual space](../../algebra/linear-algebra/dual-spaces.md).

## Common mistakes

- Expecting the supremum to be attained. On $\ell^2$ the map $(x_k)\mapsto\bigl((1-\tfrac1k)x_k\bigr)$ has norm $1$, but $\|Tx\|<\|x\|$ for every $x\ne0$.
- Reading $\|T\|$ as the largest modulus of an eigenvalue. The matrix $N$ above has only the eigenvalue $0$ and norm $1$.
- Quoting an operator norm without saying which norms the two spaces carry.

Bounded maps are the setting of the *Hahn-Banach theorem*, which supplies functionals, and of the *open mapping theorem*, which controls inverses. Maps such as differentiation lead to [unbounded operators](../../analysis/distributions-and-function-spaces/bounded-and-unbounded-operators.md).
