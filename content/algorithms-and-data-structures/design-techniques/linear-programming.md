---
id: algorithms-and-data-structures/design-techniques/linear-programming
title: Linear programming
summary: Optimising a linear objective under linear constraints, the geometry of its solutions, the simplex method and duality.
prerequisites: [algorithms-and-data-structures/foundations/algorithms, algebra/linear-algebra/linear-operators]
tags: [algorithms, optimisation, linear-algebra]
aliases: [programmazione lineare, metodo del simplesso, linear optimisation]
references:
  - title: "Linear programming"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Linear_programming
    license: CC-BY-SA-4.0
    note: Checked the standard form, weak and strong duality, complementary slackness, the worst case of the simplex method and the dates of the polynomial algorithms.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A workshop makes two products from limited supplies and wants the most profitable mix. A refinery blends, an airline assigns crews, a network routes traffic. In many such problems the quantity to optimise and all the limits are linear in the unknowns: doubling an activity doubles both what it earns and what it consumes. Linear programming is the study of these problems. The picture to keep in mind is a polygon, or its analogue in many dimensions, and a direction in which to go as far as possible. Because everything is flat, the farthest point can be sought among the corners. (*Programming* here has the old sense of planning, not of writing code.)

## The problem in standard form

Let $A$ be an $m \times n$ real matrix, $b \in \mathbb{R}^m$ and $c \in \mathbb{R}^n$. The linear program in standard form is

$$
\text{maximise } c^T x \quad \text{subject to} \quad A x \le b, \quad x \ge 0,
$$

where the unknown is $x \in \mathbb{R}^n$ and inequalities between vectors hold component by component. A point that satisfies all the constraints is **feasible**, and $c^T x$ is the **objective**.

Other linear problems reduce to this form. Minimising $c^T x$ is maximising $-c^T x$; a constraint $a^T x \ge \beta$ becomes $-a^T x \le -\beta$; an equality is a pair of opposite inequalities; and a variable that may be negative is written as a difference $x' - x''$ of two non-negative ones.

There are three possible outcomes. The program may be *infeasible*, as with $x \le 1$ and $x \ge 2$. It may be *unbounded*, as when maximising $x$ subject to $x \ge 0$ alone. Otherwise it has an optimal solution. That the maximum is then actually attained is a theorem, and it relies on the inequalities being non-strict: maximising $x$ subject to $x < 1$ has no solution.

**Running example.** Each unit of product X earns 4 and each unit of Y earns 5. X uses 1 hour of machine time and 3 kg of material, Y uses 2 hours and 2 kg, and there are 10 hours and 18 kg available:

$$
\text{maximise } 4x + 5y \quad\text{subject to}\quad x + 2y \le 10,\quad 3x + 2y \le 18,\quad x, y \ge 0 .
$$

## Why a vertex is enough

Each constraint cuts space along a flat boundary and keeps one side. The feasible region is the intersection of these half-spaces, so it is a convex polyhedron: with two points it contains the segment between them. A **vertex** is a feasible point at which $n$ constraints with linearly independent coefficient vectors hold with equality (are *tight*).

**Theorem.** If a linear program in standard form has an optimal solution, it has one at a vertex.

*Proof.* Among all optimal solutions pick one, $x$, whose tight constraints have coefficient vectors of the largest possible rank $r$. Suppose $r < n$. Then some $d \ne 0$ is orthogonal to all those coefficient vectors, and moving to $x \pm t d$ keeps the tight constraints tight. The others have some slack, so both points are feasible for small $t > 0$. If $c^T d$ were not zero, one of the two directions would improve the objective, contradicting optimality; so $c^T d = 0$ and the whole movement stays optimal. Now replace $d$ by $-d$ if necessary so that some component of $d$ is negative, and increase $t$. That component of $x + td$ eventually reaches zero, so at some first moment a new constraint becomes tight. Its coefficient vector is not orthogonal to $d$, hence it is independent of the previous ones, and we have an optimal solution of rank larger than $r$. This contradicts the choice of $x$. So $r = n$ and $x$ is a vertex. $\blacksquare$

The theorem does not say that every optimal solution is a vertex. If the level lines of the objective are parallel to an edge that contains an optimal vertex, all points of that edge are optimal.

Since a vertex is fixed by choosing $n$ of the $m + n$ constraints, there are at most $\binom{m+n}{n}$ of them, and the problem has become finite. For the example that is $\binom42 = 6$ choices:

```python
from fractions import Fraction
from itertools import combinations

# each constraint is (p, q, r), meaning p*x + q*y <= r
constraints = [(1, 2, 10), (3, 2, 18), (-1, 0, 0), (0, -1, 0)]
for (a, b, r), (c, d, s) in combinations(constraints, 2):
    det = a * d - b * c
    if det == 0:
        continue
    x, y = Fraction(r * d - b * s, det), Fraction(a * s - r * c, det)
    ok = all(p * x + q * y <= t for p, q, t in constraints)
    print(f"({x}, {y})", f"objective {4 * x + 5 * y}" if ok else "not feasible")
```

```output
(4, 3) objective 31
(0, 5) objective 25
(10, 0) not feasible
(0, 9) not feasible
(6, 0) objective 24
(0, 0) objective 0
```

The best mix is $x = 4$, $y = 3$, with profit 31.

