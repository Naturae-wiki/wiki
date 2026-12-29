---
id: optimisation/convex-optimisation/interior-point-methods
title: "Interior-point methods"
summary: "Following a path through the inside of the feasible region with a barrier, and why it takes polynomial time."
prerequisites: [optimisation/convex-optimisation/duality-in-optimisation, optimisation/convex-optimisation/newton-and-quasi-newton-methods]
tags: [optimisation, linear-programming, convexity]
aliases: [metodi del punto interno, metodi a punti interni, metodo della barriera]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Interior-point method"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Interior-point_method"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: barrier, central path, path-following, self-concordance, polynomial time for linear programs, primal-dual methods, Karmarkar 1984. Bounds are proved on the page."
---

The simplex method crawls along the boundary of the feasible region, from corner to corner. Interior-point methods stay away from the boundary. They add to the objective a penalty that is mild in the middle of the region and grows without limit near its walls, and they minimise the sum. Then they weaken the penalty and minimise again, starting from the last answer. The successive minima trace a smooth curve through the inside that leads to an optimal solution. For linear programs we can prove a precise statement: one Newton step per stage is enough, and the number of stages grows like the square root of the number of constraints.

## The logarithmic barrier

Consider the linear program

$$
\text{minimise } c^Tx \quad\text{subject to}\quad Ax \le b,
$$

where $A$ is a real $m\times n$ matrix with rows $a_i^T$, $b\in\mathbb{R}^m$ and $c\in\mathbb{R}^n$. Suppose the feasible region is bounded and contains a **strictly feasible** point, one with all slacks $s_i = b_i - a_i^Tx$ positive. For $t > 0$ define on the strictly feasible points

$$
\varphi_t(x) = t\,c^Tx - \sum_{i=1}^m\ln(b_i - a_i^Tx) .
$$

The sum is the **logarithmic barrier**. The larger $t$ is, the more the true objective counts. Write $S$ for the diagonal matrix of the slacks and $\mathbf 1$ for the vector of ones. Differentiating,

$$
\nabla\varphi_t(x) = t\,c + A^TS^{-1}\mathbf 1, \qquad H(x) = A^TS^{-2}A .
$$

The columns of $A$ are linearly independent: if $Av = 0$ with $v \ne 0$, the region would contain a whole line and be unbounded. So $v^THv = \|S^{-1}Av\|^2 > 0$ for $v \ne 0$, and $\varphi_t$ is strictly convex. On the bounded region $c^Tx$ and each $-\ln s_i$ are bounded below, and $\varphi_t \to +\infty$ at the boundary, so a minimum exists. By strict convexity it is unique. Call it $x(t)$. The curve $t \mapsto x(t)$ is the **central path**.

## How far from the optimum

At $x(t)$ the gradient vanishes: $tc + A^TS^{-1}\mathbf 1 = 0$. Put $y_i = 1/(t s_i) > 0$. Then $A^Ty = -c$, which says that $y$ is feasible for the [dual program](duality-in-optimisation.md)

$$
\text{maximise } -b^Ty \quad\text{subject to}\quad A^Ty = -c,\quad y \ge 0 .
$$

The difference between the two objectives is

$$
c^Tx + b^Ty = -y^TAx + b^Ty = s^Ty = \sum_{i=1}^m s_i\cdot\frac{1}{ts_i} = \frac mt .
$$

By weak duality the optimal value $p^*$ lies between $-b^Ty$ and $c^Tx$. Hence

$$
0 \le c^Tx(t) - p^* \le \frac mt .
$$

The path therefore reaches any required accuracy, and it carries its own certificate. The relation $s_iy_i = 1/t$ is a perturbed form of the complementarity condition $s_iy_i = 0$ among the [Karush-Kuhn-Tucker conditions](karush-kuhn-tucker-conditions.md).

**One variable.** Minimise $x$ for $0 \le x \le 1$, so $m = 2$. Setting $t - \tfrac1x + \tfrac1{1-x} = 0$ gives $tx^2 - (t+2)x + 1 = 0$, whose root in the interval is

$$
x(t) = \frac{t + 2 - \sqrt{t^2+4}}{2t} .
$$

