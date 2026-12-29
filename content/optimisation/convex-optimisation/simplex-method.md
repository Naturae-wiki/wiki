---
id: optimisation/convex-optimisation/simplex-method
title: "Simplex method"
summary: "Solving a linear program by walking along the edges of its feasible region, with tableau, degeneracy and worst case."
prerequisites: [algorithms-and-data-structures/design-techniques/linear-programming, algebra/linear-algebra/systems-of-linear-equations]
tags: [optimisation, linear-programming, algorithms]
aliases: [metodo del simplesso, algoritmo del simplesso, simplex algorithm]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Simplex algorithm"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Simplex_algorithm"
    license: "CC-BY-SA-4.0"
    note: "Checked tableau, pivot, ratio test, optimality and unboundedness tests, phase one, degeneracy, cycling, Bland's rule, Klee-Minty worst case, smoothed analysis."
---

A linear program that has an optimal solution, with non-negative variables, has one at a corner of its feasible region. The simplex method turns this fact into a procedure. Stand at a corner, look along the edges that leave it, and follow one along which the objective improves until another constraint stops you. You are at a new corner; repeat. When no edge improves the objective, the corner is optimal. The surprise is that all of this geometry can be carried out by the row operations used to solve linear systems. This page explains the bookkeeping, proves that it stops when no step has length zero, and shows what can go wrong otherwise.

## From corners to a tableau

We take the [linear program](../../algorithms-and-data-structures/design-techniques/linear-programming.md) in the form

$$
\text{maximise } c^T x \quad\text{subject to}\quad Ax \le b,\quad x \ge 0,
$$

with $A$ a real $m\times n$ matrix, $c \in \mathbb{R}^n$ and, for now, $b \ge 0$. Adding one slack variable per row, $x_{n+i} = b_i - \sum_j a_{ij}x_j \ge 0$, gives $m$ equations in $n+m$ non-negative variables. Write $z$ for the objective and add the equation $z - c^T x = 0$.

Choose $m$ variables, called **basic**, such that the $m$ equations can be solved for them. The other $n$ are **nonbasic**. If $B$ is the set of basic indices and $N$ the set of the others, solving gives

$$
x_i + \sum_{j\in N} \bar a_{ij}x_j = \bar b_i \quad (i \in B), \qquad z + \sum_{j\in N}\bar z_j x_j = \bar v .
$$

The table of these coefficients is the **tableau**. Setting the nonbasic variables to zero gives the **basic solution** $x_i = \bar b_i$, $z = \bar v$. It is feasible exactly when every $\bar b_i \ge 0$, and the feasible basic solutions are the corners of the region: at such a point $n$ of the constraints hold with equality, and they determine it. With $b \ge 0$ we may start from the slack variables as basis, that is, from the origin.

Passing from one tableau to another uses row operations on a [linear system](../../algebra/linear-algebra/systems-of-linear-equations.md). They do not change its solutions, so every tableau describes the same problem.

## One pivot step

Given a tableau with all $\bar b_i \ge 0$, do the following.

1. **Optimality test.** If every $\bar z_j \ge 0$, stop: the present corner is optimal. Every feasible point satisfies $z = \bar v - \sum_{j \in N} \bar z_j x_j \le \bar v$, and the corner attains $\bar v$.
2. **Entering variable.** Otherwise choose $q \in N$ with $\bar z_q < 0$. Increasing $x_q$ from zero to $\theta$, with the other nonbasic variables kept at zero, changes $z$ to $\bar v + |\bar z_q|\theta$ and each basic variable to $x_i = \bar b_i - \bar a_{iq}\theta$.
3. **Unboundedness test.** If $\bar a_{iq} \le 0$ for all $i \in B$, no basic variable ever becomes negative. The objective grows without limit along this ray, and the program is unbounded.
4. **Ratio test.** Otherwise the largest admissible step is

$$
\theta = \min\left\{ \frac{\bar b_i}{\bar a_{iq}} : i \in B,\ \bar a_{iq} > 0 \right\}.
$$

