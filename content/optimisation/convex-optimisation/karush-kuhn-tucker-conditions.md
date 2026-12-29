---
id: optimisation/convex-optimisation/karush-kuhn-tucker-conditions
title: "Karush-Kuhn-Tucker conditions"
summary: "Conditions for an optimum under inequality constraints, extending Lagrange multipliers, with complementary slackness."
prerequisites: [optimisation/convex-optimisation/convex-functions, analysis/variational-and-asymptotic-methods/lagrange-multipliers]
tags: [optimisation, constraints, convexity]
aliases: [condizioni di Karush-Kuhn-Tucker, condizioni KKT]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Karush-Kuhn-Tucker conditions"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Karush%E2%80%93Kuhn%E2%80%93Tucker_conditions"
    license: "CC-BY-SA-4.0"
    note: "Constraint qualifications (independent gradients, affine constraints, Slater), sufficiency for convex problems, multipliers as rates of change."
---

A ball rolling down inside a fenced field stops either at the bottom of a hollow, where the ground is level, or against a fence. In the second case the ground still slopes, but the slope is balanced by the push of the fence. Two facts about the push are clear. A fence can push the ball back into the field and cannot pull it outwards. And a fence that the ball does not touch does not push at all. The Karush-Kuhn-Tucker conditions, KKT for short, are these facts written for any number of variables and constraints.

## The problem and the four conditions

Let $f$, $g_1,\dots,g_m$ and $h_1,\dots,h_p$ be continuously differentiable functions on $\mathbb{R}^n$. We want to

$$
\text{minimise } f(x)\quad\text{subject to}\quad g_i(x)\le0,\quad h_j(x)=0 .
$$

A point that satisfies all the constraints is **feasible**. At a feasible point $x$ the constraint $g_i$ is **active** if $g_i(x)=0$. The KKT conditions at $x^*$ ask for numbers $\mu_1,\dots,\mu_m$ and $\lambda_1,\dots,\lambda_p$, the multipliers, such that

$$
\begin{aligned}
&\nabla f(x^*)+\sum_i\mu_i\nabla g_i(x^*)+\sum_j\lambda_j\nabla h_j(x^*)=0 &&\text{(stationarity)}\\
&g_i(x^*)\le0,\quad h_j(x^*)=0 &&\text{(feasibility)}\\
&\mu_i\ge0 &&\text{(sign)}\\
&\mu_i\,g_i(x^*)=0\ \text{ for each } i &&\text{(complementary slackness)}
\end{aligned}
$$

The last line says that of the two numbers $\mu_i$ and $g_i(x^*)$ at least one is zero: a constraint with slack has multiplier zero. If there are no inequalities, what remains is the method of [Lagrange multipliers](../../analysis/variational-and-asymptotic-methods/lagrange-multipliers.md). The $\lambda_j$ may have either sign, since an equality can hold the point back from both sides.

## Why they are necessary

A local minimum satisfies the conditions provided that the constraints are not degenerate there. One common hypothesis is the linear independence of the active gradients.

**Theorem 1.** Let $x^*$ be a local minimum of the problem, and suppose that the gradients at $x^*$ of the active $g_i$ and of all the $h_j$ are linearly independent. Then there are multipliers for which the KKT conditions hold.

*Proof.* Set $\mu_i=0$ for the inactive constraints. By continuity these stay satisfied near $x^*$, so they can be ignored. The point $x^*$ is also a local minimum of $f$ on the smaller set where the active $g_i$ and the $h_j$ are all equal to zero. Lagrange's theorem, which needs independent gradients, gives the stationarity equation with real numbers $\mu_i,\lambda_j$. Only the sign $\mu_i\ge0$ is left to prove.

Let $g_k$ be active and collect the active $g_i$ and the $h_j$ in one map $F$, with $F(x^*)=0$. The rows of its Jacobian matrix $J$ at $x^*$ are independent, so $JJ^T$ is invertible. This is the Jacobian at $s=0$ of the map $s\mapsto F(x^*+J^Ts)$. By the inverse function theorem there is a differentiable curve $x(t)=x^*+J^Ts(t)$, for small $|t|$, with $x(0)=x^*$ and

$$
g_k(x(t))=-t,\qquad\text{the other components of }F(x(t))\text{ equal to }0 .
$$

For small $t\ge0$ the points $x(t)$ are feasible, so $f(x(t))\ge f(x^*)$. Let $d=x'(0)$. Differentiating the constraints at $t=0$ gives $\nabla g_k\cdot d=-1$, while the other active gradients and the $\nabla h_j$ have product zero with $d$. Taking the dot product of the stationarity equation with $d$,

$$
0\le\frac{\dd}{\dd t}f(x(t))\Big|_{t=0}=\nabla f(x^*)\cdot d=-\mu_k\,\nabla g_k(x^*)\cdot d=\mu_k .\qquad\blacksquare
$$

