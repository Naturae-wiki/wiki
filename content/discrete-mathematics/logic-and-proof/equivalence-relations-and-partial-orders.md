---
id: discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders
title: Equivalence relations and partial orders
summary: Relations that split a set into classes, relations that rank its elements, Hasse diagrams and well-founded orders.
prerequisites: [discrete-mathematics/logic-and-proof/sets-relations-and-functions]
tags: [relations, order-theory, discrete-mathematics]
aliases: [relazioni di equivalenza e d'ordine, insiemi parzialmente ordinati, poset]
references:
  - title: "Open Logic Text: equivalence relations"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/sets-functions-relations/relations/equivalence-relations.tex
    license: CC-BY-4.0
    note: Checked classes, quotient, the criterion for equal classes and the example of remainders.
  - title: "Open Logic Text: orders"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/sets-functions-relations/relations/orders.tex
    license: CC-BY-4.0
    note: Checked partial, linear and strict orders, how to pass between them, and divisibility as an example.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two uses of relations appear everywhere. One is to declare some objects interchangeable for a certain purpose: two times of day that show the same position of the minute hand, two programs with the same output. The other is to say that some objects come before others: tasks that must precede tasks, sets contained in sets. The first use leads to equivalence relations, which cut a set into separate classes. The second leads to partial orders, which arrange it in layers. Both are defined by three of the properties introduced in [sets, relations and functions](sets-relations-and-functions.md), and they differ in one of them.

## Equivalence relations and their classes

An **equivalence relation** $\sim$ on a set $A$ is reflexive, symmetric and transitive. The **class** of $a \in A$ is the set of everything equivalent to it,

$$
[a] = \{x \in A : x \sim a\},
$$

and the **quotient** $A/{\sim}$ is the set of all classes. A **partition** of $A$ is a collection of non-empty subsets of $A$ such that every element of $A$ lies in exactly one of them.

**Theorem.** The classes of an equivalence relation on $A$ form a partition of $A$. Conversely, every partition of $A$ consists of the classes of an equivalence relation.

*Proof.* By reflexivity $a \in [a]$, so classes are not empty and every element lies in at least one. It remains to show that two classes with a common element coincide. Let $c \in [a]$ and $c \in [b]$, so $c \sim a$ and $c \sim b$. Symmetry gives $a \sim c$, and transitivity gives $a \sim b$. If now $x \in [a]$, then $x \sim a$ and $a \sim b$ give $x \sim b$, so $x \in [b]$. Hence $[a] \subseteq [b]$, and exchanging the roles of $a$ and $b$ gives equality.

For the converse, given a partition let $x \sim y$ mean that $x$ and $y$ lie in the same part. This is reflexive since each $x$ lies in some part, symmetric by its wording, and transitive because each element lies in one part only. The class of $x$ is the part that contains it. $\square$

Each of the three properties did a definite job in the proof. If one is missing, the conclusion can fail: with "differs by at most 1" on $\{1, 2, 3\}$, which is not transitive, the sets $\{1, 2\}$ and $\{1, 2, 3\}$ of elements related to 1 and to 2 overlap without being equal.

## Example: remainders

Fix $n \ge 1$ and let $a \sim b$ mean that $n$ divides $a - b$. This is an equivalence relation on $\mathbb{Z}$: $n$ divides $0$; if it divides $a - b$ it divides $b - a$; and if it divides $a - b$ and $b - c$ it divides their sum $a - c$. For $n = 3$ on the set $\{0, 1, \dots, 8\}$ the classes are

$$
[0] = \{0, 3, 6\}, \qquad [1] = \{1, 4, 7\}, \qquad [2] = \{2, 5, 8\}.
$$

A class has many names: $[1]$, $[4]$ and $[7]$ are one and the same set. This is why an operation defined through a representative needs checking. "Add the classes by adding representatives", $[a] + [b] = [a + b]$, is **well defined**: if $a \sim a'$ and $b \sim b'$, then $(a + b) - (a' + b') = (a - a') + (b - b')$ is divisible by 3, so the result does not depend on the names chosen. In contrast "a class is even if its representative is even" is meaningless, because $0 \sim 3$ and one of them is even and the other odd.

## Partial orders

A **partial order** $\preceq$ on a set $A$ is reflexive, antisymmetric and transitive. It is a **total** (or linear) order if in addition any two elements are comparable, that is, $a \preceq b$ or $b \preceq a$ for all $a, b$. The usual $\le$ on numbers is total. Inclusion $\subseteq$ between the subsets of a set with at least two elements is not, since for two different elements $a$ and $b$ the sets $\{a\}$ and $\{b\}$ are not contained in one another. Divisibility $a \mid b$ on the positive integers is a partial order too: if $a \mid b$ and $b \mid a$ then $a \le b$ and $b \le a$, so $a = b$. On all integers antisymmetry is lost, because $2 \mid -2$ and $-2 \mid 2$.

The **strict** version $a \prec b$ means $a \preceq b$ and $a \ne b$. It is transitive: $a \prec b \prec c$ gives $a \preceq c$, and $a = c$ is impossible, since $a \preceq b \preceq a$ would force $a = b$. It is also irreflexive, meaning that $a \prec a$ never holds.

## Hasse diagrams

Drawing an arrow for every pair of an order produces a tangle, and most arrows are redundant. We say that $b$ **covers** $a$ if $a \prec b$ and no $c$ satisfies $a \prec c \prec b$. The **Hasse diagram** of a finite order has a point for each element and a line from $a$ up to $b$ whenever $b$ covers $a$.

No information is lost. If $a \prec b$ in a finite set, either $b$ covers $a$, or some element lies strictly between them, and it can be inserted: $a \prec c \prec b$. Repeat on each gap. A chain contains no element twice, so the insertion must stop, and it leaves a chain of covers climbing from $a$ to $b$. Hence $a \preceq b$ exactly when there is an upward path from $a$ to $b$, possibly of length zero.

![(a) The relation of equal remainder modulo 3 on the numbers 0 to 8, with rows and columns sorted by class: the related pairs, shown as filled squares, form three separate blocks. (b) Hasse diagram of the divisors of 12 under divisibility, where 7 lines carry all the 12 strict relations.](../../../figures/discrete-mathematics/logic-and-proof/classes-and-hasse.svg)

For the divisors $1, 2, 3, 4, 6, 12$ of 12 there are 12 strict relations $a \prec b$. Counting by the smaller element they are $5 + 3 + 2 + 1 + 1 + 0$. Only 7 are covers: 1–2, 1–3, 2–4, 2–6, 3–6, 4–12 and 6–12. The relation $3 \mid 12$ is not drawn, but follows from the path 3, 6, 12. The elements 4 and 6 are not comparable, and neither are 2 and 3, nor 3 and 4.

An element is **minimal** if nothing lies strictly below it, and it is the **least** element if it lies below everything else. The two notions agree in a total order but not in general. Remove 1 from the diagram: then 2 and 3 are both minimal, and there is no least element. Maximal and greatest are defined in the same way at the top. Every finite non-empty partially ordered set has a minimal element, since starting anywhere and stepping down as long as possible never revisits an element, and so must end.

A finite partial order can always be extended to a total one: take a minimal element out, put it first in a list, and repeat with the rest. For the divisors of 12 this may give 1, 3, 2, 6, 4, 12. The later page on topological sorting turns this remark into an algorithm for scheduling tasks.

## Well-founded orders

A partial order is **well-founded** if every non-empty subset has a minimal element. Equivalently, there is no infinite descending chain $a_0 \succ a_1 \succ a_2 \succ \dots$. For if such a chain exists, the set of its elements has no minimal element. And if some non-empty subset has no minimal element, start from any of its elements, choose a smaller one in the subset, then a smaller one again, and so on for ever; the result is an infinite descending chain. (Making infinitely many choices, each depending on the one before, uses a weak form of the axiom of choice, called dependent choice.)

The order $\le$ on $\mathbb{N}$ is well-founded. On $\mathbb{Z}$ it is not, because of $0 > -1 > -2 > \dots$, and on the non-negative rationals it fails as well, because of $1 > \tfrac12 > \tfrac14 > \dots$. So a lower bound alone is not enough.

Well-founded orders are the standard tool to prove that a process stops: attach to each state an element of a well-founded order, and check that every step makes it strictly smaller. A useful order on pairs of natural numbers is the **lexicographic** one, in which $(a, b) \prec (a', b')$ if $a < a'$, or $a = a'$ and $b < b'$. It is well-founded: in a non-empty set of pairs, take the smallest first entry that occurs and, among the pairs that have it, the smallest second entry. The result is the least pair of the set.

**Example.** A game starts from a pair of natural numbers. A move either lowers the second number by 1, or lowers the first by 1 and replaces the second by any natural number, however large. From $(1, 0)$ one can go to $(0, 1000)$ and then make 1000 more moves, and nothing in the pair $(1, 0)$ limits the length of the game. Yet every game ends, because every move goes down in the lexicographic order.

## Common mistakes

**Assuming comparability.** In a partial order, "not $a \preceq b$" does not mean $b \prec a$. The two elements may be incomparable, like 4 and 6 above.

**Dropping reflexivity as if it were free.** Symmetry and transitivity give $a \sim b$, $b \sim a$, and so $a \sim a$, but only if $a$ is related to some $b$. The empty relation on a non-empty set is symmetric and transitive, and not reflexive.

**Calling a preorder an order.** "Is no longer than" on words is reflexive and transitive but not antisymmetric: "cat" and "dog" have equal length and are different. Such a relation is a preorder, and it becomes a partial order once words of equal length are identified as one class.

## Where this leads

Remainder classes become a number system in modular arithmetic. Connected components of a graph are the classes of the relation "there is a path between them". The property that every non-empty subset of $\mathbb{N}$ has a least element is another face of [mathematical induction](mathematical-induction.md), and termination arguments by well-founded orders return in the page on loop invariants.
