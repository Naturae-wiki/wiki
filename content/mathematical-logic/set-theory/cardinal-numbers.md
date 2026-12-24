---
id: mathematical-logic/set-theory/cardinal-numbers
title: "Cardinal numbers"
summary: "Sizes of infinite sets, the alephs, their arithmetic and cofinality."
prerequisites: [mathematical-logic/set-theory/axiom-of-choice, discrete-mathematics/logic-and-proof/cardinality-and-countability]
tags: [set-theory, cardinals, aleph-numbers, cofinality]
aliases: [numeri cardinali, numeri aleph, cofinalità]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter on cardinals (cardinal.tex): cardinals as ordinals, alephs, squares of infinite cardinals by the max ordering, exponentiation, cofinality, regular successors."
---

Two sets have the same size when their elements can be matched one to one. This compares sets, but it does not yet give a *number* for the size of each set. Cardinal numbers do. They extend the finite numbers with an endless list of infinite sizes, and they can be added, multiplied and raised to powers. Addition and multiplication of infinite sizes turn out to be very simple: the larger one wins. Powers are the opposite, and the usual axioms do not settle even the most basic question about them.

## Cardinals as special ordinals

We work with the usual axioms and the [axiom of choice](axiom-of-choice.md). Then every set $X$ can be well-ordered, so it is in bijection with some [ordinal](ordinal-numbers.md). There may be many such ordinals: $\omega$, $\omega+1$ and $\omega\cdot2$ are all [countable](../../discrete-mathematics/logic-and-proof/cardinality-and-countability.md). We take the first.

**Definition.** The *cardinality* $|X|$ is the least ordinal in bijection with $X$. A *cardinal* is an ordinal $\kappa$ with $|\kappa|=\kappa$, that is, one not in bijection with any smaller ordinal.

Every natural number is a cardinal, and so is $\omega$. The ordinal $\omega+1$ is not. We have $|X|=|Y|$ exactly when there is a bijection $X\to Y$, and $|X|\le|Y|$ exactly when there is an injection $X\to Y$. Since ordinals are comparable, any two sizes are comparable.

## The alephs

Cantor's theorem says $|X|<|\mathcal P(X)|$, so above each cardinal $\kappa$ there are others. The least of them is the *successor cardinal* $\kappa^+$. By transfinite recursion, with $\lambda$ a limit ordinal, set

$$
\aleph_0=\omega,\qquad \aleph_{\alpha+1}=(\aleph_\alpha)^+,\qquad \aleph_\lambda=\sup_{\alpha<\lambda}\aleph_\alpha .
$$

So $\aleph_1$ is the first uncountable cardinal; as an ordinal it is the set of all countable ordinals. Every infinite cardinal appears in this list. To see it, note that $\aleph_\alpha\ge\alpha$ for every $\alpha$, by transfinite induction, so $\aleph_\alpha\geq\kappa$ for some $\alpha$, for example $\alpha=\kappa$. Let $\alpha$ be the least one. If $\alpha=0$, then $\kappa=\aleph_0$. If $\alpha=\beta+1$, then $\aleph_\beta<\kappa\le(\aleph_\beta)^+$, so $\kappa=\aleph_\alpha$. If $\alpha$ is a limit, all $\aleph_\beta$ with $\beta<\alpha$ are below $\kappa$, so their supremum $\aleph_\alpha$ is at most $\kappa$, and equality holds.

## Sums and products

For cardinals $\kappa,\mu$ let $\kappa+\mu$ be the size of the disjoint union of a set of size $\kappa$ and one of size $\mu$. Let $\kappa\cdot\mu=|\kappa\times\mu|$.

**Theorem.** If $\kappa$ is an infinite cardinal, then $\kappa\cdot\kappa=\kappa$.

*Proof.* The map $\alpha\mapsto(\alpha,0)$ gives $\kappa\le\kappa\cdot\kappa$. For the other inequality we use transfinite induction: suppose the claim holds for all infinite cardinals below $\kappa$. Order the pairs in $\kappa\times\kappa$ by their maximum first, and those with the same maximum lexicographically. This is a well-ordering: in a non-empty set of pairs, take the least maximum, then the least first coordinate, then the least second one.

Consider the pairs that come before a given $(\alpha,\beta)$, and let $\delta=\max(\alpha,\beta)<\kappa$. Their coordinates are at most $\delta$, so they lie in $(\delta+1)\times(\delta+1)$. If $\delta$ is finite, there are finitely many of them. If $\delta$ is infinite, $\mu=|\delta+1|$ is an infinite cardinal below $\kappa$, and by hypothesis there are at most $\mu\cdot\mu=\mu<\kappa$ of them. In both cases, fewer than $\kappa$ pairs precede $(\alpha,\beta)$.

Let $\theta$ be the order type of $\kappa\times\kappa$. If $\theta>\kappa$, some pair would have exactly $\kappa$ predecessors, against what was just shown. So $\theta\leq\kappa$, and $|\kappa\times\kappa|\le\kappa$. $\square$

![The order used in the proof, on the first pairs of natural numbers. Pairs are counted square after square, so each has finitely many before it.](../../../figures/mathematical-logic/set-theory/max-ordering-of-pairs.svg)

In the figure the pair $(3,2)$ has number $14$. Nine pairs have maximum at most $2$. With maximum $3$ there come first $(0,3),(1,3),(2,3)$, then $(3,0),(3,1)$. That makes $9+3+2=14$ predecessors.

