---
id: discrete-mathematics/logic-and-proof/methods-of-proof
title: Methods of proof
summary: Direct proof, contraposition, contradiction and case analysis, and how to choose among them.
prerequisites: [discrete-mathematics/logic-and-proof/predicate-logic]
tags: [proof, logic, discrete-mathematics]
aliases: [tecniche di dimostrazione, dimostrazione per assurdo, proof techniques]
references:
  - title: "Open Logic Text: inference patterns"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/methods/proofs/inference-patterns.tex
    license: CC-BY-4.0
    note: Checked conditional proof, universal and existence claims, and proof by cases.
  - title: "Open Logic Text: proof by contradiction"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/methods/proofs/proof-by-contradiction.tex
    license: CC-BY-4.0
    note: Checked the pattern of a proof by contradiction and the care needed when negating the claim.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A proof is a finite chain of statements in which each one is an assumption, a known fact, or a consequence of earlier ones, and the last is the claim. Testing a million cases may convince you that something is true, but only a proof covers the cases you did not test. Finding a proof takes ingenuity. Its outline, however, is usually suggested by the logical form of the claim, and a few outlines cover most of what appears in practice. This page presents them on small facts about integers, where each step can be checked by hand.

Throughout, an integer $n$ is **even** if $n = 2k$ for some integer $k$, and **odd** if $n = 2k + 1$ for some integer $k$. Every integer is one or the other, and none is both.

## Direct proof

Most theorems have the form "for all $x$, if $P(x)$ then $Q(x)$". A direct proof takes an arbitrary $x$, assumes $P(x)$, and derives $Q(x)$. It needs to say nothing about the case where $P(x)$ is false, since the implication is then true by the truth table of [propositional logic](propositional-logic.md). Because nothing is assumed about $x$ except $P(x)$, the conclusion holds for every such $x$.

**Claim.** If $a$ and $b$ are odd integers, then $ab$ is odd.

*Proof.* Let $a = 2j + 1$ and $b = 2k + 1$, with $j$ and $k$ integers. Then

$$
ab = (2j+1)(2k+1) = 4jk + 2j + 2k + 1 = 2(2jk + j + k) + 1,
$$

which has the form $2m + 1$ with $m = 2jk + j + k$ an integer. So $ab$ is odd. $\square$

The proof unfolds the definition in the hypothesis, does a computation, and folds the definition in the conclusion. Many first proofs have this shape. Note the two letters $j$ and $k$: writing $a = 2k+1$ and $b = 2k+1$ would silently assume $a = b$. As a check, $a = 5$ and $b = 7$ have $j = 2$, $k = 3$, so $m = 12 + 2 + 3 = 17$ and $ab = 35 = 2 \cdot 17 + 1$.

## Contraposition

An implication $P \to Q$ is equivalent to its contrapositive $\lnot Q \to \lnot P$. A direct proof of the second is therefore a proof of the first, and it is the better route when $\lnot Q$ gives more to work with than $P$.

**Claim.** Let $n$ be an integer. If $n^2$ is even, then $n$ is even.

A direct attempt starts from $n^2 = 2k$ and gets stuck, because taking a square root says nothing useful about $n$. The contrapositive starts from $n$ itself.

*Proof.* We show that if $n$ is not even, then $n^2$ is not even. If $n$ is not even it is odd, and by the previous claim with $a = b = n$ the product $n \cdot n = n^2$ is odd, hence not even. $\square$

## Contradiction

To prove a statement $S$, assume $\lnot S$ and derive something impossible. Since correct steps lead from true statements only to true ones, the assumption $\lnot S$ must be false, and $S$ is true. The method suits claims that something does not exist or cannot be done: the assumption then hands you a concrete object to examine.

**Claim.** $\sqrt 2$ is irrational: no fraction of integers has square 2.

*Proof.* Suppose some fraction does. Reduce it to lowest terms, $p/q$, so that $p$ and $q$ have no common factor greater than 1. From $p^2/q^2 = 2$ we get $p^2 = 2q^2$. So $p^2$ is even, and by the previous claim $p$ is even, say $p = 2r$. Substituting, $4r^2 = 2q^2$, that is $q^2 = 2r^2$. So $q^2$ is even, and $q$ is even too. Then $p$ and $q$ share the factor 2, which contradicts the choice of lowest terms. $\square$

To prove an implication $P \to Q$ by contradiction one assumes the negation, which is $P \land \lnot Q$, and looks for a clash. If the clash found is with $P$, and $P$ was not used on the way, what has been written is a proof by contraposition with an unnecessary frame around it.

