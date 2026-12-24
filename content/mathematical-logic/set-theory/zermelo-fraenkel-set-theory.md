---
id: mathematical-logic/set-theory/zermelo-fraenkel-set-theory
title: "Zermelo-Fraenkel set theory"
summary: "The axioms on which most mathematics is built, and how they avoid Russell's paradox."
prerequisites: [discrete-mathematics/logic-and-proof/predicate-logic, discrete-mathematics/logic-and-proof/sets-relations-and-functions]
tags: [set-theory, axioms, russell-paradox, foundations]
aliases: [teoria degli insiemi di Zermelo-Fraenkel, assiomi di Zermelo-Fraenkel, paradosso di Russell]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "Chapter on Zermelo-Fraenkel with choice (zfc.tex): list of axioms, encoding of pairs and naturals, classes; chapter on ordinals for the first levels of the hierarchy."
  - title: "Open Logic Text"
    author: "Open Logic Project"
    url: "https://github.com/OpenLogicProject/OpenLogic"
    license: "CC-BY-4.0"
    note: "File set-theory/ordinals/replacement.tex: statement of the Replacement scheme and what it adds to the other axioms."
---

It is tempting to say that a set is any collection we can describe. That idea is too generous: some descriptions lead to a contradiction. Zermelo-Fraenkel set theory, ZF for short, takes another route. It does not say what a set is. It lists a few rules that tell which sets exist and how new ones are made from old ones, and it lets us use nothing else. The rules are strong enough to build numbers, functions and spaces, and careful enough that the known paradoxes can no longer be carried out.

## The paradox to be avoided

Suppose that every property defined a set. Then the property "is not an element of itself" would define

$$
R = \{x \mid x\notin x\}.
$$

Is $R$ an element of itself? By definition, $R\in R$ holds exactly when $R\notin R$. One of the two must hold, and each implies the other, so the theory is contradictory. This is Russell's paradox. Nothing in it depends on infinity or on a vague word. The fault lies in the principle that any property has a set as its extension.

## The axioms

The theory is written in [predicate logic](../../discrete-mathematics/logic-and-proof/predicate-logic.md) with one relation symbol besides equality, $x\in y$. The variables range over sets, and the elements of sets are again sets. The notation $x\subseteq y$ abbreviates $\forall z\,(z\in x\Rightarrow z\in y)$.

1. **Extensionality.** Two sets with the same elements are equal.
2. **Empty set.** There is a set $\varnothing$ with no elements.
3. **Pairing.** For any $x$ and $y$ there is a set $\{x,y\}$ whose elements are exactly $x$ and $y$.
4. **Union.** For any set $a$ there is a set $\bigcup a$ whose elements are the elements of the elements of $a$.
5. **Power set.** For any $x$ there is a set $\mathcal P(x)$ whose elements are the subsets of $x$.
6. **Infinity.** There is a set $I$ with $\varnothing\in I$ and such that $x\in I$ implies $x\cup\{x\}\in I$.
7. **Separation.** For any set $A$ and any formula $\varphi(x)$, possibly with parameters, there is the set $\{x\in A\mid\varphi(x)\}$.
8. **Replacement.** If a formula $\varphi(x,y)$ assigns to each $x$ in a set $A$ exactly one $y$, there is a set whose elements are precisely those $y$.
9. **Foundation.** Every non-empty set $x$ has an element $y$ with $x\cap y=\varnothing$.

Separation and Replacement are schemes: each formula gives one axiom, so the list is infinite. The list also has some redundancy; for instance, Separation follows from Replacement together with the empty set. Adding the [axiom of choice](axiom-of-choice.md) gives the theory called ZFC.

## What happens to Russell's argument

In ZF a property can only cut a subset out of a set that is already given. Russell's reasoning then becomes a harmless theorem.

**Theorem.** For every set $A$, the set $R_A=\{x\in A\mid x\notin x\}$ is not an element of $A$. In particular there is no set of all sets.

*Proof.* $R_A$ exists by Separation. For every $x$,

$$
x\in R_A\iff x\in A\ \text{ and }\ x\notin x .
$$

Suppose $R_A\in A$ and take $x=R_A$. The first condition on the right is true, so $R_A\in R_A\iff R_A\notin R_A$, a contradiction. Hence $R_A\notin A$. If a set $V$ contained every set, it would contain $R_V$, against what was just proved. $\square$

