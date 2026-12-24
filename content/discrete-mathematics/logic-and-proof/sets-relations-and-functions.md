---
id: discrete-mathematics/logic-and-proof/sets-relations-and-functions
title: Sets, relations and functions
summary: Sets and their operations, relations with their properties, and functions that are injective, surjective or bijective.
prerequisites: [discrete-mathematics/logic-and-proof/propositional-logic]
tags: [set-theory, discrete-mathematics, functions]
aliases: [insiemi relazioni e funzioni, teoria elementare degli insiemi]
references:
  - title: "Open Logic Text: unions, intersections, and differences"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/sets-functions-relations/sets/unions-and-intersections.tex
    license: CC-BY-4.0
    note: Checked the definitions of the set operations.
  - title: "Open Logic Text: special properties of relations"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/sets-functions-relations/relations/special-properties.tex
    license: CC-BY-4.0
    note: Checked reflexive, symmetric, anti-symmetric and transitive, and that symmetric and anti-symmetric are not opposites.
  - title: "Open Logic Text: inverses of functions"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/sets-functions-relations/functions/inverses.tex
    license: CC-BY-4.0
    note: Checked that a function has a two-sided inverse exactly when it is bijective, and that the inverse is unique.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most objects of discrete mathematics are described with three words. A **set** collects things, a **relation** says which things are linked, and a **function** sends each thing to exactly one other. A database table is a set of rows, "follows" on a social network is a relation between accounts, and a lookup by user number is a function. This page fixes the vocabulary, and shows that relations and functions can themselves be built out of sets.

## Sets

A set is a collection of objects, called its **elements**. We write $x \in A$ if $x$ is an element of $A$, and $x \notin A$ otherwise. A set is determined by its elements alone: order and repetition do not count, so $\{1, 2, 3\} = \{3, 1, 2, 2\}$. A set can also be given by a property, as in $\{x \in \mathbb{Z} : x^2 < 5\} = \{-2, -1, 0, 1, 2\}$. The **empty set** $\emptyset$ has no elements. We use $\mathbb{N} = \{0, 1, 2, \dots\}$, with 0 included, and $\mathbb{Z}, \mathbb{Q}, \mathbb{R}$ for the integers, the rationals and the reals.

$A$ is a **subset** of $B$, written $A \subseteq B$, if every element of $A$ is an element of $B$. Two sets are equal exactly when $A \subseteq B$ and $B \subseteq A$, and proving these two inclusions is the usual way to prove an equality. Notice that $\emptyset \subseteq A$ for every $A$, since the empty set has no element that could fail to be in $A$.

The operations on sets copy the connectives of [propositional logic](propositional-logic.md):

| Operation | Elements | Connective |
|---|---|---|
| union $A \cup B$ | $x \in A$ or $x \in B$ | $\lor$ |
| intersection $A \cap B$ | $x \in A$ and $x \in B$ | $\land$ |
| difference $A \setminus B$ | $x \in A$ and $x \notin B$ | $\land \lnot$ |

When all sets under discussion are subsets of a fixed set $U$, the **complement** of $A$ is $\overline{A} = U \setminus A$, which corresponds to $\lnot$. Because of this translation every logical equivalence gives an identity between sets. De Morgan's law $\lnot(p \lor q) \equiv \lnot p \land \lnot q$, applied with $p$ as "$x \in A$" and $q$ as "$x \in B$", says that $x \in \overline{A \cup B}$ exactly when $x \in \overline{A} \cap \overline{B}$. Hence $\overline{A \cup B} = \overline{A} \cap \overline{B}$.

## Power sets and products

The **power set** $\mathcal{P}(A)$ is the set of all subsets of $A$. For $A = \{a, b\}$ it is $\{\emptyset, \{a\}, \{b\}, \{a, b\}\}$. If $A$ has $n$ elements, $\mathcal{P}(A)$ has $2^n$: to build a subset, decide for each element whether to put it in, which makes $n$ independent choices with two options each, and different choices give different subsets. As a check, $n = 0$ gives $2^0 = 1$, and indeed $\mathcal{P}(\emptyset) = \{\emptyset\}$ has one element.

An **ordered pair** $(a, b)$ remembers which entry comes first: $(a, b) = (c, d)$ exactly when $a = c$ and $b = d$. The **Cartesian product** $A \times B$ is the set of all pairs $(a, b)$ with $a \in A$ and $b \in B$. For finite sets it has $|A| \cdot |B|$ elements, where $|A|$ is the number of elements of $A$.

## Relations

A **relation** from $A$ to $B$ is a subset $R \subseteq A \times B$. The pair $(a, b)$ belongs to $R$ when $a$ is related to $b$, also written $a \mathrel{R} b$. If $A = B$ we speak of a relation on $A$, and four properties are especially useful. $R$ is

- **reflexive** if $a \mathrel R a$ for every $a \in A$;
- **symmetric** if $a \mathrel R b$ implies $b \mathrel R a$;
- **antisymmetric** if $a \mathrel R b$ and $b \mathrel R a$ together imply $a = b$;
- **transitive** if $a \mathrel R b$ and $b \mathrel R c$ together imply $a \mathrel R c$.

**Example.** On $A = \{1, 2, 3, 4\}$ let $a \mathrel{D} b$ mean "$a$ divides $b$" and $a \mathrel{N} b$ mean "$|a - b| \le 1$". As sets,

