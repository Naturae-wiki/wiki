---
id: discrete-mathematics/combinatorics/recurrence-relations
title: Recurrence relations
summary: Sequences defined from their earlier terms, and how to solve linear recurrences with constant coefficients.
prerequisites: [discrete-mathematics/logic-and-proof/mathematical-induction]
tags: [combinatorics, recurrences, sequences]
aliases: [relazioni di ricorrenza, equazioni alle ricorrenze, equazioni alle differenze]
references:
  - title: "Linear recurrence with constant coefficients"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Linear_recurrence_with_constant_coefficients
    license: CC-BY-SA-4.0
    note: Checked the characteristic polynomial, the extra powers for repeated roots, and the constant solution of the inhomogeneous case.
  - title: "Fibonacci Numbers"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/algebra/fibonacci-numbers.md
    license: CC-BY-SA-4.0
    note: Checked the closed form of the Fibonacci numbers and the rounding remark.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

It is often easier to say how a quantity grows from one size to the next than to give its value directly. A recurrence relation records exactly that: it expresses a term of a sequence through earlier terms. Together with enough starting values it determines the whole sequence, and it can always be used to compute terms one after another. Solving a recurrence means finding a closed form, a formula for the $n$-th term that does not mention the earlier ones. This page shows how to set up a recurrence and how to solve an important family of them completely.

## Definition and initial values

A recurrence of order $k$ gives $a_n$ as a function of $a_{n-1}, \dots, a_{n-k}$, and possibly of $n$, for all $n \ge k$. The terms $a_0, \dots, a_{k-1}$ are not covered by the rule and must be given as initial values. By [induction](../logic-and-proof/mathematical-induction.md), the initial values and the rule determine every term: if all terms before $a_n$ are known, so is $a_n$.

The same rule with other initial values gives another sequence. The rule $a_n = a_{n-1} + a_{n-2}$ produces the Fibonacci numbers $0, 1, 1, 2, 3, 5, 8, \dots$ from $0, 1$ and the Lucas numbers $2, 1, 3, 4, 7, 11, \dots$ from $2, 1$.

## Setting up a recurrence

Count the ways $a_n$ to cover a board with 2 rows and $n$ columns using $1 \times 2$ dominoes, in either direction, and $2 \times 2$ squares. Look at the piece that covers the upper cell of the last column. If it is an upright domino, it fills the column, and the rest is a board with $n-1$ columns. If it is a flat domino, the cell below it must be covered by another flat domino, which leaves $n-2$ columns. If it is a square, $n-2$ columns are left as well. These cases do not overlap and cover everything, so for $n \ge 2$

$$
a_n = a_{n-1} + 2a_{n-2}, \qquad a_0 = 1, \quad a_1 = 1 .
$$

The empty board counts as one tiling, the one with no pieces. The next terms are $a_2 = 1 + 2 = 3$, $a_3 = 3 + 2 = 5$, $a_4 = 5 + 6 = 11$ and $a_5 = 11 + 10 = 21$.

![The five tilings of a board with 2 rows and 3 columns, grouped by the shaded last piece. Three end with an upright domino after a tiling of 2 columns; one ends with two flat dominoes and one with a square, each after the single tiling of 1 column.](../../../figures/discrete-mathematics/combinatorics/tiling-recurrence.svg)

## Linear homogeneous recurrences

Consider, for constants $c_1, c_2$ with $c_2 \ne 0$,

$$
a_n = c_1 a_{n-1} + c_2 a_{n-2} \qquad (n \ge 2).
$$

It is linear and homogeneous: each term on the right is a constant times an earlier term, with nothing added. If two sequences satisfy the rule, so does any combination $\alpha u_n + \beta v_n$, as substitution shows.

Try a geometric sequence $a_n = r^n$ with $r \ne 0$. Dividing $r^n = c_1 r^{n-1} + c_2 r^{n-2}$ by $r^{n-2}$ gives the characteristic equation

$$
r^2 = c_1 r + c_2 .
$$

**Distinct roots.** If it has two different roots $r_1, r_2$, every solution of the recurrence has the form

$$
a_n = \alpha r_1^n + \beta r_2^n .
$$

All such sequences are solutions, by linearity. To see that there are no others, take any solution and choose $\alpha, \beta$ to match its first two terms: $\alpha + \beta = a_0$ and $\alpha r_1 + \beta r_2 = a_1$. This is possible because $r_1 \ne r_2$; explicitly $\alpha = (a_1 - a_0 r_2)/(r_1 - r_2)$ and $\beta = a_0 - \alpha$. Two solutions with the same first two terms are equal by induction. The roots may be complex even when the sequence is real, and the formula still holds.