At $t = 10$ it is $x \approx 0.0901$, safely below the bound $2/10$. As $t \to 0$ it tends to $\tfrac12$, the middle, and for large $t$ it behaves like $1/t$.

## A worked example in the plane

Maximise $3x_1 + 2x_2$ subject to $x_1 + x_2 \le 4$, $x_1 + 2x_2 \le 6$, $x_1 \le 3$ and $x_1, x_2 \ge 0$. This is the example solved on the page on the [simplex method](simplex-method.md): the optimum is $11$, at $(3, 1)$. Here $c = (-3, -2)$ and $m = 5$, because the sign conditions count as constraints. Minimising $\varphi_t$ numerically gives

| $t$ | $x(t)$ | $3x_1 + 2x_2$ | distance from 11 | bound $5/t$ |
|---|---|---|---|---|
| 1 | $(2.200,\ 1.149)$ | 8.900 | 2.100 | 5 |
| 10 | $(2.904,\ 1.044)$ | 10.798 | 0.202 | 0.5 |
| 100 | $(2.990,\ 1.005)$ | 10.980 | 0.020 | 0.05 |
| 1000 | $(2.999,\ 1.000)$ | 10.998 | 0.002 | 0.005 |

The multipliers at $t = 1000$ are, to three decimals, $y = (1.999,\ 0.001,\ 1.000,\ 0.000,\ 0.001)$. They approach $(2, 0, 1, 0, 0)$, the exact dual solution.

![The feasible region of the example with the central path in red. For small t the point is near the analytic centre, where the barrier alone is smallest; the marked points have t = 1 and t = 10, and the path ends at the optimal corner (3, 1).](../../../figures/optimisation/convex-optimisation/central-path.svg)

## One Newton step per stage

We do not need to compute $x(t)$ exactly. It is enough to stay close to it, and closeness is measured by the **Newton decrement**

$$
\lambda_t(x) = \sqrt{\nabla\varphi_t(x)^T\,H(x)^{-1}\,\nabla\varphi_t(x)} .
$$

It is zero exactly on the path. Below we use one fact of linear algebra: if $B$ has independent columns, then for every $w$

$$
(B^Tw)^T(B^TB)^{-1}(B^Tw) = \|Pw\|^2 \le \|w\|^2,
$$

where $P = B(B^TB)^{-1}B^T$ is the orthogonal projection onto the column space of $B$.

> **Lemma 1.** Let $x$ be strictly feasible with $\lambda_t(x) < 1$, and let $x_+ = x - H(x)^{-1}\nabla\varphi_t(x)$ be the result of a full [Newton step](newton-and-quasi-newton-methods.md). Then $x_+$ is strictly feasible and $\lambda_t(x_+) \le \lambda_t(x)^2$.

*Proof.* Let $d = x_+ - x$ and $u = S^{-1}Ad$. Then $\|u\|^2 = d^THd = \lambda_t(x)^2 < 1$, so every $|u_i| < 1$. The new slacks are $s_i - a_i^Td = s_i(1 - u_i) > 0$, which proves feasibility. The equation of the step, $\nabla\varphi_t(x) + Hd = 0$, reads

$$
tc + A^TS^{-1}(\mathbf 1 + u) = 0 .
$$

Subtract it from the new gradient. Let $S_+$ be the matrix of the new slacks. Component by component, $\frac1{s_i(1-u_i)} - \frac{1+u_i}{s_i} = \frac{u_i^2}{s_i(1-u_i)}$, so

$$
\nabla\varphi_t(x_+) = A^TS_+^{-1}\mathbf 1 - A^TS^{-1}(\mathbf 1+u) = A^TS_+^{-1}w, \qquad w_i = u_i^2 .
$$

Apply the fact above with $B = S_+^{-1}A$, for which $B^TB = H(x_+)$. It gives $\lambda_t(x_+) \le \|w\| = \sqrt{\sum u_i^4} \le \sum u_i^2 = \lambda_t(x)^2$. $\blacksquare$

> **Lemma 2.** If $t_+ = (1+\theta)t$ with $\theta > 0$, then $\lambda_{t_+}(x) \le (1+\theta)\lambda_t(x) + \theta\sqrt m$.