$$
\begin{aligned}
D &= \{(1,1),(1,2),(1,3),(1,4),(2,2),(2,4),(3,3),(4,4)\}, \\
N &= \{(1,1),(1,2),(2,1),(2,2),(2,3),(3,2),(3,3),(3,4),(4,3),(4,4)\}.
\end{aligned}
$$

$D$ is reflexive, antisymmetric and transitive, but not symmetric, since $1 \mathrel D 2$ holds and $2 \mathrel D 1$ does not. $N$ is reflexive and symmetric, but not transitive: $1 \mathrel N 2$ and $2 \mathrel N 3$ hold, while $1 \mathrel N 3$ does not. Being close is not inherited along a chain. A single failing triple is enough to destroy transitivity, whereas to establish it one has to consider all of them.

## Functions

A **function** $f : A \to B$ is a relation from $A$ to $B$ in which every $a \in A$ appears as first entry of exactly one pair. That unique partner is written $f(a)$. $A$ is the **domain**, $B$ the **codomain**, and the set $\{f(a) : a \in A\}$ of values actually taken is the **image** of $f$. Two conditions hide in the words "exactly one": each input has a value, and it has no second one. "Is a parent of" is not a function from people to people, since some people have no child and others have several.

A function $f : A \to B$ is

- **injective** if different inputs have different values: $f(a) = f(a')$ implies $a = a'$;
- **surjective** if every $b \in B$ is the value of some $a \in A$, so the image is all of $B$;
- **bijective** if it is both.

In a drawing with arrows from $A$ to $B$, each point of $A$ sends out one arrow. Count what arrives at each point of $B$. Injective means at most one arrow, surjective at least one, bijective exactly one.

![Three arrow diagrams, each from a set on the left to a set on the right. (a) Injective, not surjective: no point receives two arrows, but z receives none. (b) Surjective, not injective: every point receives an arrow, and x receives two. (c) Bijective: every point receives exactly one arrow, so all arrows can be reversed.](../../../figures/discrete-mathematics/logic-and-proof/function-kinds.svg)

The domain and codomain matter as much as the rule. The rule $x \mapsto x^2$ is neither injective nor surjective as a function $\mathbb{R} \to \mathbb{R}$, since $(-2)^2 = 2^2$ and $-1$ is not a square. From $[0, \infty)$ to $\mathbb{R}$ it is injective, and from $[0, \infty)$ to $[0, \infty)$ it is bijective.

If $A$ and $B$ are finite with the same number $n$ of elements, an injective $f : A \to B$ is also surjective, and the other way round. An injective $f$ takes $n$ different values, which fill $B$. If $f$ is not injective, two inputs share a value, so at most $n - 1$ values are taken and some element of $B$ is missed. For infinite sets this fails: $n \mapsto n + 1$ from $\mathbb{N}$ to $\mathbb{N}$ is injective but misses 0.

## Composition and inverses

Given $f : A \to B$ and $g : B \to C$, the **composition** $g \circ f : A \to C$ sends $a$ to $g(f(a))$. The function on the right acts first. With $f(x) = x + 1$ and $g(x) = 2x$ on $\mathbb{Z}$, $(g \circ f)(3) = 8$ while $(f \circ g)(3) = 7$, so the order matters.

An **inverse** of $f$ is a function $g : B \to A$ with $g(f(a)) = a$ for all $a \in A$ and $f(g(b)) = b$ for all $b \in B$.

**Theorem.** $f : A \to B$ has an inverse if and only if it is bijective, and then the inverse is unique.

*Proof.* Suppose $g$ is an inverse. If $f(a) = f(a')$, applying $g$ to both sides gives $a = a'$, so $f$ is injective. Any $b \in B$ equals $f(g(b))$, so $f$ is surjective. Conversely, let $f$ be bijective. Each $b \in B$ is the value of at least one $a$, by surjectivity, and of at most one, by injectivity. Define $g(b)$ to be that $a$; both equations hold by construction. Finally, if $g$ and $h$ are both inverses, then $g(b) = g(f(h(b))) = h(b)$ for every $b$. $\square$

The inverse is written $f^{-1}$. For $f(x) = 2x + 1$ on $\mathbb{R}$, solving $y = 2x + 1$ gives $f^{-1}(y) = (y - 1)/2$. On $\mathbb{Z}$ the same rule has no inverse, because no integer $x$ gives $2x + 1 = 4$.

## Common mistakes

**Confusing $\in$ and $\subseteq$.** $1 \in \{1, 2\}$ and $\{1\} \subseteq \{1, 2\}$ are right, while $\{1\} \in \{1, 2\}$ is false. Likewise $\{\emptyset\}$ is not empty: it has one element.

**Treating antisymmetric as "not symmetric".** Equality is both symmetric and antisymmetric. The relation $\{(1,2),(2,1),(1,3)\}$ is neither.

**Reading injectivity backwards.** "Equal inputs give equal outputs" is true of every function. Injectivity is the converse.

**Building sets from arbitrary properties.** $R = \{x : x \notin x\}$ would satisfy $R \in R$ if and only if $R \notin R$, which is impossible. This is Russell's paradox. Selecting the elements of an already given set that have a property, as done here, avoids it.

## Where this leads

Combining the four properties in two ways gives [equivalence relations and partial orders](equivalence-relations-and-partial-orders.md). Comparing sets by bijections leads to [cardinality and countability](cardinality-and-countability.md), where infinite sets turn out to have different sizes. Finite products and subsets are the raw material of combinatorics, and a directed graph without repeated edges is a set of vertices with a relation on it.