![The feasible region of the example is the shaded quadrilateral. The dashed level lines of the objective move outwards as the profit grows, and the last one to touch the region does so at the vertex (4, 3). The thick red path is the route of the simplex method.](../../../figures/algorithms-and-data-structures/design-techniques/linear-programming-polygon.svg)

## The simplex method

Listing all vertices is hopeless when there are many: with $m = n = 50$ the bound $\binom{100}{50}$ is about $10^{29}$. The simplex method, developed by George Dantzig in 1947, walks from vertex to neighbouring vertex and never lets the objective decrease.

Introduce **slack variables**, the unused amounts of each resource, and solve for them:

$$
s_1 = 10 - x - 2y, \qquad s_2 = 18 - 3x - 2y, \qquad z = 4x + 5y .
$$

All four variables must be non-negative. The variables on the right are set to zero, so this description corresponds to the vertex $(0,0)$ with $z = 0$.

**First step.** Both coefficients in $z$ are positive, so increasing either variable helps. Choose $y$. With $x = 0$, the condition $s_1 \ge 0$ allows $y \le 5$ and $s_2 \ge 0$ allows $y \le 9$. The first limit is reached sooner, so $s_1$ becomes zero. Solve the first equation for $y$ and substitute it in the others:

$$
y = 5 - \tfrac12 x - \tfrac12 s_1, \qquad s_2 = 8 - 2x + s_1, \qquad z = 25 + \tfrac32 x - \tfrac52 s_1 .
$$

This is the vertex $(0, 5)$.

**Second step.** Only $x$ has a positive coefficient. Now $y \ge 0$ allows $x \le 10$ and $s_2 \ge 0$ allows $x \le 4$, so $s_2$ becomes zero:

$$
x = 4 + \tfrac12 s_1 - \tfrac12 s_2, \qquad y = 3 - \tfrac34 s_1 + \tfrac14 s_2, \qquad z = 31 - \tfrac74 s_1 - \tfrac34 s_2 .
$$

No coefficient in $z$ is positive. Since $s_1, s_2 \ge 0$ at every feasible point, $z \le 31$ everywhere, and the vertex $(4, 3)$ attains it. The last line is a proof of optimality, not merely a sign that the method is stuck.

If the chosen variable could be increased without limit, the program would be unbounded. If some $b_i$ is negative, the origin is not feasible, and a preliminary linear program is solved to find a first vertex. Steps of length zero can occur when more than $n$ constraints meet at a vertex, and a careless choice may then cycle for ever; suitable rules for choosing the variables prevent this.

## Duality

Can one bound the profit without solving the problem? Take $\tfrac74$ times the first constraint plus $\tfrac34$ times the second:

$$
4x + 5y = \tfrac74(x + 2y) + \tfrac34(3x + 2y) \le \tfrac74 \cdot 10 + \tfrac34 \cdot 18 = 31 .
$$

Looking for the best bound of this kind is itself a linear program, the **dual**:

$$
\text{minimise } b^T y \quad\text{subject to}\quad A^T y \ge c, \quad y \ge 0 ,
$$

where $y \in \mathbb{R}^m$ has one multiplier per constraint of the original, or **primal**, program.

**Weak duality.** If $x$ and $y$ are feasible for the two programs, then $c^T x \le (A^T y)^T x = y^T (A x) \le y^T b$. The first step uses $x \ge 0$ and the second uses $y \ge 0$.

**Strong duality.** If the primal has an optimal solution, so has the dual, and the optimal values are equal. The simplex method shows why: with a rule that prevents cycling it always stops, because there are finitely many choices of tight constraints, and at an optimum its last line has the form $z = v - y^T s - w^T x$ with $y, w \ge 0$. Substituting $s = b - Ax$ and $z = c^T x$ gives an identity valid for all $x$, so constants and coefficients must agree: $v = y^T b$ and $c = A^T y - w \le A^T y$. Thus $y$ is feasible for the dual and its value equals the primal optimum $v$. By weak duality no dual solution does better.

The multipliers have a meaning. With 11 hours in place of 10, the optimum moves to $x = 3.5$, $y = 3.75$ and the profit to $32.75$, an increase of exactly $\tfrac74$. Each dual variable is the value of one more unit of its resource, a *shadow price*, valid for changes small enough that the same constraints determine the optimum, and provided that no more than $n$ constraints are tight there. A resource that is not fully used has price zero.

## Limits and common mistakes

The method can be slow in the worst case: Klee and Minty built programs on which Dantzig's rule takes exponentially many steps. In practice it is usually fast. Polynomial-time algorithms exist as well: Khachiyan's ellipsoid method (1979) and the interior-point methods that followed Karmarkar's (1984).

A frequent error is to require whole numbers and round the solution. The rounded point may be infeasible or far from the best integer point, and integer linear programming is NP-hard in general, so no polynomial-time algorithm for it is known, and none exists unless P = NP. Another is to use the simplex steps above while forgetting the ratio test: pushing $y$ to 9 in the first step would satisfy the second constraint and violate the first.

The description of an [algorithm](../foundations/algorithms.md) as a precise procedure with a proof of correctness fits the simplex method well: its final line is a certificate anyone can check. Maximum flow in a network is a linear program whose dual is the minimum cut, and several approximation algorithms start from a linear program and repair its fractional solution.
