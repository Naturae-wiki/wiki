---
id: functional-analysis/operators/riesz-representation-theorem
title: "Riesz representation theorem"
summary: "Every continuous functional on a Hilbert space is an inner product, with projections, adjoints and the Lax-Milgram lemma."
prerequisites: [analysis/distributions-and-function-spaces/hilbert-spaces, functional-analysis/banach-spaces/bounded-linear-maps]
tags: [functional-analysis, hilbert-spaces, duality]
aliases: ["Teorema di rappresentazione di Riesz", "Teorema di Riesz-Fréchet", "Lemma di Lax-Milgram"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Files linalg/inner-form.tex and linalg/transpose.tex: definition of Hilbert space; identification with the dual and adjoints in finite dimension only. The general theorem is proved on the page."
  - title: "Riesz representation theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Riesz_representation_theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: existence, uniqueness and norm of the representing vector, role of completeness, adjoints. Its inner product is linear in the first slot. Lax-Milgram is not covered."
---

A linear functional is a machine that takes a vector and returns a number. On ordinary three-dimensional space every such machine is a dot product with some fixed vector: to know the functional is to know that vector. The Riesz representation theorem says that the same is true in a Hilbert space of any dimension, provided the functional is continuous. An abstract object, a functional, is thus replaced by a concrete one, a vector, and an equation between functionals becomes an equation between vectors. This is how adjoints are constructed, and how many boundary value problems are shown to have a solution.

## Statement

Let $H$ be a real or complex [Hilbert space](../../analysis/distributions-and-function-spaces/hilbert-spaces.md), with inner product $\langle u,v\rangle$ linear in $v$ and conjugate-linear in $u$. A linear functional $F:H\to\mathbb C$ (or $\mathbb R$) is continuous exactly when it is a [bounded linear map](../banach-spaces/bounded-linear-maps.md), that is, when

$$
\|F\|=\sup_{\|v\|\le1}|F(v)|<\infty .
$$

**Theorem.** For every bounded linear functional $F$ on $H$ there is exactly one $w\in H$ such that $F(v)=\langle w,v\rangle$ for all $v\in H$. Moreover $\|w\|=\|F\|$.

The proof has a geometric core. A non-zero functional is constant on parallel hyperplanes, and the vector we look for is perpendicular to them; the work lies in showing that a perpendicular direction exists when the dimension is infinite.

The converse is the Cauchy-Schwarz inequality: each $w$ defines a functional with $|\langle w,v\rangle|\le\|w\|\,\|v\|$, which is therefore bounded.

## Proof by projection

**Step 1: a closed subspace has a nearest point.** Let $M$ be a closed subspace, $u\in H$, and let $d$ be the infimum of $\|u-m\|$ over $m\in M$. Choose $m_n\in M$ with $\|u-m_n\|\to d$. The parallelogram identity applied to $u-m_n$ and $u-m_k$ gives

$$
\|m_n-m_k\|^2=2\|u-m_n\|^2+2\|u-m_k\|^2-4\Big\|u-\frac{m_n+m_k}{2}\Big\|^2\le 2\|u-m_n\|^2+2\|u-m_k\|^2-4d^2 ,
$$

because the midpoint belongs to $M$. The right side tends to zero, so the sequence is Cauchy. Since $H$ is complete and $M$ is closed, it converges to some $m\in M$ with $\|u-m\|=d$.

**Step 2: the error is orthogonal to the subspace.** Put $e=u-m$, take a unit vector $v\in M$ and let $c=\langle v,e\rangle$. The point $m+cv$ is in $M$, so

$$
d^2\le\|e-cv\|^2=\|e\|^2-|c|^2=d^2-|c|^2 ,
$$

which forces $c=0$. Hence $e$ is orthogonal to $M$.

**Step 3: the vector.** If $F=0$, take $w=0$. Otherwise $M=\ker F$ is a subspace, closed because $F$ is continuous, and different from $H$. Pick $u\notin M$ and let $e$ be the error of Step 2; it is not zero, so $z=e/\|e\|$ is a unit vector orthogonal to $M$. For any $v$, the vector $F(z)v-F(v)z$ is sent to zero by $F$, so it lies in $M$ and is orthogonal to $z$:

$$
0=\langle z,F(z)v-F(v)z\rangle=F(z)\langle z,v\rangle-F(v).
$$

Therefore $F(v)=\langle w,v\rangle$ with $w=\overline{F(z)}\,z$.

**Step 4: uniqueness and norm.** If $w$ and $w'$ both represent $F$, then $\langle w-w',v\rangle=0$ for every $v$; choosing $v=w-w'$ gives $w=w'$. Cauchy-Schwarz gives $\|F\|\le\|w\|$, and for $w\ne0$ the unit vector $v=w/\|w\|$ gives $F(v)=\|w\|$, so equality holds. $\blacksquare$

## Worked example: evaluating a polynomial at zero

Let $H$ be the real polynomials of degree at most one, with $\langle p,q\rangle=\int_0^1pq\,\dd x$. Its dimension is two, so it is complete and all its functionals are bounded. Take $F(p)=p(0)$. The theorem promises a polynomial $w=\alpha+\beta x$ with $\int_0^1wp\,\dd x=p(0)$. Testing on $p=1$ and on $p=x$ gives

$$
\alpha+\frac\beta2=1,\qquad \frac\alpha2+\frac\beta3=0,
$$

so $w=4-6x$. Check on $p=a+bx$: the integral is $4a+2b-3a-2b=a$, as it should be. The norm follows without another integral, because $\|w\|^2=\langle w,w\rangle=F(w)=w(0)=4$, so $\|F\|=2$.

![The polynomials that represent evaluation at zero, for degree at most 1, 2 and 3. Their values at zero are 4, 9 and 16, the squares of the norms of the functional.](../../../figures/functional-analysis/operators/evaluation-representers.svg)

With larger degree the representing polynomial becomes taller near zero, as the figure shows, and the norm of evaluation grows: 2, 3, 4. This anticipates what goes wrong in infinite dimension. On continuous functions with the same inner product, evaluation at zero is not bounded: the functions $v_n(x)=\max(0,1-nx)$ have $v_n(0)=1$ but $\|v_n\|^2=1/(3n)\to0$. No square-integrable function can represent evaluation; the object that does so is the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md), which is not a function.

