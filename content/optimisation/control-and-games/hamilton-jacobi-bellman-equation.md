---
id: optimisation/control-and-games/hamilton-jacobi-bellman-equation
title: "Hamilton-Jacobi-Bellman equation"
summary: "Dynamic programming in continuous time: a partial differential equation for the best achievable cost."
prerequisites: [optimisation/control-and-games/pontryagins-maximum-principle, algorithms-and-data-structures/design-techniques/dynamic-programming]
tags: [optimal-control, dynamic-programming, partial-differential-equations]
aliases: ["equazione di Hamilton-Jacobi-Bellman", "funzione valore", "principio di ottimalità di Bellman"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Hamilton–Jacobi–Bellman equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hamilton%E2%80%93Jacobi%E2%80%93Bellman_equation"
    license: "CC-BY-SA-4.0"
    note: "Checked the value function, the derivation from Bellman's principle, the terminal condition, sufficiency for smooth solutions and viscosity solutions, in words; formulas derived on the page"
---

Suppose you are steering a system and wish to spend as little as possible by a deadline. Instead of planning one journey, imagine a map that records, for each moment and each state, the least cost still to be paid from there. With such a map steering is easy: at each instant, choose the action for which the cost paid now plus the change in the map is smallest. The map must agree with itself from one moment to the next, and in continuous time this consistency is a partial differential equation. It is named after Hamilton, Jacobi and Bellman.

## The problem and the value function

The state $x(s)\in\mathbb R^n$ obeys
$$
\dot x(s)=f(x(s),u(s)),\qquad x(t)=x,
$$
where the control $u(s)$ takes values in a given set $U\subseteq\mathbb R^k$. We assume that controls are piecewise continuous, taken continuous from the right, and that every such control gives a unique state on $[t,T]$. The functions $f$, the *running cost* $L$ and the *final cost* $g$ are continuous. The cost of a control started at time $t$ from $x$ is
$$
J(t,x;u)=\int_t^TL(x(s),u(s))\,\dd s+g(x(T)).
$$
The *value function* is the least cost,
$$
V(t,x)=\inf_uJ(t,x;u),
$$
and we assume that it is finite. By definition $V(T,x)=g(x)$.

## The principle of optimality

As in [dynamic programming](../../algorithms-and-data-structures/design-techniques/dynamic-programming.md), the tail of a best plan is a best plan for the state it starts from. In formulas:

**Proposition.** For $t<t+h\le T$,
$$
V(t,x)=\inf_u\left\{\int_t^{t+h}L(x(s),u(s))\,\dd s+V(t+h,x(t+h))\right\}.
$$

*Proof.* Split the cost of any control $u$ at time $t+h$. The part after $t+h$ is the cost of a control started from $x(t+h)$, so it is at least $V(t+h,x(t+h))$. Therefore $J(t,x;u)$ is at least the expression in braces, and taking the infimum over $u$ gives "$\ge$".

For the converse, fix $u$ and $\varepsilon>0$. Choose a control $w$ started from $x(t+h)$ at time $t+h$ whose cost is at most $V(t+h,x(t+h))+\varepsilon$. Use $u$ until $t+h$ and $w$ afterwards. This is an admissible control, so
$$
V(t,x)\le\int_t^{t+h}L(x(s),u(s))\,\dd s+V(t+h,x(t+h))+\varepsilon .
$$
Let $\varepsilon\to0$ and take the infimum over $u$. $\blacksquare$

## From the principle to the equation

**Theorem.** Suppose $V$ is continuously differentiable near $(t,x)$, with $t<T$, and that an optimal control $u^*$ exists from $(t,x)$. Then
$$
-\frac{\partial V}{\partial t}(t,x)=\min_{v\in U}\bigl\{L(x,v)+\nabla V(t,x)\cdot f(x,v)\bigr\},
$$
where $\nabla$ is the gradient in $x$, and the minimum is attained at $v=u^*(t)$.

*Proof.* Let $v\in U$ and apply the constant control $v$ on $[t,t+h]$. The principle gives
$$
0\le\frac1h\int_t^{t+h}L(x(s),v)\,\dd s+\frac{V(t+h,x(t+h))-V(t,x)}h .
$$
As $h\to0^+$ the first term tends to $L(x,v)$. By the chain rule the second tends to $\partial_tV+\nabla V\cdot f(x,v)$ at $(t,x)$. Hence
$$
0\le\partial_tV+L(x,v)+\nabla V\cdot f(x,v)\qquad\text{for every }v\in U.
$$
Now use $u^*$. Its total cost is $V(t,x)$. Its cost after $t+h$ is at least $V(t+h,x(t+h))$, so the principle can hold for it only with equality. The same division and limit, with $u^*(s)\to u^*(t)$ as $s\to t^+$, give
$$
0=\partial_tV+L(x,u^*(t))+\nabla V\cdot f(x,u^*(t)).
$$
So the bracket has minimum $-\partial_tV$, reached at $u^*(t)$. $\blacksquare$

This is the *Hamilton-Jacobi-Bellman equation*, or HJB equation. It is of first order and usually nonlinear, because of the minimum. The condition $V(T,x)=g(x)$ is given at the final time, so the equation is solved backwards.

## Verification: a solution is optimal

The derivation assumed that $V$ is smooth. In applications one often goes the other way: find a smooth solution somehow, then prove that it is the value function.

**Theorem.** Let $W$ be continuously differentiable on $[0,T]\times\mathbb R^n$, satisfy the HJB equation for $t<T$, and have $W(T,x)=g(x)$. Then $J(t,x;u)\ge W(t,x)$ for every control. If a control $u^*$ and its state $x^*$ are such that $u^*(s)$ attains the minimum at $(s,x^*(s))$ for every $s<T$, then $u^*$ is optimal and $W(t,x)=V(t,x)$.

*Proof.* Along the state of any control, except at the finitely many jumps of $u$,
$$
\frac{\dd}{\dd s}W(s,x(s))=\partial_tW+\nabla W\cdot f(x(s),u(s))\ge-L(x(s),u(s)),
$$
because $-\partial_tW$ is the minimum of the bracket. Integrating from $t$ to $T$ gives $g(x(T))-W(t,x)\ge-\int_t^TL\,\dd s$, that is $J(t,x;u)\ge W(t,x)$. For $u^*$ the inequality is an equality at each $s$, so $J(t,x;u^*)=W(t,x)$. $\blacksquare$

## Example: a linear system with quadratic cost

Let $n=1$, $U=\mathbb R$, $\dot x=u$, $g=0$ and $L=\tfrac12(x^2+u^2)$. We want to stay near zero without moving too fast. The bracket is $\tfrac12x^2+\tfrac12v^2+V_xv$, a parabola in $v$ with its minimum at $v=-V_x$. The equation becomes
$$
-V_t=\tfrac12x^2-\tfrac12V_x^2,\qquad V(T,x)=0 .
$$
Try $V=\tfrac12P(t)x^2$. The factor $x^2$ cancels and leaves an ordinary differential equation of Riccati type,
$$
\dot P=P^2-1,\qquad P(T)=0,\qquad\text{with solution }P(t)=\tanh(T-t).
$$
The function $V=\tfrac12\tanh(T-t)\,x^2$ is smooth, and the control $u=-P(t)x$ attains the minimum. By the verification theorem it is optimal. It is a *feedback*: it depends on the current state, so it remains the right choice after a disturbance.

![Level curves of the value function for T = 1 (thin) and four optimal paths (thick). Each path drifts towards zero, and arrives horizontally because moving at the last instant no longer pays.](../../../figures/optimisation/control-and-games/value-function-and-optimal-paths.svg)

**Numerical check.** Take $T=1$ and start from $x=1$ at $t=0$. The optimal cost is $\tfrac12\tanh1\approx0.3808$. Doing nothing costs $\tfrac12$. With a constant speed $u=-c$ the cost is $\tfrac12(1-c+\tfrac43c^2)$, smallest at $c=\tfrac38$, where it equals $0.40625$. Both exceed $0.3808$, as they should.

**Link with discrete steps.** Divide $[0,1]$ into $N$ steps of length $h=1/N$, and let one step move the state from $x$ to $x+hu$ at cost $\tfrac h2(x^2+u^2)$. Dynamic programming gives $V_k=\tfrac12P_kx^2$ with
$$
P_k=h+\frac{P_{k+1}}{1+hP_{k+1}},\qquad P_N=0 .
$$
For $N=10,100,1000$ this yields $P_0\approx0.7905,\ 0.7645,\ 0.7619$, approaching $\tanh1\approx0.7616$.

**Link with Pontryagin's principle.** Along an optimal path let $\lambda(s)=V_x(s,x(s))$. Here $x(s)=\cosh(T-s)/\cosh T$ for the start $x=1$, $t=0$, so $\lambda=Px=\sinh(T-s)/\cosh T$ and $\dot\lambda=-x$. With $H=L+\lambda f=\tfrac12(x^2+u^2)+\lambda u$ this is the costate equation $\dot\lambda=-\partial H/\partial x$, in the convention where the control minimises $H$. Our page on [Pontryagin's principle](pontryagins-maximum-principle.md) uses the opposite sign: its costate is $p=-\lambda=-V_x$, and the control maximises $pf-L$. Here $\dot p=x$, and the maximum is at $u=p=-V_x$, the same control as before. Pontryagin's conditions follow one path; the HJB equation treats all starting points together.

