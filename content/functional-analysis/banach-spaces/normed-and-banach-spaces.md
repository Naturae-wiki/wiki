---
id: functional-analysis/banach-spaces/normed-and-banach-spaces
title: "Normed and Banach spaces"
summary: "Vector spaces with a length and complete for it, and what changes in infinitely many dimensions."
prerequisites: [real-analysis/metric-spaces/complete-metric-spaces, algebra/linear-algebra/bases-and-dimension]
tags: [functional-analysis, norms, completeness]
aliases: [Spazi normati e spazi di Banach, Spazio di Banach]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/linalg/inner-form.tex, problems: norm axioms, definition of Banach space, the 1-norm does not come from an inner product"
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Metric spaces chapter, completeness: C([a,b]) with the uniform norm is complete; closed subsets of complete spaces are complete"
---

A norm gives every vector a length, and the length of a difference gives a distance. Once vectors can be close to each other, sequences can converge and the tools of analysis apply to vectors, even when the vectors are functions or infinite sequences. A Banach space is a space of this kind with no missing limits: whenever the terms of a sequence crowd together, there is a vector in the space that they approach. In finitely many dimensions this comes for free. In infinitely many it depends on the norm, and several familiar facts about lengths and bounded sets stop being true.

## Norms and the distance they define

Let $X$ be a [vector space](../../algebra/linear-algebra/vector-spaces.md) over $\mathbb K$, where $\mathbb K$ is $\mathbb R$ or $\mathbb C$. A **norm** on $X$ is a function $\|\cdot\|\colon X\to[0,\infty)$ such that, for all $x,y\in X$ and $\lambda\in\mathbb K$,

- $\|x\|=0$ if and only if $x=0$;
- $\|\lambda x\|=|\lambda|\,\|x\|$;
- $\|x+y\|\le\|x\|+\|y\|$.

The formula $d(x,y)=\|x-y\|$ defines a [metric](../../real-analysis/metric-spaces/metric-spaces.md). The norm is continuous for it: from $\|x\|\le\|x-y\|+\|y\|$ and the same inequality with the roles exchanged,

$$
\bigl|\,\|x\|-\|y\|\,\bigr|\le\|x-y\| .
$$

On $\mathbb R^2$ three common choices are $\|x\|_1=|x_1|+|x_2|$, $\|x\|_2=(x_1^2+x_2^2)^{1/2}$ and $\|x\|_\infty=\max(|x_1|,|x_2|)$. For $x=(3,-4)$ they give $7$, $5$ and $4$. The figure shows the vectors of length one for each.

![Unit spheres of three norms on the plane: the diamond is $\|x\|_1=1$, the circle $\|x\|_2=1$, the square $\|x\|_\infty=1$.](../../../figures/functional-analysis/banach-spaces/unit-balls.svg)

A **Banach space** is a normed space whose metric is [complete](../../real-analysis/metric-spaces/complete-metric-spaces.md): every Cauchy sequence has a limit in $X$. A Banach space whose norm comes from an inner product is a [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md).

## The same functions, complete and not complete

Let $C[0,1]$ be the space of continuous real functions on $[0,1]$. With the norm $\|f\|_\infty=\max|f|$, convergence means [uniform convergence](../../real-analysis/metric-spaces/uniform-convergence.md). If $(f_n)$ is Cauchy, then for each $t$ the numbers $f_n(t)$ form a Cauchy sequence and have a limit $f(t)$. Given $\varepsilon>0$, choose $N$ with $|f_n(t)-f_m(t)|\le\varepsilon$ for all $t$ and all $n,m\ge N$. Letting $m\to\infty$ gives $|f_n(t)-f(t)|\le\varepsilon$ for all $t$, so the convergence is uniform and $f$ is continuous. The space is a Banach space.

Now use $\|f\|_1=\int_0^1|f(t)|\,\dd t$ on the same functions. For $n\ge2$ let $f_n$ be $0$ on $[0,\tfrac12]$, equal to $n(t-\tfrac12)$ on $[\tfrac12,\tfrac12+\tfrac1n]$, and $1$ afterwards. For $m>n$ the difference is a triangle of area

$$
\|f_n-f_m\|_1=\frac12\left(\frac1n-\frac1m\right),
$$