Let $p$ be an index that attains the minimum. Then $x_p$ becomes zero and leaves the basis, while $x_q$ enters it. Divide row $p$ by $\bar a_{pq}$ and subtract multiples of it from the other rows, including the $z$ row, to clear column $q$. The new right-hand sides are $\theta$ in the pivot row and $\bar b_i - \bar a_{iq}\theta \ge 0$ elsewhere, so the new corner is feasible.

A common choice in step 2, Dantzig's rule, takes the most negative $\bar z_j$.

> **Theorem.** Suppose $b \ge 0$ and every tableau met has $\bar b_i > 0$ for all $i \in B$. Then the method stops after finitely many steps, with an optimal corner or a proof that the program is unbounded.

*Proof.* Under the hypothesis $\theta > 0$ at each step, so $z$ strictly increases, by $|\bar z_q|\theta$. The value $\bar v$ is determined by the basis: the basis fixes the basic solution, which fixes $z$. Hence no basis can appear twice. There are at most $\binom{n+m}{m}$ bases, so the process ends, and it can end only at step 1 or step 3. $\blacksquare$

## A worked example

Maximise $3x_1 + 2x_2$ subject to $x_1 + x_2 \le 4$, $x_1 + 2x_2 \le 6$, $x_1 \le 3$ and $x_1, x_2 \ge 0$. The slacks are $x_3, x_4, x_5$.

| basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | value |
|---|---|---|---|---|---|---|
| $x_3$ | 1 | 1 | 1 | 0 | 0 | 4 |
| $x_4$ | 1 | 2 | 0 | 1 | 0 | 6 |
| $x_5$ | 1 | 0 | 0 | 0 | 1 | 3 |
| $z$ | $-3$ | $-2$ | 0 | 0 | 0 | 0 |

The most negative entry is $-3$, so $x_1$ enters. The ratios are $4$, $6$ and $3$, so $x_5$ leaves. Subtract the third row from the first two, and add three times it to the last:

| basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | value |
|---|---|---|---|---|---|---|
| $x_3$ | 0 | 1 | 1 | 0 | $-1$ | 1 |
| $x_4$ | 0 | 2 | 0 | 1 | $-1$ | 3 |
| $x_1$ | 1 | 0 | 0 | 0 | 1 | 3 |
| $z$ | 0 | $-2$ | 0 | 0 | 3 | 9 |

Now $x_2$ enters. The ratios are $1$ and $\tfrac32$, while the third row has a zero and sets no limit. So $x_3$ leaves:

| basis | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | value |
|---|---|---|---|---|---|---|
| $x_2$ | 0 | 1 | 1 | 0 | $-1$ | 1 |
| $x_4$ | 0 | 0 | $-2$ | 1 | 1 | 1 |
| $x_1$ | 1 | 0 | 0 | 0 | 1 | 3 |
| $z$ | 0 | 0 | 2 | 0 | 1 | 11 |

No negative entry remains in the last row. The optimum is $x_1 = 3$, $x_2 = 1$ with value $11$.

*Check.* The entries $2, 0, 1$ under the slacks are multipliers of the three constraints. Indeed $2(x_1+x_2) + 1\cdot x_1 = 3x_1 + 2x_2$, and the right-hand sides give $2\cdot4 + 1\cdot3 = 11$. So no feasible point can exceed $11$. This is the certificate supplied by [duality](duality-in-optimisation.md).

## Starting when the origin is not feasible

If some $b_i < 0$, the slack basis is not feasible. **Phase one** solves an auxiliary problem. Write the constraints as equations with non-negative right-hand sides, changing signs where needed, and add a non-negative artificial variable to each. The artificial variables form a feasible starting basis. Now minimise their sum with the same method.