*Proof.* We have $\nabla\varphi_{t_+} = (1+\theta)\nabla\varphi_t - \theta A^TS^{-1}\mathbf 1$. The function $g \mapsto \sqrt{g^TH^{-1}g}$ is a norm, so the triangle inequality applies. By the fact above with $B = S^{-1}A$, the last term contributes at most $\theta\|\mathbf 1\| = \theta\sqrt m$. $\blacksquare$

## The count of iterations

Take $\theta = \dfrac1{5\sqrt m}$ and suppose $\lambda_t(x) \le \tfrac14$. After the increase of $t$, Lemma 2 gives a decrement of at most $\tfrac65\cdot\tfrac14 + \tfrac15 = \tfrac12$. After one Newton step, Lemma 1 brings it back to at most $\tfrac14$. The pattern repeats for ever.

A point near the path also has a certificate. With $u$ as in Lemma 1, $y = \tfrac1tS^{-1}(\mathbf 1+u)$ is positive and satisfies $A^Ty = -c$. So the gap is $s^Ty = \tfrac1t\sum(1+u_i) \le \tfrac1t(m + \tfrac14\sqrt m) \le \tfrac{2m}t$.

> **Theorem.** From a strictly feasible point with $\lambda_{t_0} \le \tfrac14$, an accuracy $c^Tx - p^* \le \varepsilon$, where $0 < \varepsilon < 2m/t_0$, is reached after at most $\left\lceil(5\sqrt m + 1)\ln\dfrac{2m}{t_0\varepsilon}\right\rceil$ Newton steps.

*Proof.* We need $(1+\theta)^N \ge 2m/(t_0\varepsilon)$. Since $\ln(1+\theta) \ge \theta/(1+\theta)$, it suffices that $N \ge \frac{1+\theta}\theta\ln\frac{2m}{t_0\varepsilon}$, and $\frac{1+\theta}{\theta} = 5\sqrt m + 1$. $\blacksquare$

Each step solves one $n\times n$ linear system, so its cost in arithmetic operations is polynomial in $m$ and $n$. To conclude that linear programming with integer data takes **polynomial time**, three more facts are needed, which we state without proof. A suitable starting point can be found by an auxiliary problem of the same kind. An accuracy $\varepsilon$ whose logarithm is polynomial in the number of bits of the data suffices to round to an exact solution. And the calculations can be done with numbers of polynomial length. Karmarkar's algorithm of 1984 is a well-known interior-point method with such a guarantee.

In the plane example, starting on the path at $t = 1$ and asking that the bound $\tfrac1t(m + \tfrac14\sqrt m)$ on the gap be at most $10^{-6}$, this cautious scheme used 182 steps. Multiplying $t$ by $10$ each time, and taking damped Newton steps until $\lambda \le \tfrac14$, used 41 in our run. Larger increases have a weaker worst-case guarantee, but they are usually better in practice.

## Common mistakes and where it leads

- *Starting on the boundary.* There the barrier is infinite. An equality written as two opposite inequalities leaves no strictly feasible point at all; equalities must be kept as equalities and handled inside the Newton system.
- *Starting with a huge $t$ far from the path.* The Newton decrement is then large and Lemma 1 says nothing. The gradual increase is what keeps every step in the region of fast convergence.
- *Expecting a corner.* If a whole edge is optimal, the path does not approach either of its ends. Let $\hat x$ be a point inside the edge, with slacks $\hat s_i$. Multiplying the equation of $x(t)$ by $\hat x - x(t)$ gives $\sum_i(1 - \hat s_i/s_i) = t\,c^T(x(t) - \hat x) \ge 0$, so $\sum_i\hat s_i/s_i \le m$ and every $s_i \ge \hat s_i/m$. At an end of the edge some slack with $\hat s_i > 0$ is zero, so no limit point of the path is an end. That the path in fact converges to a single point we quote without proof.
- *Reading the bound as an advantage in every case.* The [simplex method](simplex-method.md) can be exponentially slow in the worst case, yet it is often competitive, and it restarts easily after a small change of the data.

The two lemmas rest on the special form of the logarithmic barrier. Nesterov and Nemirovski identified the property that matters, *self-concordance*, and extended path-following to many other convex programs. Widely used programs follow the primal and dual paths together, with Newton's method applied to the perturbed Karush-Kuhn-Tucker equations.