The proof does not use Foundation. With Foundation we know more: no set is an element of itself. If $x\in x$, apply the axiom to $\{x\}$. Its only element is $x$, and $x\cap\{x\}$ contains $x$, so it is not empty; the axiom fails. Therefore $R_A=A$ for every $A$.

We may still speak of the *class* of all sets, meaning simply the formula $x=x$. A class that is not a set is called a proper class, and it cannot be an element of anything.

## Building ordinary objects

The [relations and functions](../../discrete-mathematics/logic-and-proof/sets-relations-and-functions.md) of everyday mathematics are sets of ordered pairs, so it is enough to encode the pairs. Put

$$
(x,y) = \{\{x\},\{x,y\}\}.
$$

**Proposition.** $(x,y)=(a,b)$ if and only if $x=a$ and $y=b$.

*Proof.* One direction is clear. For the other, suppose the two sets are equal. The element $\{x\}$ of the first is $\{a\}$ or $\{a,b\}$. In both cases $a\in\{x\}$, so $a=x$. The equality now reads $\{\{x\},\{x,y\}\}=\{\{x\},\{x,b\}\}$. If $y=x$, the left side has the single element $\{x\}$, so $\{x,b\}=\{x\}$ and $b=x=y$. If $y\ne x$, the set $\{x,y\}$ is different from $\{x\}$, so it equals $\{x,b\}$; since $y\neq x$, we get $y=b$. $\square$

Products exist too. If $x\in A$ and $y\in B$, then $\{x\}$ and $\{x,y\}$ are subsets of $A\cup B$, so $(x,y)\in\mathcal P(\mathcal P(A\cup B))$. Separation then cuts $A\times B$ out of this set.

The natural numbers are $0=\varnothing$, $1=\{0\}$, $2=\{0,1\}$, and in general $n+1=n\cup\{n\}$. Infinity guarantees that they form a set $\omega$. The [construction of the number systems](construction-of-the-number-systems.md) goes on from there.

## Worked example: the first levels of the universe

Start from nothing and take power sets repeatedly: $V_0=\varnothing$ and $V_{n+1}=\mathcal P(V_n)$. The first levels are

$$
V_1=\{0\},\qquad V_2=\{0,1\},\qquad V_3=\{0,1,2,\{1\}\}.
$$

A set with $m$ elements has $2^m$ subsets, so the sizes of $V_0,\dots,V_5$ are $0,1,2,4,16,65536$. The pair $(0,1)=\{\{0\},\{0,1\}\}=\{1,2\}$ has its elements in $V_3$, so it appears in $V_4$. It is not in $V_3$, because $2\notin V_2$.

![The universe of sets grows in levels. Each level holds the subsets of the one below; the number of sets is written on the right. The union of the finite levels is $V_\omega$, and the process goes on beyond it.](../../../figures/mathematical-logic/set-theory/cumulative-hierarchy.svg)

The union $V_\omega$ of all these levels is a good test of the axioms. Interpret "set" as "element of $V_\omega$". Pairs, unions, power sets and subsets of its elements are again in $V_\omega$, since each construction raises the level by a finite amount. Images are fine too, because a finite set of elements lies in some $V_n$. But every element of $V_\omega$ is finite, so Infinity fails there. This shows that Infinity cannot be derived from the other axioms, assuming that ZF itself is consistent: without it, there might be only finite sets.

## Common mistakes

- **Writing $\{x\mid\varphi(x)\}$ without a containing set.** Separation needs a set $A$ to cut from. Some such expressions are proper classes.
- **Confusing $\in$ and $\subseteq$.** The set $\{1\}$ is a subset of $2=\{0,1\}$, but not an element of it.
- **Thinking that Foundation blocks Russell's paradox.** Adding an axiom never removes a contradiction. What removes it is the weaker comprehension principle.
- **Believing that ZF has been proved free of contradictions.** By *Gödel's second incompleteness theorem*, if ZF is consistent it does not prove its own consistency. What we can say is that the known paradoxes no longer go through.

## Where this leads

Replacement is what allows counting far past the finite: the other axioms give $\omega,\omega+1,\omega+2,\dots$, but they do not prove that these form a set. The numbers obtained in this way are the [ordinal numbers](ordinal-numbers.md), which also index the later levels $V_\alpha$. Infinite sizes are measured by the [cardinal numbers](cardinal-numbers.md). There are natural questions that these axioms leave open; the best known is the *continuum hypothesis*.