Other hypotheses also work; they are called **constraint qualifications**. We quote two without proof here. The conditions are necessary if all the constraints are affine. They are also necessary if $f$ and the $g_i$ are convex, the $h_j$ are affine, and some feasible point has $g_i(x)<0$ for all $i$ (**Slater's condition**).

## When they are sufficient

**Theorem 2.** Let $f$ and all the $g_i$ be [convex](convex-functions.md) and the $h_j$ affine. If $x^*$ satisfies the KKT conditions with some multipliers, then $x^*$ is a global minimum of the problem.

*Proof.* With those multipliers fixed, consider $L(x)=f(x)+\sum_i\mu_ig_i(x)+\sum_j\lambda_jh_j(x)$. It is convex, because $\mu_i\ge0$ and affine functions stay affine after multiplication by a number of either sign. By stationarity its gradient vanishes at $x^*$, so $x^*$ minimises $L$ over $\mathbb{R}^n$. For each feasible $x$ we have $\mu_ig_i(x)\le0$ and $h_j(x)=0$, hence

$$
f(x)\ge L(x)\ge L(x^*)=f(x^*),
$$

where the last equality uses complementary slackness. $\blacksquare$

No constraint qualification appears here: once multipliers have been found, they certify the solution.

## A worked example

Find the point nearest to $(3,2)$ in the region $x+y\le3$, $x\le\tfrac32$. We minimise $f=(x-3)^2+(y-2)^2$ with $g_1=x+y-3$ and $g_2=x-\tfrac32$. Stationarity reads

$$
2(x-3)+\mu_1+\mu_2=0,\qquad 2(y-2)+\mu_1=0 .
$$

Complementary slackness leaves four cases.

- *No constraint active:* $\mu_1=\mu_2=0$ gives $(3,2)$, which is not feasible.
- *Only $g_1$ active:* $\mu_2=0$ gives $x-3=y-2$ and $x+y=3$, so $(2,1)$, which violates $x\le\tfrac32$.
- *Only $g_2$ active:* $\mu_1=0$ gives $(\tfrac32,2)$, with $x+y=3.5>3$.
- *Both active:* the point is $(\tfrac32,\tfrac32)$, and the equations give $\mu_1=1$, then $\mu_2=2$. Both are positive, so all the conditions hold.

The problem is convex, so $(\tfrac32,\tfrac32)$ is the global minimum, with $f=2.25+0.25=2.5$.

![The feasible region, shaded, with level circles of f around (3, 2). At the solution (1.5, 1.5) the downhill vector −∇f = (3, 1) is the sum of 1 times the normal (1, 1) and 2 times the normal (1, 0). All arrows are drawn at the same reduced scale.](../../../figures/optimisation/convex-optimisation/gradient-in-cone-of-normals.svg)

In the picture, $-\nabla f=(3,1)=1\,(1,1)+2\,(1,0)$ lies between the outward normals of the two active constraints. Every direction that decreases $f$ to first order would break one of them.

The multipliers also measure how much each constraint costs. Relax the first one to $x+y\le3+\varepsilon$. For small $\varepsilon$ the solution moves to $(\tfrac32,\tfrac32+\varepsilon)$ and the minimum becomes $2.25+(0.5-\varepsilon)^2\approx2.5-\varepsilon$, a rate of $-1=-\mu_1$. Relaxing the second to $x\le\tfrac32+\varepsilon$ gives $(1.5-\varepsilon)^2+(0.5+\varepsilon)^2\approx2.5-2\varepsilon$, a rate of $-\mu_2$.

## What fails without the hypotheses

*No constraint qualification.* Minimise $f(x)=x$ subject to $x^2\le0$. The only feasible point is $0$, so it is the minimum. Stationarity would require $1+\mu\cdot2\cdot0=0$, which is impossible. The problem is convex, but the gradient of the active constraint is zero and no point has $x^2<0$.

*No convexity.* Minimise $-x^2$ subject to $x-1\le0$ and $-x-2\le0$. The conditions hold at three points: at $x=0$ with both multipliers zero, at $x=1$ with $\mu_1=2$, and at $x=-2$ with $\mu_2=4$. The first is a local maximum, the second a local minimum with value $-1$, and the third the global minimum with value $-4$. Without convexity KKT points are only candidates.

## Common mistakes and where it leads

- *Wrong signs.* The rule $\mu_i\ge0$ belongs to minimisation, constraints written as $g_i\le0$, and a plus sign in front of $\mu_i$. For a maximum, minimise $-f$; for $g\ge0$, use $-g\le0$.
- *Reading slackness backwards.* An inactive constraint has $\mu_i=0$, but an active one may also have $\mu_i=0$. This happens when minimising $x^2$ subject to $x\le0$.
- *Testing every case by hand.* With $m$ inequalities there are up to $2^m$ choices of active set, so algorithms such as [interior-point methods](interior-point-methods.md) are used for large problems.

For convex problems the multipliers solve an optimisation problem of their own: this is [duality](duality-in-optimisation.md). In [support vector machines](../../machine-learning/classical-models/support-vector-machines.md) complementary slackness has a visible meaning: data points whose constraint is inactive have multiplier zero and do not influence the boundary.
