---
id: discrete-mathematics/logic-and-proof/mathematical-induction
title: Mathematical induction
summary: Proving a statement for every natural number, or for every recursively built object, from a base case and a step.
prerequisites: [discrete-mathematics/logic-and-proof/methods-of-proof]
tags: [proof, induction, discrete-mathematics]
aliases: [principio di induzione, induzione matematica, structural induction]
references:
  - title: "Open Logic Text: induction on N"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/methods/induction/induction-on-N.tex
    license: CC-BY-4.0
    note: Checked the principle, the two parts of a proof and why they reach every number.
  - title: "Open Logic Text: strong induction"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/methods/induction/strong-induction.tex
    license: CC-BY-4.0
    note: Checked the strong form and why it contains its base case.
  - title: "Open Logic Text: structural induction"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/methods/induction/structural-induction.tex
    license: CC-BY-4.0
    note: Checked the principle for inductively defined sets, with initial objects and operations.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Suppose you can climb onto the first rung of a ladder, and from any rung you can reach the next one. Then you can reach every rung, however high, even though nobody has climbed the whole ladder for you. Mathematical induction turns this picture into a method of proof. To establish infinitely many statements $P(0), P(1), P(2), \dots$ you prove the first, and prove once and for all that each one implies its successor.

## The principle

Let $P(n)$ be a statement about a natural number $n$. If

1. **base case:** $P(0)$ is true, and
2. **induction step:** for every $n \ge 0$, if $P(n)$ is true then $P(n+1)$ is true,

then $P(n)$ is true for every natural number $n$.

In the step you take an arbitrary $n$ and assume $P(n)$, which is called the **induction hypothesis**, and derive $P(n+1)$. This is not circular. The hypothesis is assumed for one unspecified $n$, and what is proved is the implication $P(n) \to P(n+1)$, not $P(n)$ itself. The truth of the individual statements comes from the base case, passed along by the implications: $P(0)$, hence $P(1)$, hence $P(2)$, and so on.

The induction may also start from another integer $n_0$. If $P(n_0)$ holds, and $P(n) \to P(n+1)$ holds for every $n \ge n_0$, then $P(n)$ holds for all $n \ge n_0$.

## Why it works

Induction can be derived from another basic property of the natural numbers, the **well-ordering principle**: every non-empty set of natural numbers has a least element.

*Proof.* Assume the base case and the step, and suppose that $P$ fails for some number. The set of numbers where it fails is not empty, so it has a least element $m$. By the base case $m \ne 0$, so $m - 1$ is a natural number, and it is smaller than $m$, so $P(m-1)$ is true. The step applied to $n = m - 1$ gives $P(m)$, a contradiction. $\square$

The argument shows what is needed of the number system: every number other than 0 has a predecessor, and one cannot descend for ever. Over the integers or the positive reals the same scheme fails, since there going down need not end at a starting point.

## Worked example: sums of odd numbers

Adding the first odd numbers gives $1$, $1+3 = 4$, $1+3+5 = 9$, $1+3+5+7 = 16$. The results look like squares.

**Claim.** For every $n \ge 1$, $\;1 + 3 + 5 + \dots + (2n-1) = n^2$.

*Base case,* $n = 1$: the left side is $1$ and the right side is $1^2 = 1$.

*Step.* Let $n \ge 1$ and assume $1 + 3 + \dots + (2n - 1) = n^2$. The next odd number is $2(n+1) - 1 = 2n + 1$. Adding it to both sides,

$$
\underbrace{1 + 3 + \dots + (2n-1)}_{=\,n^2} + (2n+1) = n^2 + 2n + 1 = (n+1)^2,
$$

which is the claim for $n + 1$. $\square$

![(a) A square of side 4 divided into nested L-shaped strips of 1, 3, 5 and 7 cells: each strip turns a square of side n into one of side n + 1 by adding 2n + 1 cells. (b) A binary tree in which every internal node has two children; each internal node is labelled with the numbers of leaves and internal nodes in its subtree, and the first is always one more than the second.](../../../figures/discrete-mathematics/logic-and-proof/induction-squares-and-tree.svg)

Panel (a) shows the step as a picture. A square of side $n$ becomes a square of side $n + 1$ by adding a strip of $n$ cells on one side, $n$ cells on another, and one in the corner, $2n + 1$ in total.

Notice what induction did and did not do. It confirmed the formula, but the formula had to be guessed first, from small cases or from a picture.

## Strong induction

Sometimes $P(n)$ depends on earlier statements other than the one just before it. **Strong induction** allows all of them as hypotheses: if for every $n$ the truth of $P(k)$ for all $k < n$ implies $P(n)$, then $P(n)$ is true for every natural number $n$.

