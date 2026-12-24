---
id: discrete-mathematics/logic-and-proof/cardinality-and-countability
title: Cardinality and countability
summary: Comparing infinite sets by bijections, and Cantor's diagonal argument that the reals are uncountable.
prerequisites: [discrete-mathematics/logic-and-proof/sets-relations-and-functions, discrete-mathematics/logic-and-proof/methods-of-proof]
tags: [set-theory, infinity, discrete-mathematics]
aliases: [cardinalità, insiemi numerabili, argomento diagonale di Cantor]
references:
  - title: "Open Logic Text: non-enumerable sets"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/sets-functions-relations/size-of-sets/non-enumerability.tex
    license: CC-BY-4.0
    note: Checked the diagonal argument for infinite binary sequences and for sets of numbers.
  - title: "Open Logic Text: sets of different sizes, and Cantor's theorem"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/sets-functions-relations/size-of-sets/comparing-size.tex
    license: CC-BY-4.0
    note: Checked the comparison of sizes by injections and the proof that a power set is larger than its set.
  - title: "Open Logic Text: Schröder-Bernstein"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/sets-functions-relations/size-of-sets/schroder-bernstein.tex
    license: CC-BY-4.0
    note: Checked the statement of the theorem, which this page uses without proof.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

You can tell that a theatre has as many people as seats without counting either: it is enough that every seat is taken by exactly one person and nobody is standing. This pairing makes sense for infinite collections too, where counting never ends. Applied to them, it gives two surprises. Some sets that look much larger than the natural numbers are no larger at all, and yet some sets really are larger, so that there is more than one size of infinity.

## Comparing sizes with functions

Two sets $A$ and $B$ have the same **cardinality**, written $|A| = |B|$, if there is a bijection $A \to B$. We write $|A| \le |B|$ if there is an injection $A \to B$, and $|A| < |B|$ if $|A| \le |B|$ but $|A| \ne |B|$. For finite sets this agrees with counting elements. The definitions rest only on the vocabulary of [sets, relations and functions](sets-relations-and-functions.md).

Having the same cardinality behaves like an equality: the identity is a bijection, the inverse of a bijection is one, and so is the composition of two. The symbol $\le$ is justified by the **Schröder-Bernstein theorem**: if $|A| \le |B|$ and $|B| \le |A|$, then $|A| = |B|$. Its proof turns two injections, one in each direction, into one bijection. We use the result here without proving it.

An infinite set can have the same cardinality as a proper part of itself. The map $n \mapsto 2n$ is a bijection from $\mathbb{N} = \{0, 1, 2, \dots\}$ to the even natural numbers, although the odd ones are left out. No finite set can do this, since a proper subset of a finite set has fewer elements.

## Countable sets

A set is **countably infinite** if it has the cardinality of $\mathbb{N}$, and **countable** if it is finite or countably infinite. A bijection $f : \mathbb{N} \to A$ is a list $f(0), f(1), f(2), \dots$ in which every element of $A$ appears exactly once, at some finite position. That is the picture to keep: countable means listable.

**The integers.** The list $0, 1, -1, 2, -2, 3, -3, \dots$ contains every integer exactly once: $k > 0$ is at position $2k - 1$ and $-k$ at position $2k$, counting from 0. So $\mathbb{Z}$ is countable. The list $0, 1, 2, \dots, -1, -2, \dots$ is not acceptable, because $-1$ would come after infinitely many others, at no finite position.

**Pairs of natural numbers.** Arrange $\mathbb{N} \times \mathbb{N}$ in a grid and go through it one diagonal at a time, as in panel (a) of the figure. The diagonal with $a + b = s$ has $s + 1$ pairs, so each is finished before the next begins, and every pair is reached. Before diagonal $s$ there are $1 + 2 + \dots + s = s(s+1)/2$ pairs, so the position of $(a, b)$ is

$$
\pi(a, b) = \frac{(a+b)(a+b+1)}{2} + b .
$$

For example $\pi(1, 2) = \frac{3 \cdot 4}{2} + 2 = 8$. This $\pi$ is a bijection $\mathbb{N} \times \mathbb{N} \to \mathbb{N}$.

![(a) The pairs (a, b) numbered along successive diagonals, so that each cell holds its position in the list; the pair (1, 2) holds 8. (b) The first six decimals of six real numbers; the shaded diagonal reads 3, 1, 1, 2, 5, 3, and changing each digit gives 0.555545..., which differs from row k in decimal k.](../../../figures/discrete-mathematics/logic-and-proof/pairing-and-diagonal.svg)

**The rationals.** One more fact makes the next step easy: every subset of $\mathbb{N}$ is countable. If it is infinite, list its least element, then the least of those remaining, and so on; an element $m$ has at most $m$ smaller ones, so it is reached after finitely many steps. It follows that $A$ is countable as soon as there is an injection $A \to \mathbb{N}$. Now write each rational in lowest terms $p/q$ with $q > 0$ and send it to the pair $(p, q)$. This is an injection into $\mathbb{Z} \times \mathbb{N}$, and $\mathbb{Z} \times \mathbb{N}$ has the cardinality of $\mathbb{N} \times \mathbb{N}$ and hence of $\mathbb{N}$. So $\mathbb{Q}$ is countable, even though between any two rationals there are infinitely many others.

