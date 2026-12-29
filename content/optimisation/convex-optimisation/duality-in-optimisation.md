---
id: optimisation/convex-optimisation/duality-in-optimisation
title: "Duality in optimisation"
summary: "A second problem that bounds the first, when the bound is exact, and multipliers as prices."
prerequisites: [optimisation/convex-optimisation/karush-kuhn-tucker-conditions]
tags: [optimisation, duality, convexity]
aliases: [dualità lagrangiana, problema duale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Duality (optimization)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Duality_(optimization)"
    license: "CC-BY-SA-4.0"
    note: "Lagrangian with nonnegative multipliers, dual problem, weak duality, duality gap, zero gap for convex problems with a strictly feasible point, concavity of the dual function."
  - title: "Karush-Kuhn-Tucker conditions"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Karush%E2%80%93Kuhn%E2%80%93Tucker_conditions"
    license: "CC-BY-SA-4.0"
    note: "Slater's condition and the interpretation of multipliers as rates of change of the optimal value."
---

Suppose you have found a plan that costs 104 and you suspect it is nearly the cheapest. How could you convince someone, without examining every other plan? You need a guarantee from below, such as "no plan costs less than 100". Duality is a systematic way to produce such guarantees. Instead of forbidding a violation of the constraints, charge a price for it, and compute the cheapest result when violations are merely expensive. For any choice of nonnegative prices this gives a lower bound. Looking for the best bound is a new optimisation problem, the dual, and for convex problems its answer usually agrees with that of the original.

## The dual problem

Let $X\subset\mathbb{R}^n$ be a nonempty set and $f,g_1,\dots,g_m:X\to\mathbb{R}$. The **primal** problem is

$$
p^*=\inf\{f(x):x\in X,\ g_i(x)\le0\text{ for }i=1,\dots,m\},
$$

and we assume that at least one feasible point exists. For $\mu\in\mathbb{R}^m$ with all $\mu_i\ge0$, written $\mu\ge0$, define the **Lagrangian** and the **dual function**

$$
L(x,\mu)=f(x)+\sum_{i=1}^m\mu_ig_i(x),\qquad q(\mu)=\inf_{x\in X}L(x,\mu),
$$

where $q(\mu)=-\infty$ is allowed. The **dual** problem is to find $d^*=\sup_{\mu\ge0}q(\mu)$. An equality $h(x)=0$ can be written as the pair $h\le0$, $-h\le0$; its two multipliers combine into one of arbitrary sign.

The dual function is concave whatever $f$, $g_i$ and $X$ are. For fixed $x$, $L(x,\mu)$ is affine in $\mu$, so for $0\le t\le1$

$$
L(x,(1-t)\mu+t\nu)=(1-t)L(x,\mu)+tL(x,\nu)\ge(1-t)q(\mu)+tq(\nu),
$$

and taking the infimum over $x$ gives $q((1-t)\mu+t\nu)\ge(1-t)q(\mu)+tq(\nu)$.

## Weak duality

**Theorem 1.** For every feasible $x$ and every $\mu\ge0$, $q(\mu)\le f(x)$. Hence $d^*\le p^*$.

*Proof.* Since $\mu_i\ge0$ and $g_i(x)\le0$,

$$
q(\mu)\le L(x,\mu)=f(x)+\sum_i\mu_ig_i(x)\le f(x) .
$$

Take the supremum over $\mu$ and the infimum over feasible $x$. $\blacksquare$

No convexity was needed. In practice, a feasible $x$ and a $\mu\ge0$ with $f(x)-q(\mu)=\delta$ prove that $x$ is within $\delta$ of the optimum. The difference $p^*-d^*\ge0$ is the **duality gap**.

## Strong duality

**Theorem 2.** Let $X$ be convex, $f$ and all the $g_i$ [convex](convex-functions.md), and $p^*$ finite. Suppose there is $\bar x\in X$ with $g_i(\bar x)<0$ for all $i$ (**Slater's condition**). Then $d^*=p^*$, and there is $\mu^*\ge0$ with $q(\mu^*)=p^*$.

*Proof.* In $\mathbb{R}^{m+1}$ consider

$$
A=\{(u,s):\text{some }x\in X\text{ has }g_i(x)\le u_i\text{ for all }i\text{ and }f(x)\le s\},\qquad B=\{(0,s):s<p^*\} .
$$

Both are nonempty and convex; for $A$, if $x$ and $y$ serve for two of its points, $(1-t)x+ty$ serves for the point between them, by convexity of $f$ and the $g_i$. They are disjoint, because $(0,s)\in A$ means that a feasible $x$ has $f(x)\le s$, so $s\ge p^*$. By the theorem on [separating hyperplanes](convex-sets.md) there is $(\mu,\nu)\neq(0,0)$, with $\mu\in\mathbb{R}^m$ and $\nu\in\mathbb{R}$, such that

$$
\mu\cdot u+\nu s\ge\nu s'\qquad\text{for all }(u,s)\in A,\ s'<p^* .
$$

The numbers $u_i$ and $s$ can be increased without limit inside $A$. If $\mu_i$ or $\nu$ were negative, the left side would tend to $-\infty$; so $\mu\ge0$ and $\nu\ge0$. For $x\in X$ the point $(g(x),f(x))$ is in $A$, and letting $s'\to p^*$ we get

$$
\sum_i\mu_ig_i(x)+\nu f(x)\ge\nu p^*\qquad\text{for all }x\in X .
$$

If $\nu=0$, then $\mu\neq0$ and the inequality at $\bar x$ says $\sum_i\mu_ig_i(\bar x)\ge0$, but this sum is negative. So $\nu>0$. Dividing by $\nu$ and setting $\mu^*=\mu/\nu$, we have $L(x,\mu^*)\ge p^*$ for all $x\in X$, that is $q(\mu^*)\ge p^*$. Weak duality gives the opposite inequality. $\blacksquare$

If in addition some feasible $x^*$ attains $p^*$, then

$$
p^*=q(\mu^*)\le f(x^*)+\sum_i\mu_i^*g_i(x^*)\le f(x^*)=p^* .
$$

All the inequalities are equalities. So $\mu_i^*g_i(x^*)=0$ for each $i$, and $x^*$ minimises $L(\cdot,\mu^*)$ over $X$. When $X=\mathbb{R}^n$ and the functions are differentiable, these are the [Karush-Kuhn-Tucker conditions](karush-kuhn-tucker-conditions.md).

## Two worked examples

**No gap.** Minimise $(x-3)^2$ over $\mathbb{R}$ subject to $x-1\le0$. The solution is $x^*=1$, with $p^*=4$. The Lagrangian $(x-3)^2+\mu(x-1)$ is smallest at $x=3-\mu/2$, so

$$
q(\mu)=\frac{\mu^2}{4}+\mu\Big(2-\frac\mu2\Big)=2\mu-\frac{\mu^2}{4} .
$$

The price $\mu=2$ gives the bound $3$, and the best price $\mu^*=4$ gives $q=4=p^*$. The unconstrained minimiser at that price is $x=3-2=1$, the primal solution.

Even without the exact answer, the two problems together say how good a guess is. Suppose a computation stops at the feasible point $x=0.9$, with cost $2.1^2=4.41$, and at the price $\mu=3.5$, with $q(3.5)=7-3.0625=3.9375$. Then the unknown optimum lies between $3.9375$ and $4.41$, so the guess costs at most $0.4725$ more than necessary. Anyone can check this certificate by minimising one parabola, without repeating the search that produced the two numbers.

**A gap.** Minimise $-x$ over $X=\{0,1,2\}$ subject to $2x-3\le0$. The feasible points are $0$ and $1$, so $p^*=-1$. Now

$$
q(\mu)=\min\{-3\mu,\;-1-\mu,\;-2+\mu\} .
$$

At $\mu=\tfrac12$ all three expressions equal $-\tfrac32$. For larger $\mu$ the first falls, for smaller $\mu$ the third does, so $d^*=-\tfrac32$ and the gap is $\tfrac12$. Theorem 2 does not apply, because $X$ is not convex. If $X$ is replaced by the interval $[0,2]$, the minimum is $-\tfrac32$, at $x=\tfrac32$: here the dual sees the problem with the gaps between the integers filled in.

![The two dual functions. Left: q touches the primal value 4 at the price 4, so there is no gap. Right: the dual function of the integer problem has its maximum −1.5 at the price 0.5, below the primal value −1.](../../../figures/optimisation/convex-optimisation/dual-functions-with-and-without-gap.svg)

## Multipliers as prices

Change the constraints to $g_i(x)\le u_i$ and let $p(u)$ be the new optimal value, so that $p(0)=p^*$. Suppose $q(\mu^*)=p^*$. For each $x\in X$ with $g_i(x)\le u_i$,

$$
p(0)=q(\mu^*)\le f(x)+\sum_i\mu_i^*g_i(x)\le f(x)+\sum_i\mu_i^*u_i ,
$$

and taking the infimum over these $x$ gives

$$
p(u)\ge p(0)-\sum_i\mu_i^*u_i .
$$

If $f$ is a cost and $u_i$ an extra amount of resource $i$, the saving cannot exceed $\mu_i^*$ per unit. Where $p$ is differentiable at $0$, this inequality for small $u_i$ of both signs forces $\partial p/\partial u_i(0)=-\mu_i^*$: the multiplier is the marginal, or shadow, price. In the first example $p(u)=(2-u)^2=4-4u+u^2$ for $u\le2$. The slope at $0$ is $-4=-\mu^*$, and $p(u)$ exceeds the bound $4-4u$ by $u^2$.

## Common mistakes and where it leads

- *Dropping Slater's condition.* Minimise $x$ over $\mathbb{R}$ subject to $x^2\le0$. Then $p^*=0$, while $q(\mu)=-1/(4\mu)$ for $\mu>0$ and $q(0)=-\infty$. The gap is zero, but no $\mu$ attains it. The gap itself can also be positive. On the convex set $X=\{(x,y):y>0\}$ minimise $e^{-x}$ subject to $x^2/y\le0$. Both functions are convex: the Hessian of $x^2/y$ has determinant $0$ and diagonal entries $2/y$ and $2x^2/y^3$, none negative. Feasible points have $x=0$, so $p^*=1$. But $L\ge0$, and at $y=x^3$ with $x\to\infty$ it equals $e^{-x}+\mu/x\to0$. Hence $q(\mu)=0$ for every $\mu\ge0$, and the gap is $1$.
- *Minimising over the feasible set in $q$.* The infimum runs over all of $X$. The constraints have been moved into the price term, which is what makes $q$ easier to compute.
- *Trusting the price far from zero.* The multiplier gives a one-sided bound for all $u$, but the rate only near $u=0$. In the example, raising $u$ beyond $2$ saves nothing more.

For [linear programs](../../algorithms-and-data-structures/design-techniques/linear-programming.md) the dual is again a linear program, and the values agree whenever the primal has an optimal solution, even if no strictly feasible point exists; we quote this without proof. [Interior-point methods](interior-point-methods.md) use the gap between a primal and a dual point as a stopping test, and the [minimax theorem](../control-and-games/minimax-theorem.md) is the same idea for two players with opposite interests.
