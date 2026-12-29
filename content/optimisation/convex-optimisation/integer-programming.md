---
id: optimisation/convex-optimisation/integer-programming
title: "Integer programming"
summary: "Linear programs with whole-number unknowns, their relaxation, cutting planes and branch and bound."
prerequisites: [optimisation/convex-optimisation/simplex-method, algorithms-and-data-structures/design-techniques/backtracking-and-branch-and-bound]
tags: [integer-programming, cutting-planes, branch-and-bound]
aliases: ["programmazione lineare intera", "piani di taglio", "tagli di Gomory"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Integer programming"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Integer_programming"
    license: "CC-BY-SA-4.0"
    note: "Checked the relaxation and the failure of rounding, NP-hardness, total unimodularity, cutting planes, branch and bound, and the case of a fixed number of variables"
---

A plan that says "buy 1.5 lorries" is of no use. When the unknowns count objects, or answer yes or no, the solution must consist of whole numbers, and the smooth theory of linear programming no longer applies directly. The points allowed are now isolated dots inside a polygon, and the best dot need not be near the best corner. The way forward is to solve the easier problem with fractions first. Its value is a limit that no whole-number plan can beat, and this limit can be sharpened in two ways: by splitting the problem into cases, or by cutting away parts of the polygon that contain no dots.

## The problem and its relaxation

Let $A$ be an $m\times n$ matrix, $b\in\mathbb R^m$ and $c\in\mathbb R^n$. The *integer linear program* is
$$
\text{maximise } c\cdot x\quad\text{subject to}\quad Ax\le b,\quad x\ge0,\quad x\in\mathbb Z^n .
$$
Its *relaxation* is the [linear program](../../algorithms-and-data-structures/design-techniques/linear-programming.md) with the condition $x\in\mathbb Z^n$ removed. If only some unknowns must be integers, the program is called *mixed*. A yes-or-no decision is an integer unknown with $0\le x_i\le1$.

Let $z_I$ and $z_R$ be the optimal values of the integer program and the relaxation, when both exist. Two facts follow at once from the definitions.

1. $z_I\le z_R$, because every point allowed in the integer program is allowed in the relaxation.
2. If an optimal point of the relaxation has integer coordinates, it is optimal for the integer program. It is allowed there, and its value $z_R$ is an upper bound by the first fact.

If $c$ has integer entries, then $z_I$ is an integer, so the first fact improves to $z_I\le\lfloor z_R\rfloor$.

## An example where rounding fails

Consider
$$
\text{maximise } 5x+4y\quad\text{subject to}\quad 6x+4y\le24,\quad x+2y\le6,\quad x,y\ge0\text{ integers}.
$$
The [simplex method](simplex-method.md) solves the relaxation: the optimum is the corner $(3,\tfrac32)$, where both constraints are equalities, with value $15+6=21$. The corners $(4,0)$, $(0,3)$ and $(0,0)$ give $20$, $12$ and $0$.

Now round $y$. Rounding up gives $(3,2)$, which breaks the first constraint, since $18+8=26$. Rounding down gives $(3,1)$, which is allowed and has value $19$. But $(4,0)$ has value $20$. Checking all thirteen integer points of the region confirms that $20$ is the maximum, attained only there. The best integer point is not a rounding of the best fractional one.

![The region of the example with its integer points. The relaxation is best at the corner (3, 1.5) and the integer program at (4, 0). The dashed line is the cut found below; the shaded triangle that it removes contains no integer point.](../../../figures/optimisation/convex-optimisation/integer-points-and-cut.svg)

## Branch and bound

[Branch and bound](../../algorithms-and-data-structures/design-techniques/backtracking-and-branch-and-bound.md) uses the relaxation as its bound. If the relaxed optimum has a fractional coordinate $x_i=\beta$, each integer point satisfies either $x_i\le\lfloor\beta\rfloor$ or $x_i\ge\lfloor\beta\rfloor+1$. Adding each condition in turn creates two smaller programs. No integer point is lost, and the fractional optimum is excluded from both. A subproblem is closed when its relaxation has no solution, when its relaxed optimum is an integer point, or when its bound does not exceed the best integer value already found.

For the example, the value $y=\tfrac32$ gives two branches.

- **$y\ge2$.** The relaxed optimum is $(2,2)$, an integer point with value $18$. This branch is closed, and $18$ is the best value so far.
- **$y\le1$.** The relaxed optimum is $(\tfrac{10}3,1)$ with value $\tfrac{62}3\approx20.67$, so an integer point here has value at most $20$. That exceeds $18$, so we split on $x$.
  - **$x\le3$.** The optimum is $(3,1)$ with value $19$. Closed.
  - **$x\ge4$.** The optimum is $(4,0)$ with value $20$. Closed.

All branches are closed and the answer is $20$ at $(4,0)$. The tree is also a proof of optimality, which a list of good guesses would not be.

If the region of the relaxation is bounded, the method stops: each unknown has finitely many possible integer values, and every split narrows the range of one of them. Without boundedness it may not. The equation $2x-2y=1$ with $x,y\ge0$ has no integer solution, since the left side would be even. Its relaxation, however, has solutions with $x$ as large as we like, so one of the branches always remains open.

## Cutting planes

A *cut* is a linear inequality satisfied by all integer points of the region but violated by the current fractional optimum. Gomory's cuts are read off from the final simplex tableau.

Suppose $A$ and $b$ have integer entries. Then the slack variables, such as $s_1=24-6x-4y$, are nonnegative integers at each integer point. At the optimum of the relaxation, a row of the tableau expresses a basic variable $x_i$ through the nonbasic variables $s_j$ (slacks or original unknowns), which vanish there:
$$
x_i+\sum_ja_js_j=\beta .
$$
Assume $\beta$ is not an integer. Write $\{a\}=a-\lfloor a\rfloor$ for the fractional part, which lies in $[0,1)$.

**Proposition.** Each integer point of the region satisfies $\sum_j\{a_j\}s_j\ge\{\beta\}$, and the relaxed optimum does not.

*Proof.* Since $s_j\ge0$ and $\lfloor a_j\rfloor\le a_j$, we have $x_i+\sum_j\lfloor a_j\rfloor s_j\le\beta$. At an integer point the left side is an integer, so it is at most $\lfloor\beta\rfloor$. Subtract this inequality from the equation of the row to get $\sum_j\{a_j\}s_j\ge\beta-\lfloor\beta\rfloor=\{\beta\}$. At the relaxed optimum every $s_j$ is $0$, while $\{\beta\}>0$, so the inequality fails. $\blacksquare$

In the example put $s_2=6-x-2y$. Solving for $y$ gives
$$
y-\tfrac18s_1+\tfrac34s_2=\tfrac32 .
$$
The fractional parts are $\{-\tfrac18\}=\tfrac78$, $\{\tfrac34\}=\tfrac34$ and $\{\tfrac32\}=\tfrac12$, so the cut is $\tfrac78s_1+\tfrac34s_2\ge\tfrac12$. Replacing $s_1$ and $s_2$ by their expressions,
$$
6x+5y\le25 .
$$
At $(3,\tfrac32)$ the left side is $25.5$, so that corner is removed. At $(4,0)$, $(3,1)$ and $(2,2)$ it is $24$, $23$ and $22$, so these points survive. The new relaxed optimum is $(\tfrac{10}3,1)$ with value $\tfrac{62}3$. One cut has lowered the bound from $21$ to $20.67$, and the rounded bound is now $20$, the true optimum. Further cuts would be needed to reach the integer point itself. In practice cuts and branching are combined, a scheme called *branch and cut*.

## When the relaxation is enough

A matrix is *totally unimodular* if every square submatrix has determinant $0$, $1$ or $-1$.

**Theorem.** If $A$ is totally unimodular, $b$ has integer entries, and the relaxation has an optimum, then it has an optimum with integer coordinates.

*Proof.* Because $x\ge0$, the region has corners, and an optimum is attained at one of them. A corner is the solution of $n$ linearly independent equations chosen among the rows of $Ax=b$ and $x=0$, say $Bx=d$ with $d$ an integer vector. Expanding $\det B$ along the rows that come from $x=0$ leaves, up to sign, a square submatrix of $A$ (or $1$ if there is none). Since $\det B\neq0$, we get $\det B=\pm1$. By Cramer's rule each coordinate of $x$ is an integer determinant divided by $\pm1$. $\blacksquare$

The incidence matrix of a bipartite graph has this property, a fact we quote without proof, so the largest [matching](../../discrete-mathematics/graph-theory/matchings-in-graphs.md) in such a graph can be found by linear programming alone. The hypothesis matters. For a triangle, let $x_1,x_2,x_3\in\{0,1\}$ say which edges are chosen, with at most one at each vertex:
$$
x_1+x_2\le1,\qquad x_2+x_3\le1,\qquad x_1+x_3\le1 .
$$
Adding the three constraints gives $x_1+x_2+x_3\le\tfrac32$, attained at $(\tfrac12,\tfrac12,\tfrac12)$, while the integer optimum is $1$. The determinant of this matrix is $2$ in absolute value.

## Common mistakes and where it leads

**Trusting rounding.** As shown, a rounded point may be forbidden, and an allowed one may not be the best.

**Expecting integer programs to be as easy as linear ones.** The general problem is NP-hard, so no polynomial-time method is known. If the number of unknowns is fixed, polynomial-time methods do exist.

**Applying Gomory's cut with fractional data.** If the entries of $A$ or $b$ are not integers, the slacks need not be integers at integer points, and the proof breaks down. Rational data should first be multiplied by a common denominator.

**Forgetting what the bound is worth.** Even when the search is stopped early, the best integer point found and the largest open bound enclose the true optimum. That guarantee is often sufficient. Bounds obtained in this way also support many [approximation algorithms](../../algorithms-and-data-structures/design-techniques/approximation-algorithms.md), and [duality](duality-in-optimisation.md) is another source of them.