## Adjoints and the Lax-Milgram lemma

Let $T:H\to H$ be bounded and linear. For fixed $u$ the map $v\mapsto\langle u,Tv\rangle$ is a functional bounded by $\|u\|\,\|T\|\,\|v\|$. By the theorem there is a unique vector, called $T^*u$, with

$$
\langle T^*u,v\rangle=\langle u,Tv\rangle\qquad\text{for all }v\in H .
$$

Uniqueness makes $T^*$ linear, and the bound gives $\|T^*\|\le\|T\|$. Since $T^{**}=T$, the two norms are equal. In an orthonormal basis of a finite-dimensional space the matrix of $T^*$ is the conjugate transpose.

**Lemma (Lax-Milgram).** Let $a(u,v)$ be linear in $v$ and conjugate-linear in $u$, with constants $C,\alpha>0$ such that $|a(u,v)|\le C\|u\|\|v\|$ and $\operatorname{Re}a(u,u)\ge\alpha\|u\|^2$ for all $u,v\in H$. For every bounded functional $F$ there is a unique $u\in H$ with $a(u,v)=F(v)$ for all $v$, and $\|u\|\le\|F\|/\alpha$.

*Proof.* For each $u$, Riesz gives a vector $Au$ with $a(u,v)=\langle Au,v\rangle$; $A$ is linear and $\|A\|\le C$. Coercivity and Cauchy-Schwarz give $\alpha\|u\|^2\le\operatorname{Re}\langle Au,u\rangle\le\|Au\|\|u\|$, hence $\|Au\|\ge\alpha\|u\|$. So $A$ is injective. Its range is closed: if $Au_n$ converges, then $\|u_n-u_k\|\le\|Au_n-Au_k\|/\alpha$ shows that $u_n$ converges to some $u$, and $Au_n\to Au$. If the range were not all of $H$, Step 2 would give $z\neq0$ orthogonal to it; but then $\alpha\|z\|^2\le\operatorname{Re}\langle Az,z\rangle=0$, a contradiction. So $A$ is a bijection. If $w$ represents $F$, the solution is the unique $u$ with $Au=w$, and $\alpha\|u\|\le\|w\|=\|F\|$. $\blacksquare$

The form need not be symmetric. In $\mathbb R^2$ let $a(u,v)=(Au)\cdot v$, where $A$ has rows $(2,-1)$ and $(1,2)$. Then $a(u,u)=2|u|^2$, so $\alpha=2$. For $F(v)=v_1$ the solution is $u=(2/5,-1/5)$, of length $1/\sqrt5\approx0.447$, below the bound $1/2$.

## Common mistakes

- **Forgetting completeness.** On the space of sequences with finitely many non-zero terms, $F(v)=\sum_nv_n/n$ is bounded for the $\ell^2$ norm. Its representing vector would have to be $(1,1/2,1/3,\dots)$, which is not in the space.
- **Forgetting continuity.** An inner product is always continuous in $v$, so an unbounded functional cannot be represented.
- **Treating the correspondence as linear.** In a complex space it is conjugate-linear: $cF$ is represented by $\bar c\,w$.
- **Confusing two theorems.** Another result with the name of Riesz represents positive functionals on continuous functions by measures. It is a different statement.

## Where it leads

The theorem identifies a Hilbert space with its own dual, the infinite-dimensional version of what an inner product does for [dual spaces](../../algebra/linear-algebra/dual-spaces.md) in linear algebra. Adjoints open the study of [compact operators](compact-operators.md) and of the [spectral theorem](spectral-theorem-for-bounded-operators.md). The Lax-Milgram lemma, applied in [Sobolev spaces](sobolev-spaces.md), gives [weak solutions of partial differential equations](weak-solutions-of-pdes.md).
