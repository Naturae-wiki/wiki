---
id: mathematical-logic/set-theory/ordinal-numbers
title: "Ordinal numbers"
summary: "Counting past infinity by order type, with their arithmetic and transfinite induction."
prerequisites: [mathematical-logic/set-theory/zermelo-fraenkel-set-theory, discrete-mathematics/logic-and-proof/mathematical-induction]
tags: [set-theory, ordinals, well-ordering, transfinite-induction]
aliases: [numeri ordinali, induzione transfinita, buon ordinamento]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter on ordinals (ordinal.tex): definition, comparison, order types, no set of all ordinals, transfinite induction and recursion, ordinal arithmetic."
---

Numbers answer two different questions: how many, and in what position. For finite collections the answers agree, but for infinite ones they part ways. Imagine a queue with one person for each natural number, and then one more person who stands behind all of them. The number of people is still countable, yet the queue is a new kind of queue, because it has a last person who comes after infinitely many others. Ordinal numbers describe positions in such queues. They continue $0,1,2,\dots$ with a first infinite position $\omega$, then $\omega+1$, $\omega+2$, and so on.

## Well-orderings and the definition

A strict total order $<$ on a set $X$ is a *well-ordering* if every non-empty subset of $X$ has a least element. The natural numbers are well-ordered. The integers are not, and neither are the positive rationals, since $1>\tfrac12>\tfrac13>\cdots$ has no least term.

In [Zermelo-Fraenkel set theory](zermelo-fraenkel-set-theory.md) we choose one standard set for each type of well-ordering. The idea is that an ordinal is the set of the ordinals before it.

**Definition.** A set $\alpha$ is *transitive* if $x\in y\in\alpha$ implies $x\in\alpha$. An *ordinal* is a transitive set on which the relation $\in$ is a well-ordering.

So $0=\varnothing$, $1=\{0\}$, $2=\{0,1\}$ and $\omega=\{0,1,2,\dots\}$ are ordinals. The set $\{1\}$ is not: $0\in1\in\{1\}$ but $0\notin\{1\}$. For ordinals we write $\alpha<\beta$ to mean $\alpha\in\beta$. An element $\gamma$ of an ordinal $\alpha$ is again an ordinal. Indeed $\gamma\subseteq\alpha$ by transitivity of $\alpha$, so $\in$ well-orders $\gamma$; and if $x\in y\in\gamma$, then $x,y,\gamma$ are elements of $\alpha$, where $\in$ is a transitive relation, so $x\in\gamma$.

The successor of $\alpha$ is $\alpha+1=\alpha\cup\{\alpha\}$. An ordinal that is neither $0$ nor a successor is a *limit* ordinal; $\omega$ is the first.

## Any two ordinals can be compared

**Lemma.** If $\alpha,\beta$ are ordinals and $\alpha\subsetneq\beta$, then $\alpha\in\beta$.

*Proof.* Let $\gamma$ be the least element of $\beta\setminus\alpha$. We show $\gamma=\alpha$. If $\delta\in\gamma$, then $\delta\in\beta$ by transitivity, and $\delta\in\alpha$ because $\gamma$ is the least element outside $\alpha$. So $\gamma\subseteq\alpha$. If $\delta\in\alpha$, then $\delta$ and $\gamma$ are both in $\beta$ and can be compared. If $\gamma=\delta$ or $\gamma\in\delta$, then $\gamma\in\alpha$, which is false. So $\delta\in\gamma$, and $\alpha\subseteq\gamma$. $\square$

**Theorem.** For ordinals $\alpha,\beta$ exactly one of $\alpha<\beta$, $\alpha=\beta$, $\beta<\alpha$ holds.

*Proof.* The set $\delta=\alpha\cap\beta$ is an ordinal, being transitive and well-ordered as a subset of $\alpha$. If $\delta\neq\alpha$ and $\delta\ne\beta$, the lemma gives $\delta\in\alpha$ and $\delta\in\beta$, hence $\delta\in\delta$. But $\delta$ is an element of $\alpha$, where $\in$ is a strict order, so $\delta\in\delta$ is impossible. Therefore $\delta=\alpha$ or $\delta=\beta$, that is $\alpha\subseteq\beta$ or $\beta\subseteq\alpha$, and the lemma gives one of the three cases. Two at once would give $\alpha\in\alpha$ or $\beta\in\beta$ by transitivity, which is impossible in the same way. $\square$

The same facts show that the union of a set of ordinals is an ordinal, its supremum. There is no set of all ordinals: it would be transitive and well-ordered by $\in$, so it would be an ordinal and an element of itself.

A further theorem, which we do not prove, explains the name *order type*: every well-ordered set is isomorphic to exactly one ordinal. Its proof uses the Replacement axiom.

## Transfinite induction