**Texts and programs.** The finite strings over a finite alphabet are countable: list the empty string, then all strings of length 1 in alphabetical order, then all of length 2, and so on. Each length contributes finitely many strings. In particular the programs of any programming language are countable.

## The diagonal argument

**Theorem (Cantor).** The set $\mathbb{R}$ of real numbers is not countable.

*Proof.* We show that no list $x_1, x_2, x_3, \dots$ of real numbers contains all of them. Write each $x_k$ in decimal notation, and let $d_k$ be the $k$-th digit after the decimal point of $x_k$. If a number has two decimal expansions, as in $0.5000\ldots = 0.4999\ldots$, choose one. Define a new number $y = 0.y_1 y_2 y_3 \dots$ by

$$
y_k = \begin{cases} 5 & \text{if } d_k \ne 5, \\ 4 & \text{if } d_k = 5. \end{cases}
$$

The digits of $y$ are all 4 or 5. Two different expansions denote the same number only when one ends in repeated 0 and the other in repeated 9, so $y$ has a single expansion. If $y$ were equal to some $x_k$, their expansions would coincide, including the $k$-th decimal. But $y_k \ne d_k$ by construction. So $y$ is a real number missing from the list. $\square$

**Example.** Panel (b) of the figure takes a list that begins with

$$
\tfrac13,\quad \sqrt2 - 1,\quad \pi - 3,\quad e - 2,\quad \tfrac17,\quad \varphi - 1,
$$

where $\varphi = (1+\sqrt5)/2$. Their decimals start with 333333, 414213, 141592, 718281, 142857 and 618033. The diagonal digits are 3, 1, 1, 2, 5, 3, so $y = 0.555545\ldots$ It differs from $\tfrac13$ in the first decimal, from $\sqrt2 - 1$ in the second, and so on down the list.

Adding $y$ to the front of the list does not repair it, since the same construction applied to the new list yields another missing number. The argument defeats every list, not a particular one.

A set that is not countable is **uncountable**. What happens if we run the same argument on a list of all rationals? It still produces a number $y$ that is not on the list. There is no contradiction: the conclusion is that $y$ is irrational.

The number $y$ always lies in the interval $(0, 1)$, so the proof shows that this interval alone is uncountable. In fact it has as many points as the whole line. The function $f(x) = \frac{1}{1-x} - \frac1x$ is continuous and strictly increasing on $(0, 1)$, because both $\frac{1}{1-x}$ and $-\frac1x$ increase, and it goes from $-\infty$ to $+\infty$, so it is a bijection $(0,1) \to \mathbb{R}$. Length and cardinality are different notions of size.

## No largest size

**Theorem (Cantor).** For every set $A$, $|A| < |\mathcal{P}(A)|$.

*Proof.* The map $a \mapsto \{a\}$ is an injection $A \to \mathcal{P}(A)$. We show that no function $g : A \to \mathcal{P}(A)$ is surjective, so none is bijective. Consider

$$
D = \{a \in A : a \notin g(a)\} .
$$

If $D = g(d)$ for some $d \in A$, then $d \in D$ holds exactly when $d \notin g(d)$, that is, exactly when $d \notin D$. This is a contradiction, so $D$ is not a value of $g$. $\square$

This is the diagonal argument again, with the question "does $a$ belong to $g(a)$?" in place of the $k$-th digit. For finite sets it reduces to $n < 2^n$. Starting from $\mathbb{N}$ it gives an endless chain $|\mathbb{N}| < |\mathcal{P}(\mathbb{N})| < |\mathcal{P}(\mathcal{P}(\mathbb{N}))| < \dots$

**A consequence for computing.** A subset $S \subseteq \mathbb{N}$ is the same as a yes or no question about natural numbers: does $n$ belong to $S$? There are uncountably many such questions, and only countably many programs. Each program answers at most one question, so there are questions that no program answers correctly for all inputs. The counting proves that they exist without naming one.

## Common mistakes

**Inferring uncountable from "infinite in both directions" or "dense".** $\mathbb{Z}$ and $\mathbb{Q}$ are both countable.

**Concluding from one failed list.** A set is uncountable when every attempted list fails. That the order $0, 1, 2, \dots, -1, -2, \dots$ fails for $\mathbb{Z}$ proves nothing.

**Applying the diagonal argument to $\mathbb{N}$.** Natural numbers have finitely many digits. The construction would yield an infinite string of non-zero digits, which is not a natural number, so there is no contradiction.

**Forgetting double expansions.** If the rule changed digits to 0 or 9, $y$ might be another way of writing a number already listed. Using 4 and 5 avoids this.

## Where this leads

Is there a set whose size lies strictly between $|\mathbb{N}|$ and $|\mathbb{R}|$? The claim that there is none is the continuum hypothesis, and the usual axioms of set theory, if they are consistent, can neither prove nor refute it. In computer science the diagonal argument matters most as a technique: applied to a list of all programs, it exhibits a specific problem that no algorithm solves, the halting problem, treated in a later page. The method of contradiction used throughout is described in [methods of proof](methods-of-proof.md).
