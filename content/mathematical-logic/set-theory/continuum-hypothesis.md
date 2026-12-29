---
id: mathematical-logic/set-theory/continuum-hypothesis
title: "Continuum hypothesis"
summary: "Whether a size lies between the integers and the reals, and why the usual axioms cannot decide it."
prerequisites: [mathematical-logic/set-theory/cardinal-numbers, mathematical-logic/model-theory/lowenheim-skolem-theorem]
tags: [set-theory, cardinals, independence]
aliases: [ipotesi del continuo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Open Logic Text"
    author: "Open Logic Project"
    url: "https://github.com/OpenLogicProject/OpenLogic"
    license: "CC-BY-4.0"
    note: "Set theory, cardinal arithmetic, section The Continuum Hypothesis: alephs and beths, CH, GCH, results of Gödel and Cohen."
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter Breaking the continuum hypothesis: finite conditions, distinct generic reals, countable chain condition."
---

There are more real numbers than integers: no list, however long, contains them all. Is there anything in between? In other words, is there a set of real numbers too large to be listed and yet too small to be matched one to one with the whole line? The continuum hypothesis says no. The remarkable fact is that the usual axioms of set theory neither prove nor refute it, provided that they are consistent. This is not a statement about our lack of skill; it is itself a theorem.

## The statement

Write $|A|$ for the [cardinal number](cardinal-numbers.md) of a set $A$. The infinite cardinals are arranged in a sequence $\aleph_0<\aleph_1<\aleph_2<\dots$, where $\aleph_0=|\mathbb N|$ and $\aleph_1$ is the smallest uncountable cardinal. The real line has as many points as there are sets of natural numbers:
$$
|\mathbb R|=|\mathcal P(\mathbb N)|=2^{\aleph_0}.
$$
Cantor's theorem gives $2^{\aleph_0}>\aleph_0$, hence $2^{\aleph_0}\ge\aleph_1$. We work in ZFC, that is, [Zermelo-Fraenkel set theory](zermelo-fraenkel-set-theory.md) with the [axiom of choice](axiom-of-choice.md).

**Continuum hypothesis (CH).** $2^{\aleph_0}=\aleph_1$.

*Equivalently: every infinite set $A\subseteq\mathbb R$ has either the size of $\mathbb N$ or the size of $\mathbb R$.* If CH holds and $A$ is infinite, then $\aleph_0\le|A|\le\aleph_1$, and nothing lies strictly between. If CH fails, then $\aleph_1<2^{\aleph_0}$, so there is an injection of a set of size $\aleph_1$ into $\mathbb R$, and its image is an intermediate set.

The *generalised* hypothesis, GCH, asks for the same at each level: $2^{\aleph_\alpha}=\aleph_{\alpha+1}$ for every ordinal $\alpha$.

## Looking for an intermediate set

It is natural to test familiar sets. The rational numbers and the algebraic numbers are countable. An interval $(0,1)$ has the size of the line, through the bijection $x\mapsto\tan(\pi x-\frac\pi2)$. The Cantor set consists of the sums
$$
\sum_{k\ge1}\frac{2b_k}{3^k},\qquad b_k\in\{0,1\},
$$
one for each sequence of bits, so it has size $2^{\aleph_0}$ although its length is zero: after $n$ steps the remaining length is $(2/3)^n$, for example $0.0173$ when $n=10$.

None of these is intermediate, and it is no accident. It can be proved in ZFC that every uncountable *closed* set of real numbers, and more generally every uncountable *Borel* set, contains a copy of the Cantor set, and so has size $2^{\aleph_0}$. We quote this result. If an intermediate set exists, it cannot be of the kind that one usually writes down.

## What the axioms do say

ZFC does not leave the value of $2^{\aleph_0}$ completely free.

**Theorem.** The real line is not a union $A_0\cup A_1\cup A_2\cup\dots$ of countably many sets each of size smaller than $2^{\aleph_0}$. In particular $2^{\aleph_0}\ne\aleph_\omega$.

*Proof.* The set $S$ of all sequences $f:\mathbb N\to\mathbb R$ has size $(2^{\aleph_0})^{\aleph_0}=2^{\aleph_0\cdot\aleph_0}=2^{\aleph_0}$. So it is enough to prove the claim for $S$ in place of $\mathbb R$. Let $A_0,A_1,\dots$ be subsets of $S$, each of size smaller than $2^{\aleph_0}$. For each $n$ consider the set of values $\{f(n):f\in A_n\}\subseteq\mathbb R$. It has at most $|A_n|<2^{\aleph_0}$ elements, so some real number $g(n)$ is missing from it; choose one for each $n$. The sequence $g$ belongs to $S$. It is not in $A_n$, because every member of $A_n$ takes at $n$ a value different from $g(n)$. As this holds for all $n$, the union is not $S$.

If $2^{\aleph_0}$ were $\aleph_\omega$, then $\mathbb R$ would be in bijection with $\aleph_\omega=\bigcup_n\aleph_n$, a countable union of smaller sets, which was just excluded. $\blacksquare$

So $\aleph_1$, $\aleph_2$ and $\aleph_{17}$ are not ruled out by this argument, while $\aleph_\omega$ is.

## Why the axioms cannot decide

To show that a statement does not follow from some axioms, one exhibits a structure in which the axioms hold and the statement fails. This is how one knows that the commutative law does not follow from the axioms of groups. Here the structures are models of set theory, and two of them are needed.

**Theorem (Gödel; Cohen).** If ZFC is consistent, then so is ZFC together with CH, and so is ZFC together with the negation of CH.

The proofs are long, and here we give the idea of each, with one key step proved.

*A model where CH holds.* Gödel restricts attention to the *constructible* sets, built in stages indexed by the [ordinals](ordinal-numbers.md), adding at each stage just the sets definable from the previous one. The resulting universe satisfies ZFC. With so few sets around, there are just enough sets of integers to fill $\aleph_1$, and even GCH holds.

*A model where CH fails.* Cohen starts from a countable model $M$. That a theory about uncountable sets can have a countable model is the content of the [Löwenheim-Skolem theorem](../model-theory/lowenheim-skolem-theorem.md); the sets that $M$ calls uncountable simply have no enumeration *inside* $M$. (Existence of such an $M$ in the precise form needed takes some care, which we skip.) Since $M$ is countable, there are many sets of integers outside it, and one adds $\aleph_2$ of them, where $\aleph_2$ is meant in the sense of $M$. The new sets are described by finite pieces of information.

## Worked example: finite conditions

A **condition** is a function $q$ with values $0$ and $1$ defined on finitely many pairs $(\alpha,n)$, with $\alpha<\omega_2$ and $n\in\mathbb N$, where $\omega_2$ is again meant in the sense of $M$. Think of a table with $\omega_2$ rows, in which finitely many entries are filled. A condition is *stronger* when it fills more entries and keeps the old ones. The method, called **forcing**, produces a complete table $G$ that meets every *dense* set $D\in M$ of conditions, where dense means that each condition can be extended to one in $D$. Such a table exists because $M$ is countable: list the dense sets $D_0,D_1,\dots$ of $M$ and extend a condition step by step, entering $D_k$ at step $k$.

**Lemma.** In such a table any two rows $\alpha\neq\beta$ are different.

*Proof.* Let $D$ be the set of conditions $q$ such that, for some $n$, both $q(\alpha,n)$ and $q(\beta,n)$ are defined and different. Given any condition $q$, finitely many columns are touched; pick a column $n$ that is not, and add $q(\alpha,n)=0$, $q(\beta,n)=1$. The result is a stronger condition in $D$. So $D$ is dense, $G$ meets it, and the rows differ at some $n$. $\blacksquare$

![A finite condition on three rows. The two rows in the box agree wherever both are filled; the untouched column $n=5$, shown in red, is used to make them differ.](../../../figures/mathematical-logic/set-theory/finite-condition.svg)

In the figure nine entries are filled, in columns $0$ to $4$. Rows $\alpha$ and $\beta$ are both filled in columns $0$ and $3$, where they agree. Column $5$ is free, and two more entries separate them, eleven in all.

Every row is a set of integers, so the enlarged model has at least $\aleph_2^M$ of them. One point remains, and it is essential: the new model might contain a new bijection that makes the old $\aleph_2$ smaller. This does not happen, because every family of pairwise contradictory conditions is countable; we do not prove this here. Hence $2^{\aleph_0}\ge\aleph_2$ in the new model, and CH fails there.

## Common mistakes

- *Defining $\aleph_1$ as the size of the real line.* It is the first uncountable cardinal. That the two agree is exactly CH.
- *"Independent" as "true in some sense and false in another".* Independence concerns what follows from ZFC. Whether further axioms should settle the question is a matter of debate.
- *Forgetting consistency.* If ZFC were inconsistent it would prove everything, CH and its negation included.
- *Thinking that forcing changes the integers.* It adds new sets of integers; the integers themselves stay the same.

The next topics are *constructible sets*, *forcing* and *large cardinals*.