![Three columns with the steps of the page's proofs. Direct: from a and b odd, down to ab odd. Contraposition: from n odd, down to n squared odd, which proves the claim read backwards. Contradiction: from p over q equal to root 2 in lowest terms, down to p and q both even, which clashes with the assumption.](../../../figures/discrete-mathematics/logic-and-proof/proof-shapes.svg)

The figure compares where each proof begins and ends. The first two have a fixed target, known in advance. In a proof by contradiction the end point is any impossibility, which gives more freedom but also less guidance, and an algebra slip can produce a false contradiction that looks like success.

## Case analysis

If it is known that at least one of $C_1, \dots, C_k$ holds, then to prove $S$ it is enough to prove it separately under each of them. The cases may overlap, but together they must cover every possibility.

**Claim.** The square of an integer leaves remainder 0 or 1 when divided by 4.

*Proof.* If $n = 2k$, then $n^2 = 4k^2$, with remainder 0. If $n = 2k + 1$, then $n^2 = 4k^2 + 4k + 1 = 4(k^2 + k) + 1$, with remainder 1. Every integer is even or odd, so the cases are complete. $\square$

This has a consequence that no amount of testing could establish. A sum of two squares leaves remainder $0 + 0$, $0 + 1$, $1 + 0$ or $1 + 1$, that is 0, 1 or 2, and never 3. So $2023 = 4 \cdot 505 + 3$ is not a sum of two squares of integers.

When two cases differ only by exchanging the names of variables, it is common to treat one and say "without loss of generality". Use the phrase only if the exchange really turns one case into the other.

## Existence and counterexamples

To prove $\exists x\, P(x)$, the simplest way is to produce an $x$ and check it. Such a proof is called constructive. There are also proofs that an object exists without identifying it.

**Claim.** There are irrational numbers $a, b > 0$ with $a^b$ rational.

*Proof.* Consider $c = \sqrt2^{\sqrt2}$. If $c$ is rational, take $a = b = \sqrt 2$. If $c$ is irrational, take $a = c$ and $b = \sqrt 2$: then $a^b = \sqrt2^{\,\sqrt2 \cdot \sqrt2} = \sqrt2^{\,2} = 2$. $\square$

One of the two pairs works, and the proof does not say which. (It can be shown by much deeper methods that $c$ is irrational.)

To disprove $\forall x\, P(x)$, one counterexample is enough, by the negation rule of [predicate logic](predicate-logic.md). A famous warning is the expression $n^2 + n + 41$:

```python
def is_prime(m):
    return m > 1 and all(m % d for d in range(2, int(m**0.5) + 1))

n = 0
while is_prime(n * n + n + 41):
    n += 1
print(n, n * n + n + 41, 41 * 41)
```

```output
40 1681 1681
```

It gives a prime for $n = 0, 1, \dots, 39$, forty successes in a row, and then $1681 = 41^2$. That one failure refutes the claim that it is prime for every natural number $n$.

## Choosing a method

Start by writing the claim with its quantifiers and connectives, and look at its form.

| Claim | First thing to try |
|---|---|
| $\forall x\, (P(x) \to Q(x))$ | take any $x$, assume $P(x)$, unfold definitions |
| the same, with $Q$ negative or hard to reach | contraposition |
| "no $x$ satisfies $P$" | assume one does, find a contradiction |
| $P \leftrightarrow Q$ | two proofs, $P \to Q$ and $Q \to P$ |
| "$A$ or $B$" | assume $\lnot A$ and prove $B$ |
| $\exists x\, P(x)$ | build an example |
| $\forall n \in \mathbb{N}\; P(n)$ | direct proof, or induction |

Small examples help before and during the search. They reveal whether the claim is plausible, and often which feature of the hypothesis makes it work. If a proof never uses one of the hypotheses, either that hypothesis is superfluous or there is a mistake.

## Common mistakes

**Assuming the conclusion.** Deriving a true statement from the claim proves nothing. From $1 = -1$ squaring gives $1 = 1$, which is true, although the start is false. A chain that begins with the claim is acceptable only if every step can be reversed.

**Proving the converse.** Showing that every even $n$ has an even square does not show that an even square comes from an even $n$.

**Negating wrongly.** For a proof by contradiction of "every element of $A$ has property $P$", the assumption is that some element of $A$ lacks $P$, not that all of them do.

**Leaving out a case.** Dividing both sides of an equation by $x$ silently excludes $x = 0$, which must be treated apart.

## Where this leads

Claims about all natural numbers often resist the methods above, because the general case has no obvious handle except the previous number. That handle is the subject of [mathematical induction](mathematical-induction.md). A particularly fruitful proof by contradiction, Cantor's diagonal argument, is the core of [cardinality and countability](cardinality-and-countability.md). The contradiction pattern is also used later to show that certain problems cannot be solved by any algorithm.