which equals $0.125$ for $n=2$, $m=4$. So the sequence is Cauchy. Suppose a continuous $f$ satisfied $\|f_n-f\|_1\to0$. On $[0,\tfrac12]$ every $f_n$ is zero, so $\int_0^{1/2}|f|\,\dd t=0$ and $f=0$ there. On $[\tfrac12+\delta,1]$ we have $f_n=1$ once $1/n<\delta$, so $f=1$ there, for each $\delta$ with $0<\delta<\tfrac12$. Then $f$ jumps at $\tfrac12$, a contradiction. The sequence does have a limit among the integrable functions, namely a step function, but that function has been left out of the space. An incomplete normed space can always be enlarged to a complete one in which it is dense, as the rational numbers are enlarged to the real numbers; we state this without proof. For the integral norm the enlarged space consists of Lebesgue integrable functions, where two functions that differ on a set of measure zero count as the same vector.

Completeness belongs to the pair of space and norm, not to the space alone.

## Completeness tested with series

**Theorem.** A normed space $X$ is complete if and only if every series $\sum x_k$ in $X$ with $\sum\|x_k\|<\infty$ converges in $X$.

*Proof.* Suppose $X$ is complete and $\sum\|x_k\|<\infty$. The partial sums $s_n$ satisfy, for $m>n$,

$$
\|s_m-s_n\|\le\sum_{k=n+1}^{m}\|x_k\| ,
$$

and the right side is small when $n$ is large. So $(s_n)$ is Cauchy and converges.

Conversely, let $(y_n)$ be Cauchy. Choose $n_1<n_2<\dots$ with $\|y_{n_{k+1}}-y_{n_k}\|\le2^{-k}$. The series of the differences $x_k=y_{n_{k+1}}-y_{n_k}$ has $\sum\|x_k\|\le1$, so by hypothesis it converges. Its partial sums are $y_{n_{k+1}}-y_{n_1}$, hence the subsequence converges to some $y$. Finally $\|y_n-y\|\le\|y_n-y_{n_k}\|+\|y_{n_k}-y\|$, and both terms are small for $n$ and $k$ large, so the whole sequence converges. $\square$

## In finite dimension all norms agree

Two norms are **equivalent** if there are constants $c,C>0$ with $c\|x\|\le\|x\|'\le C\|x\|$ for all $x$. They then have the same convergent and the same Cauchy sequences.

**Theorem.** On a finite-dimensional space any two norms are equivalent, and the space is complete.

*Proof.* Fix a [basis](../../algebra/linear-algebra/bases-and-dimension.md) $e_1,\dots,e_n$ and compare an arbitrary norm with $\|x\|_2=(\sum|x_i|^2)^{1/2}$. By the triangle and Cauchy-Schwarz inequalities,

$$
\|x\|\le\sum|x_i|\,\|e_i\|\le C\|x\|_2,\qquad C=\Bigl(\sum\|e_i\|^2\Bigr)^{1/2}.
$$

So $x\mapsto\|x\|$ is continuous for the Euclidean distance. The Euclidean unit sphere is compact, so the function has a minimum $c$ on it, and $c>0$ because no vector of the sphere is zero. Scaling gives $\|x\|\ge c\|x\|_2$. Each norm is equivalent to $\|\cdot\|_2$, hence they are equivalent to one another, and completeness passes over from $\mathbb K^n$. $\square$

## What fails in infinite dimension

On $C[0,1]$ the norms above are not equivalent: $g_n(t)=t^n$ has $\|g_n\|_\infty=1$ and $\|g_n\|_1=1/(n+1)$, so no constant gives $\|g\|_\infty\le C\|g\|_1$.

Compactness of the closed unit ball fails too. In the space $\ell^2$ of square-summable sequences let $e_n$ have $1$ in place $n$ and $0$ elsewhere. All these vectors have length one, and $\|e_n-e_m\|=\sqrt2$ for $n\ne m$, so no subsequence is Cauchy. The closed unit ball of a normed space is in fact compact exactly when the dimension is finite; the example shows one instance of this, and we do not prove the general statement here.

Subspaces also need care. A finite-dimensional subspace is complete, hence closed. An infinite-dimensional one may not be: by the [Weierstrass approximation theorem](../../real-analysis/metric-spaces/weierstrass-approximation-theorem.md) the polynomials are dense in $C[0,1]$ for the uniform norm, but they are not the whole space.

## Common mistakes

- Saying that a space "is Banach" without naming the norm. The example with $\|\cdot\|_1$ shows why this matters.
- Taking closed and bounded to mean compact. The step is safe in finite dimension and wrong in $\ell^2$.
- Assuming that every norm comes from an inner product. Such a norm satisfies $\|x+y\|^2+\|x-y\|^2=2\|x\|^2+2\|y\|^2$. With $\|\cdot\|_1$ on the plane, $x=(1,0)$ and $y=(0,1)$ give $8$ on the left and $4$ on the right.

The next step is to study the maps that respect both structures, the [bounded linear maps](bounded-linear-maps.md). Completeness then produces strong theorems about them, such as the *uniform boundedness principle*.
