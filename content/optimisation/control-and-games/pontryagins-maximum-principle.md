---
id: optimisation/control-and-games/pontryagins-maximum-principle
title: "Pontryagin's maximum principle"
summary: "Necessary conditions for the best control of a system over time, with bang-bang control as an example."
prerequisites: [analysis/variational-and-asymptotic-methods/euler-lagrange-equation, differential-equations/ordinary-differential-equations/linear-systems-of-odes]
tags: [optimal-control, bang-bang-control, necessary-conditions]
aliases: [principio del massimo di Pontryagin, principio di Pontrjagin, controllo ottimo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Pontryagin's maximum principle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pontryagin%27s_maximum_principle"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: extremal Hamiltonian, costate equation, end conditions, sign convention. Formulas not readable in the copy opened; derived on the page for a free end state."
---

A driver wants to cover a stretch of road and stop at its end in the least time. At every instant there is a choice, how hard to press which pedal, and the choice made now affects every later moment. An optimal control problem asks for the best whole history of such choices. The maximum principle breaks this huge problem into small ones. It attaches to the state a second vector, the costate, which records how valuable a small change of state would be. An optimal control must then, at each instant separately, maximise one function of the control: the Hamiltonian. The costate does all the work of looking ahead.

## The problem and the statement

The state $x(t) \in \mathbb{R}^n$ obeys

$$
\dot x = f(x, u), \qquad x(0) = x_0, \qquad 0 \le t \le T,
$$

where the control $u$ is piecewise continuous with values in a given set $U \subseteq \mathbb{R}^m$. The set $U$ may be closed, or even finite: a switch with two positions is allowed. We minimise

$$
J(u) = \varphi(x(T)) + \int_0^T L(x, u) \, \dd t .
$$

Assume that $f$ and $L$ are continuous in $(x,u)$ with continuous derivatives in $x$, and that $\varphi$ is continuously differentiable. For now $T$ is fixed and $x(T)$ is free. Define the Hamiltonian

$$
H(x, p, u) = p \cdot f(x, u) - L(x, u) .
$$

**Theorem.** Let $u^*$ be an optimal control with trajectory $x^*$ on $[0,T]$. Let $p$ be the solution of the costate equation

$$
\dot p = -\frac{\partial H}{\partial x}(x^*, p, u^*) = -f_x(x^*,u^*)^{\mathsf T} p + L_x(x^*,u^*), \qquad p(T) = -\nabla\varphi(x^*(T)) .
$$

Then at every $s \in (0,T)$ where $u^*$ is continuous,

$$
H(x^*(s), p(s), u^*(s)) = \max_{v \in U} H(x^*(s), p(s), v) .
$$

The costate equation is a [linear system](../../differential-equations/ordinary-differential-equations/linear-systems-of-odes.md) with a condition at the final time, while the state has its condition at the initial time. Many authors use $H = p \cdot f + L$ instead. Then $p$ changes sign and the Hamiltonian is minimised; the content is the same.

## Proof by a needle variation

Small changes of $u^*$ may leave $U$, so we make a large change for a short time. Fix $s$ as in the theorem and $v \in U$. For small $\varepsilon > 0$ let $u_\varepsilon = v$ on $[s-\varepsilon, s]$ and $u_\varepsilon = u^*$ elsewhere, and let $x_\varepsilon$ be its trajectory. Write

$$
\Delta f = f(x^*(s), v) - f(x^*(s), u^*(s)), \qquad \Delta L = L(x^*(s), v) - L(x^*(s), u^*(s)) .
$$

**Effect on the state.** Before $s - \varepsilon$ nothing changes. During the needle the two velocities differ by $\Delta f + o(1)$, because everything involved is continuous near $s$. Hence $x_\varepsilon(s) = x^*(s) + \varepsilon\,\Delta f + o(\varepsilon)$. After $s$ both trajectories follow the same equation from slightly different starting points. By differentiability of solutions with respect to initial data, a standard theorem on differential equations that we use without proof, $x_\varepsilon$ exists up to $T$ for small $\varepsilon$ and

$$
x_\varepsilon(t) = x^*(t) + \varepsilon\, y(t) + o(\varepsilon), \qquad \dot y = f_x(x^*,u^*)\, y, \qquad y(s) = \Delta f,
$$

uniformly for $s \le t \le T$.

**Effect on the cost.** The needle itself contributes $\varepsilon\,\Delta L + o(\varepsilon)$. The later part and the final term contribute their first-order changes, so

$$
\frac{J(u_\varepsilon) - J(u^*)}{\varepsilon} \longrightarrow \Delta L + \int_s^T L_x \cdot y \, \dd t + \nabla\varphi(x^*(T)) \cdot y(T) .
$$

**The costate removes the integral.** By the two linear equations,

$$
\frac{\dd}{\dd t}(p \cdot y) = \left(-f_x^{\mathsf T} p + L_x\right) \cdot y + p \cdot f_x y = L_x \cdot y .
$$

Therefore the integral equals $p(T)\cdot y(T) - p(s) \cdot y(s) = -\nabla\varphi(x^*(T)) \cdot y(T) - p(s) \cdot \Delta f$. The final terms cancel and the limit is $\Delta L - p(s) \cdot \Delta f$. Since $u^*$ is optimal the limit cannot be negative, so $p(s) \cdot \Delta f - \Delta L \le 0$. This says exactly that $H(x^*(s),p(s),v) \le H(x^*(s),p(s),u^*(s))$. $\blacksquare$

## A check with numbers

Take $\dot x = u$, $x(0) = 2$, $T = 1$ and $J = \tfrac12 x(1)^2 + \tfrac12\int_0^1 u^2 \, \dd t$. Here $H = pu - \tfrac12 u^2$ does not contain $x$, so $p$ is constant and equal to $-x(1)$.

- If $U = \mathbb{R}$, the maximum of $H$ is at $u = p$. Then $x(1) = 2 + p = -p$ gives $p = -1$, so $u = -1$, $x(1) = 1$ and $J = 1$. For comparison, the constant controls $u = 0$ and $u = -2$ both cost $2$.
- If $U = [-\tfrac12, \tfrac12]$, the maximiser is the end point $u = -\tfrac12$. Then $x(1) = 1.5$, $p = -1.5$ and $J = 1.25$. Now $\partial H/\partial u = p - u = -1$ is not zero: with a constrained control one must maximise $H$, not set its derivative to zero.

When $\dot x = u$ and $U = \mathbb{R}^n$, with $L$ differentiable in $u$ too, the maximum condition gives $p = \partial L/\partial u$, and the costate equation becomes $\frac{\dd}{\dd t}\frac{\partial L}{\partial \dot x} = \frac{\partial L}{\partial x}$. This is the [Euler-Lagrange equation](../../analysis/variational-and-asymptotic-methods/euler-lagrange-equation.md).

## Bang-bang control: stopping in least time

A unit mass on a line is pushed by a force $u \in [-1,1]$. With position $x$ and velocity $w$ we have $\dot x = w$, $\dot w = u$, and we want to reach $x = w = 0$ as soon as possible. The end point is now prescribed and $T$ is free, so a wider version of the theorem is needed, which we state without proof. There are a number $p_0 \ge 0$ and a costate $p$, not both zero, such that the principle holds with $H = p \cdot f - p_0 L$; the condition on $p(T)$ disappears, and $H = 0$ along the optimal trajectory.

Here $L = 1$ and $H = p_1 w + p_2 u - p_0$. The costate equations are $\dot p_1 = 0$ and $\dot p_2 = -p_1$, so $p_2$ is a polynomial in $t$ of degree at most one. It is not identically zero: otherwise $p_1 = 0$, then $H = 0$ forces $p_0 = 0$, and all multipliers vanish. So $p_2$ has at most one zero, and maximising $p_2 u$ gives

$$
u = +1 \ \text{ where } p_2 > 0, \qquad u = -1 \ \text{ where } p_2 < 0 .
$$

The force is always at full strength and changes sign at most once. This is called bang-bang control. The last arc must run into the origin with $u = \pm 1$, so it lies on the switching curve $x = -\tfrac12 w|w|$.

![Least-time trajectories in the plane of position and velocity. Each uses full force of one sign until it meets the switching curve, then full force of the other sign.](../../../figures/optimisation/control-and-games/double-integrator-switching.svg)

From rest at $x = 4$, use $u = -1$ until $t = 2$, reaching $x = 2$, $w = -2$, then $u = +1$ until $t = 4$. This can be checked without the theorem. Any admissible motion that starts and ends at rest in time $T$ has $|w(t)| \le \min(t, T-t)$, so it covers at most $T^2/4$. Covering $4$ needs $T \ge 4$, and the bang-bang motion attains this bound.

## Common mistakes

- **Treating the conditions as sufficient.** Take $\dot x = u$, $x(0) = 0$, $U = [-1,1]$ and $J = -x(1)^2$. The control $u = 0$ gives $p = 0$ and $H = 0$ for every $v$, so it satisfies the theorem. Yet its cost $0$ is the worst possible, while $u = 1$ gives $-1$.
- **Assuming that an optimum exists.** If the force in the last example were unbounded, transfer times could be made as small as we like and no least time would exist. The principle says what an optimal control looks like if there is one.
- **Expecting bang-bang behaviour everywhere.** It comes from a Hamiltonian that is affine in $u$ on an interval. If the coefficient of $u$ vanishes for a whole period, the maximum condition says nothing there and further analysis is needed.
- **Mixing sign conventions** between the Hamiltonian and the final condition on $p$.

## Where it leads

The costate plays the part of the multipliers in the [Karush-Kuhn-Tucker conditions](../convex-optimisation/karush-kuhn-tucker-conditions.md), with one multiplier for each instant. The [Hamilton-Jacobi-Bellman equation](hamilton-jacobi-bellman-equation.md) treats all starting points together; where its value function is smooth, $-p(t)$ is its gradient in $x$ at the point $(t, x^*(t))$ of the optimal trajectory. Whether the target can be reached at all is the subject of [controllability](../../control-engineering/state-space-control/controllability-and-observability.md).