## When the value function has corners

Let $\dot x=u$ with $|u|\le1$, $L=0$ and $g(x)=-|x|$: the aim is to end far from zero. The best plan is to run away at full speed, so $V(t,x)=-|x|-(T-t)$. Where $x\ne0$ the equation $-V_t=-|V_x|$ holds, since both sides are $-1$. At $x=0$ the value function has a corner and the equation makes no sense there, although the data are simple. At that point running left and running right are equally good.

It is tempting to accept functions that satisfy the equation except at corners. That is too generous. Keep the same system but set $g=0$, so nothing costs anything and $V=0$. The function
$$
W(t,x)=\min\bigl(0,\,|x|-(T-t)\bigr)
$$
vanishes at $t=T$ and satisfies the equation away from its corners: where it is not zero, $W_t=1=|W_x|$. Yet $W(0,0)=-T$, a negative cost that no control achieves. The theory of *viscosity solutions*, due to Crandall and Lions, adds conditions at the corners that single out the value function under suitable hypotheses.

## Common mistakes and where it leads

**Imposing the condition at the start.** The data are $V(T,x)=g(x)$, at the end. The state runs forwards and the value function is computed backwards.

**Treating the equation as proof of optimality without smoothness.** The function $W$ above shows what can go wrong.

**Ignoring the size of the problem.** A grid with $100$ points per coordinate has $100^n$ points for a state in $\mathbb R^n$. For $n=6$ this is $10^{12}$, so direct grid methods are limited to few dimensions.

Without a control to choose, the equation is of first order and linear, and is solved by the [method of characteristics](../../differential-equations/partial-differential-equations/method-of-characteristics.md). When time and state are discrete and chance enters, the same principle gives the Bellman equation of [Markov decision processes](../../machine-learning/decisions-and-learning/markov-decision-processes.md).