**Double root.** If $r$ is the only root, the powers of $r$ supply just one free constant. A second solution is $n r^n$, and the general solution is $(\alpha + \beta n) r^n$. To check it, note that a double root means $c_1 = 2r$ and $c_2 = -r^2$, so

$$
c_1 (n-1) r^{n-1} + c_2 (n-2) r^{n-2} = \bigl(2(n-1) - (n-2)\bigr) r^n = n r^n .
$$

The initial values fix $\alpha = a_0$ and $\beta = a_1/r - a_0$. For instance $a_n = 4a_{n-1} - 4a_{n-2}$ with $a_0 = 1$, $a_1 = 4$ has the double root 2 and the solution $(1+n)2^n$: $1, 4, 12, 32, \dots$

For order $k$ the method is the same, with an equation of degree $k$; a root of multiplicity $m$ contributes $r^n, n r^n, \dots, n^{m-1} r^n$.

## Worked example: the tilings

For $a_n = a_{n-1} + 2a_{n-2}$ the characteristic equation is $r^2 - r - 2 = (r-2)(r+1) = 0$, with roots $2$ and $-1$. So $a_n = \alpha 2^n + \beta (-1)^n$. The initial values give $\alpha + \beta = 1$ and $2\alpha - \beta = 1$, hence $\alpha = \tfrac23$, $\beta = \tfrac13$ and

$$
a_n = \frac{2^{n+1} + (-1)^n}{3} .
$$

Check against the values computed step by step: $a_3 = (16-1)/3 = 5$, $a_4 = (32+1)/3 = 11$ and $a_5 = (64-1)/3 = 21$. Induction confirms the formula for every $n$: it holds for $n = 0$ and $n = 1$, and if it holds for the two terms before $a_n$, then

$$
a_{n-1} + 2a_{n-2} = \frac{2^n + 2 \cdot 2^{n-1} + (-1)^{n-1} + 2(-1)^{n-2}}{3} = \frac{2^{n+1} + (-1)^n}{3} .
$$

The division by 3 always leaves an integer, as it must for a number of tilings. For large $n$ the root of largest absolute value dominates, provided there is just one such root and its coefficient is not zero, so here the ratio $a_{n+1}/a_n$ tends to 2; already $21/11 \approx 1.91$.

For the Fibonacci numbers the equation $r^2 = r + 1$ has roots $\varphi = (1+\sqrt5)/2 \approx 1.618$ and $\psi = (1-\sqrt5)/2 \approx -0.618$, and the initial values $0, 1$ give $F_n = (\varphi^n - \psi^n)/\sqrt5$. The second part is always smaller than $\tfrac12$ in absolute value, so $F_n$ is the integer nearest to $\varphi^n/\sqrt5$. For $n = 10$ the quotient is about $55.004$ and $F_{10} = 55$.

## An added term

The Tower of Hanoi puzzle asks to move $n$ discs from one peg to another using a third, one disc at a time and never a larger disc on a smaller one. To free the largest disc, the $n-1$ others must first be moved to the spare peg, and afterwards moved again on top of it. The minimum number of moves satisfies

$$
h_n = 2h_{n-1} + 1, \qquad h_0 = 0 .
$$

The added 1 makes the recurrence inhomogeneous. The difference of two solutions satisfies the homogeneous rule, so the general solution is one particular solution plus the general homogeneous one. Look for a constant solution: $c = 2c + 1$ gives $c = -1$. Then $h_n = \alpha 2^n - 1$, and $h_0 = 0$ forces $\alpha = 1$, so $h_n = 2^n - 1$. The first values $0, 1, 3, 7, 15$ agree with the rule. For $a_n = c_1 a_{n-1} + d$ a constant solution exists when $c_1 \ne 1$; when $c_1 = 1$ the sequence is arithmetic, $a_n = a_0 + dn$.

## Common mistakes

The number of initial values must match the order. With only $a_0 = 1$, the tiling recurrence does not determine $a_1$, and the closed form keeps a free constant. In the inhomogeneous case, the constants are fitted after adding the particular solution, not before: fitting $\alpha 2^n$ alone to $h_0 = 0$ would give $\alpha = 0$ and the wrong sequence $-1, -1, -1, \dots$

The characteristic equation applies when the coefficients do not depend on $n$ and the terms appear linearly. It says nothing about $a_n = n\,a_{n-1}$, whose solution with $a_0 = 1$ is $n!$, or about $a_n = a_{n-1}^2$. Any guessed closed form, however obtained, should be verified by induction or at least against several computed terms.

## Where this leads

Recursive algorithms have running times described by recurrences such as $T(n) = 2T(n/2) + n$. Their argument shrinks by a factor and not by a constant, so they need a different tool, the master theorem. Counting with generating functions treats the whole sequence as one power series and handles recurrences beyond the constant coefficient case, while dynamic programming turns a recurrence directly into an efficient table computation.