If the minimum is positive, the original constraints cannot all hold, and the program is infeasible. If it is zero, all artificial variables vanish and we have a feasible corner of the original problem. An artificial variable that is still basic, at value zero, is exchanged for an original one, or its row is redundant and is dropped. Phase two then starts from that corner with the true objective.

## Degeneracy and cycling

A corner is **degenerate** if some basic variable is zero there. The ratio test may then give $\theta = 0$: the basis changes, the point does not, and the proof above fails. Usually the method moves on after a few such steps, but it may also return to an earlier basis and repeat for ever. Here is an instance:

$$
\begin{aligned}
\text{maximise}\quad & 10x_1 - 57x_2 - 9x_3 - 24x_4\\
\text{subject to}\quad & \tfrac12x_1 - \tfrac{11}{2}x_2 - \tfrac52x_3 + 9x_4 \le 0,\\
& \tfrac12x_1 - \tfrac32x_2 - \tfrac12x_3 + x_4 \le 0,\\
& x_1 \le 1, \qquad x_1,\dots,x_4 \ge 0.
\end{aligned}
$$

Use Dantzig's rule and break ties in the ratio test by the smallest index. In exact arithmetic, six pivots of length zero bring back the initial basis, with $z = 0$ throughout. **Bland's rule** avoids this: among the candidates to enter, and among those tied to leave, always take the smallest index. It is a theorem, which we do not prove here, that with this rule no basis repeats. On the example it reaches the optimum $z = 1$, at $x_1 = x_3 = 1$, $x_2 = x_4 = 0$, after seven pivots.

## The worst case

Finite does not mean fast. Klee and Minty found programs on which the walk visits every corner of a deformed cube. One version in $n$ variables is

$$
\text{maximise } \sum_{j=1}^n 2^{n-j}x_j \quad\text{subject to}\quad 2\sum_{j<i}2^{i-j}x_j + x_i \le 5^i \ \ (i = 1,\dots,n), \quad x \ge 0 .
$$

Running Dantzig's rule on it in exact arithmetic for $n = 1,\dots,8$ gives $1, 3, 7, 15, 31, 63, 127, 255$ pivots, that is $2^n - 1$ each time. For $n = 3$ the constraints are $x_1 \le 5$, $4x_1 + x_2 \le 25$ and $8x_1 + 4x_2 + x_3 \le 125$. The change of variables

$$
u_1 = \frac{x_1}{5},\qquad u_2 = \frac{2x_1 + x_2}{25},\qquad u_3 = \frac{4x_1 + 2x_2 + x_3}{125}
$$

turns the region into $0 \le u_1 \le 1$, $0.4u_1 \le u_2 \le 1 - 0.4u_1$, $0.4u_2 \le u_3 \le 1 - 0.4u_2$, and the objective into $125u_3$: a cube with tilted faces, climbed as slowly as possible.

![The Klee-Minty region for three variables, in the coordinates u. The red path is the route of Dantzig's rule: it starts at corner 0, goes through all eight corners with the height always increasing, and ends at the optimum, corner 7, which is joined to corner 0 by a single edge.](../../../figures/optimisation/convex-optimisation/klee-minty-path.svg)

The figure also shows that the trouble lies in the rule and not in the shape: entering $x_3$ first would finish in one step. On practical problems the method is usually quick. Smoothed analysis gives one explanation: after small random perturbations of the data, the expected running time of a version of the method is polynomial.

## Common mistakes and where it leads

- Including rows with a zero or negative entry in the ratio test. Such rows do not limit the step.
- Choosing the row with the largest ratio. In the second tableau above, pivoting on the ratio $\tfrac32$ would make $x_3 = -\tfrac12$.
- Reading an entry of the $z$ row with the wrong sign. In this layout a negative entry means that improvement is possible.
- Taking a step of length zero as a sign of optimality. The test is on the $z$ row, not on progress.

A different strategy, which avoids the corners altogether, is that of [interior-point methods](interior-point-methods.md). When the unknowns must be whole numbers, the simplex method becomes a subroutine of [integer programming](integer-programming.md).