It follows from the ordinary form. Let $Q(n)$ be "$P(k)$ is true for all $k < n$". $Q(0)$ is true, because no natural number is smaller than 0. If $Q(n)$ is true, then $P(n)$ is true by the assumption, so $P(k)$ is true for all $k < n + 1$, which is $Q(n+1)$. By ordinary induction every $Q(n)$ is true, and $Q(n + 1)$ contains $P(n)$. No separate base case appears in the statement, but the argument for $n = 0$ has no hypotheses to use, so it must prove $P(0)$ outright.

**Claim.** Every amount of $n \ge 8$ cents can be paid exactly with coins of 3 and 5 cents.

*Proof.* Like the ordinary form, strong induction may start from another integer, here 8. The first three amounts are handled directly: $8 = 3 + 5$, $\;9 = 3 + 3 + 3$, $\;10 = 5 + 5$. Let $n \ge 11$ and assume the claim for every amount from 8 to $n - 1$. Then $n - 3 \ge 8$ is one of these amounts and can be paid. Adding a 3-cent coin pays $n$. $\square$

Three base cases are needed because the step reaches back by 3. With only $n = 8$ in the base, the argument would cover $8, 11, 14, \dots$ and miss 9 and 10. The bound 8 is the best possible, since 7 cannot be paid: with no 5-cent coin the total is a multiple of 3, and with one coin 2 cents are left.

## Structural induction

Natural numbers are built from 0 by repeatedly adding 1. Other objects are built in a similar way, from simple pieces by a few rules, and induction follows the rules. To prove that every object of the family has a property, prove it for the starting objects, and prove that each rule preserves it.

Define a **full binary tree** by two rules: a single node, called a leaf, is a full binary tree; and if $L$ and $R$ are full binary trees, a new node with $L$ and $R$ as its left and right subtrees is one as well. The new node is called internal.

**Claim.** In a full binary tree, the number $\ell$ of leaves is one more than the number $i$ of internal nodes.

*Proof.* A single leaf has $\ell = 1$ and $i = 0$, as required. For a tree built from $L$ and $R$, assume $\ell_L = i_L + 1$ and $\ell_R = i_R + 1$. The leaves of the new tree are those of $L$ and $R$, and its internal nodes are those of $L$ and $R$ plus the new root. So

$$
\ell = \ell_L + \ell_R = (i_L + 1) + (i_R + 1) = (i_L + i_R + 1) + 1 = i + 1. \qquad \square
$$

In panel (b) of the figure, the left subtree of the root has 3 leaves and 2 internal nodes, the right one has 2 and 1, and the whole tree has $3 + 2 = 5$ leaves and $2 + 1 + 1 = 4$ internal nodes. One reading of the result is that a knockout tournament with 5 players needs 4 matches, whatever the draw.

Structural induction can be reduced to strong induction on the number of construction steps. A recursive program that processes a tree has the same shape as the proof: a case for the leaf, and a case that combines the results for the two subtrees.

## Common mistakes

**Omitting the base case.** The statement "$n = n + 1$" passes the induction step: if $n = n + 1$, adding 1 gives $n + 1 = n + 2$. It is false for every $n$, and only the base case reveals it.

**A step that fails for one value.** Here is a "proof" that all horses have the same colour. One horse has the same colour as itself. Given $n + 1$ horses, the first $n$ share a colour by hypothesis, and so do the last $n$; since the two groups overlap, all $n + 1$ share it. The step breaks at $n = 1$: with two horses, the groups contain one horse each and do not overlap. From $n = 2$ on the step is sound, but the chain is already cut.

**Starting too early or too late.** The inequality $2^n > n^2$ is true for $n = 0$ and $n = 1$, false for $n = 2, 3, 4$, and true from $n = 5$ onwards. The base case has to be $5$: $32 > 25$. For the step, let $n \ge 5$ and $2^n > n^2$. Then $2^{n+1} > 2n^2 = n^2 + n \cdot n \ge n^2 + 5n > n^2 + 2n + 1 = (n+1)^2$, because $3n > 1$.

**Not using the hypothesis.** If the step never mentions $P(n)$, either a direct proof was possible, or something has gone wrong.

## Where this leads

Induction proves properties of whatever is defined step by step. It verifies solutions of recurrence relations, shows that a loop keeps an invariant from one iteration to the next, proves recursive programs correct, and gives the existence of a prime factorisation for every integer greater than 1. The idea extends beyond the natural numbers to any well-founded order, as introduced in the page on [equivalence relations and partial orders](equivalence-relations-and-partial-orders.md).