**Theorem.** Let $P$ be a property of ordinals. Suppose that, for every $\beta$, if $P(\alpha)$ holds for all $\alpha<\beta$ then $P(\beta)$ holds. Then $P$ holds for every ordinal.

*Proof.* Suppose $P(\gamma)$ fails. The set $\{\alpha\in\gamma+1\mid P(\alpha)\text{ fails}\}$ is not empty, so it has a least element $\beta$. Every $\alpha<\beta$ satisfies $P$, so $P(\beta)$ holds by hypothesis, a contradiction. $\square$

This is [strong induction](../../discrete-mathematics/logic-and-proof/mathematical-induction.md) with the natural numbers replaced by all ordinals. In practice one treats three cases: zero, successors, limits. The limit case is the new one, and it cannot be skipped. The property "$\alpha$ is finite" holds for $0$ and passes from $\alpha$ to $\alpha+1$, but it fails at $\omega$.

Definitions by *transfinite recursion* work in the same way: a value at $\beta$ may be defined from all the values at $\alpha<\beta$.

## Arithmetic

Addition is defined by recursion on the second term, where $\lambda$ is a limit:

$$
\alpha+0=\alpha,\qquad \alpha+(\beta+1)=(\alpha+\beta)+1,\qquad \alpha+\lambda=\sup_{\beta<\lambda}(\alpha+\beta).
$$

Multiplication is repeated addition:

$$
\alpha\cdot0=0,\qquad \alpha\cdot(\beta+1)=\alpha\cdot\beta+\alpha,\qquad \alpha\cdot\lambda=\sup_{\beta<\lambda}(\alpha\cdot\beta).
$$

In pictures, $\alpha+\beta$ is a copy of $\alpha$ followed by a copy of $\beta$, and $\alpha\cdot\beta$ is $\beta$ copies of $\alpha$ in a row.

![Four queues, each stick a position. One stick put before $\omega$ is absorbed; one put after it is a new last position. In $\omega\cdot2$ a second infinite queue follows the first.](../../../figures/mathematical-logic/set-theory/ordinals-as-queues.svg)

The definitions show that order matters:

$$
1+\omega=\sup_n(1+n)=\omega\ne\omega+1,\qquad 2\cdot\omega=\sup_n 2n=\omega\neq\omega+\omega=\omega\cdot2 .
$$

The two operations are associative, and $\alpha(\beta+\gamma)=\alpha\beta+\alpha\gamma$ holds. The other distributive law fails: $(1+1)\cdot\omega=\omega$, while $1\cdot\omega+1\cdot\omega=\omega\cdot2$.

## Worked examples

**A product.** Compute $(\omega+2)\cdot3$. By definition it is three copies in a row, and associativity lets us regroup:

$$
(\omega+2)+(\omega+2)+(\omega+2)=\omega+(2+\omega)+(2+\omega)+2=\omega+\omega+\omega+2=\omega\cdot3+2 .
$$

Each finite block that stands before an $\omega$ disappears, and only the last one survives. With natural numbers in place of $\omega$ nothing disappears: for $4$ the result is $6\cdot3=18=4\cdot3+6$.

**An induction.** We prove $1+\alpha=\alpha$ for every $\alpha\geq\omega$. For $\alpha=\omega$ it was computed above. If it holds for $\alpha$, then $1+(\alpha+1)=(1+\alpha)+1=\alpha+1$. If $\lambda>\omega$ is a limit and it holds for $\omega\le\beta<\lambda$, then

$$
1+\lambda=\sup_{\beta<\lambda}(1+\beta)=\sup_{\omega\le\beta<\lambda}\beta=\lambda .
$$

The values with $\beta<\omega$ can be dropped, since they are finite and smaller than the others. The hypothesis $\alpha\geq\omega$ is needed: $1+5=6$.

**A descent.** Start from $\omega\cdot2$ and go down at each step. The first move lands on some $\omega+n$ or on a natural number. From $\omega+n$ at most $n$ moves pass before we reach $\omega$ or a natural number, and any move from $\omega$ lands on a natural number. The descent always ends, but no bound on its length can be fixed before it starts.

## Common mistakes

- **Reading size into ordinals.** $\omega$, $\omega+1$ and $\omega\cdot2$ are different ordinals, but all are countable. Sizes are measured by [cardinal numbers](cardinal-numbers.md).
- **Subtracting on the right.** From $1+\omega=0+\omega$ we cannot conclude $1=0$. Cancellation on the left is valid.
- **Looking for "$\omega-1$".** A limit ordinal has no immediate predecessor.
- **Proving only the successor step.** That reaches the natural numbers and stops there.

## Where this leads

With the [axiom of choice](axiom-of-choice.md) every set can be well-ordered, so ordinals can count any set. Ordinals also index the levels of the universe of sets, and in *proof theory* they measure the strength of formal systems.