**Corollary.** If $\kappa,\mu\ge1$ and at least one is infinite, then $\kappa+\mu=\kappa\cdot\mu=\max(\kappa,\mu)$.

*Proof.* Let $\nu$ be the maximum. Then $\nu\le\kappa+\mu\le\nu+\nu=2\cdot\nu\le\nu\cdot\nu=\nu$, and $\nu\le\kappa\cdot\mu\leq\nu\cdot\nu=\nu$. $\square$

It follows that, for $\kappa$ infinite, a union of at most $\kappa$ sets, each of size at most $\kappa$, has size at most $\kappa$. This uses choice, to pick an injection into $\kappa$ for each of the sets at once.

## Powers

Let $\kappa^\mu$ be the number of functions from $\mu$ to $\kappa$. A subset of $\mu$ is the same thing as a function $\mu\to\{0,1\}$, so $2^\mu=|\mathcal P(\mu)|>\mu$. The familiar rules $\kappa^{\mu+\nu}=\kappa^\mu\kappa^\nu$ and $(\kappa^\mu)^\nu=\kappa^{\mu\cdot\nu}$ hold.

**Worked example.** The size of $\mathbb R$ is $\mathfrak c=2^{\aleph_0}$. The number of sequences of reals is

$$
\mathfrak c^{\aleph_0}=(2^{\aleph_0})^{\aleph_0}=2^{\aleph_0\cdot\aleph_0}=2^{\aleph_0}=\mathfrak c .
$$

A continuous function $\mathbb R\to\mathbb R$ is determined by its values at the rationals, so there are at most $\mathfrak c^{\aleph_0}=\mathfrak c$ of them, and the constants show that there are exactly $\mathfrak c$. For arbitrary functions the count is

$$
\mathfrak c^{\mathfrak c}=(2^{\aleph_0})^{\mathfrak c}=2^{\aleph_0\cdot\mathfrak c}=2^{\mathfrak c}>\mathfrak c .
$$

So most functions are discontinuous, in the sense of cardinality.

Which aleph is $\mathfrak c$? Cantor's theorem gives $\mathfrak c\geq\aleph_1$. The statement $\mathfrak c=\aleph_1$ is the *continuum hypothesis*; if the axioms are consistent, they neither prove nor refute it.

## Cofinality

Some infinite cardinals can be reached by a short climb. The *cofinality* $\operatorname{cf}(\kappa)$ of an infinite cardinal $\kappa$ is the least ordinal $\mu$ for which there is a function $f\colon\mu\to\kappa$ whose values are not bounded by any element of $\kappa$. The identity shows $\operatorname{cf}(\kappa)\le\kappa$. If equality holds, $\kappa$ is *regular*; otherwise it is *singular*.

- $\aleph_0$ is regular: finitely many natural numbers have a maximum.
- Every successor $\kappa^+$ of an infinite cardinal $\kappa$ is regular. Take $\mu<\kappa^+$ and values $f(i)<\kappa^+$ for $i<\mu$. Each $f(i)$ is a set of size at most $\kappa$, and there are at most $\kappa$ of them. So their union has size at most $\kappa$, and it is an ordinal below $\kappa^+$ that bounds the values.
- $\aleph_\omega$ is singular: the sequence $\aleph_0,\aleph_1,\aleph_2,\dots$ is unbounded in it, so $\operatorname{cf}(\aleph_\omega)=\aleph_0$.

**Theorem (König).** For every infinite cardinal $\kappa$, $\kappa^{\operatorname{cf}(\kappa)}>\kappa$.

*Proof.* Let $\mu=\operatorname{cf}(\kappa)$ and let $f\colon\mu\to\kappa$ be unbounded. The constant functions give $\kappa^\mu\ge\kappa$. Let $(g_\alpha)_{\alpha<\kappa}$ be any list of functions $\mu\to\kappa$; we find one that is missing. For $i<\mu$ the set $\{g_\alpha(i)\mid\alpha<f(i)\}$ has at most $|f(i)|<\kappa$ elements, so we can define $h(i)$ as the least element of $\kappa$ outside it. Given $\alpha<\kappa$, choose $i$ with $f(i)>\alpha$. Then $h(i)\ne g_\alpha(i)$, so $h\neq g_\alpha$. $\square$

This puts a limit on the continuum. If $\mathfrak c=\aleph_\omega$, then $\mathfrak c^{\aleph_0}>\mathfrak c$ by the theorem, but we computed $\mathfrak c^{\aleph_0}=\mathfrak c$. So $\mathfrak c\neq\aleph_\omega$.

## Common mistakes

- **Mixing the two arithmetics.** As ordinals $\omega+1\ne\omega$ and $2^\omega=\omega$. As cardinals $\aleph_0+1=\aleph_0$ and $2^{\aleph_0}>\aleph_0$.
- **Writing $\mathfrak c=\aleph_1$ as a fact.** It is an additional hypothesis.
- **Subtracting or cancelling.** $\aleph_0+1=\aleph_0+2$ does not give $1=2$.
- **Assuming that a limit of cardinals is regular.** $\aleph_\omega$ is the first counterexample.

## Where this leads

Cardinal arithmetic is used to compare structures of different sizes, for example the models produced by the [compactness theorem](../model-theory/compactness-theorem.md). The study of possible values of $2^{\aleph_0}$ leads to the *continuum hypothesis* and to the method of *forcing*.
