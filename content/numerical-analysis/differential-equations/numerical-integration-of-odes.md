---
id: numerical-analysis/differential-equations/numerical-integration-of-odes
title: Numerical integration of ODEs
summary: Euler and Runge-Kutta schemes for initial value problems, with accuracy and stability.
prerequisites: [numerical-analysis/core-algorithms/root-finding, differential-equations/ordinary-differential-equations/first-order-odes]
tags: [numerical-methods, odes, runge-kutta]
aliases: [integrazione numerica delle equazioni differenziali ordinarie, integrazione numerica delle EDO]
references:
  - title: "Runge–Kutta methods"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Runge%E2%80%93Kutta_methods"
    license: "CC-BY-SA-4.0"
    note: "Runge and Kutta around 1900; stages and weights of RK4; adaptive steps; small stability region of explicit methods and stiffness."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Most differential equations of physics have no solution in closed form, but every one of them says which way to go next. An equation $y' = f(t, y)$ gives the slope of the solution at each point, so a computer can start from a known value and walk: look at the slope, take a small step, look again. The picture to keep in mind is crossing a landscape in fog with a compass that changes its reading from place to place. Two questions decide whether the walk is any good. **Accuracy**: how fast does the error shrink when the steps get smaller? **Stability**: do small errors fade, or do they grow until they swamp the answer? This page derives the basic schemes, compares them on a falling body, and shows why accuracy and stability are separate matters.

## The problem and Euler's method

An **initial value problem** asks for the function $y(t)$ satisfying

$$
\frac{\dd y}{\dd t} = f(t, y), \qquad y(t_0) = y_0 ,
$$

with $f$ and the starting value $y_0$ given. If $y$ is in some unit, $f$ is in that unit per second. A numerical method produces values $y_n \approx y(t_n)$ at the times $t_n = t_0 + nh$, where $h$ is the **step**, in seconds.

Taylor's formula for the exact solution over one step reads

$$
y(t_n + h) = y(t_n) + h\,y'(t_n) + \tfrac12h^2\,y''(\tau), \qquad t_n < \tau < t_n + h .
$$

Replace $y'$ by $f$ and drop the last term. What remains is **Euler's method**:

$$
y_{n+1} = y_n + h\,f(t_n, y_n).
$$

The dropped term, of order $h^2$, is the *local error* made in one step. Reaching a fixed time $t$ takes $(t - t_0)/h$ steps, so the errors pile up to something of order $h^2 \times 1/h = h$. To make this precise, let $e_n = |y_n - y(t_n)|$, let $L$ bound $|\partial f/\partial y|$ and let $M$ bound $|y''|$. One step changes the old error by at most a factor $1 + hL$ and adds a new one:

$$
e_{n+1} \le (1 + hL)\,e_n + \tfrac12Mh^2 .
$$

Starting from $e_0 = 0$ and summing the geometric series, with $(1 + hL)^n \le e^{L(t_n - t_0)}$,

$$
e_n \le \frac{Mh}{2L}\left(e^{L(t_n - t_0)} - 1\right).
$$

The *global error* is proportional to $h$: Euler's method has **order 1**. A method has order $p$ when its global error falls as $h^p$.

## Runge–Kutta methods

Euler uses only the slope at the start of the step, although the slope changes along the way. The **midpoint method** first takes half an Euler step and uses the slope found there:

$$
y_{n+1} = y_n + h\,f\!\left(t_n + \tfrac h2,\ y_n + \tfrac h2 f(t_n, y_n)\right).
$$

Why is this better? Differentiating $y' = f(t, y)$ with the chain rule gives $y'' = f_t + f\,f_y$, where subscripts are partial derivatives. The exact solution is therefore $y + hf + \tfrac12h^2(f_t + f f_y) + O(h^3)$. Expanding the midpoint slope gives $f + \tfrac h2 f_t + \tfrac h2 f f_y + O(h^2)$, and multiplying by $h$ reproduces the same terms. The local error is $O(h^3)$ and the method has order 2.

Combining more slopes cancels more terms. The classical **fourth-order Runge–Kutta method** (RK4) uses four:

$$
\begin{aligned}
k_1 &= f(t_n, y_n), \\
k_2 &= f\!\left(t_n + \tfrac h2,\, y_n + \tfrac h2 k_1\right), \\
k_3 &= f\!\left(t_n + \tfrac h2,\, y_n + \tfrac h2 k_2\right), \\
k_4 &= f\!\left(t_n + h,\, y_n + h k_3\right), \\
y_{n+1} &= y_n + \tfrac h6\,(k_1 + 2k_2 + 2k_3 + k_4).
\end{aligned}
$$

One slope is taken at the start, two in the middle and one at the end; when $f$ depends on $t$ alone, the weights are those of Simpson's rule of [numerical quadrature](../core-algorithms/numerical-quadrature.md). The local error is $O(h^5)$ and the global error $O(h^4)$: halving $h$ costs twice the work and divides the error by about $16$. Such methods were developed around 1900 by Carl Runge and Wilhelm Kutta.

Second-order equations fit the same mould. Newton's equation $m\ddot x = F(x, v, t)$ becomes a system for the pair $(x, v)$, with $\dot x = v$ and $\dot v = F/m$, and all the formulas hold with $y$ and $f$ read as vectors.

## Worked example: falling with air resistance

A skydiver falls from rest with drag proportional to the square of the speed. With terminal speed $v_\text{t} = 50\unit{m/s}$ and $g = 9.81\unit{m/s^2}$,

$$
\frac{\dd v}{\dd t} = g\left(1 - \frac{v^2}{v_\text{t}^2}\right), \qquad v(0) = 0 .
$$

This one can be solved exactly, $v = v_\text{t}\tanh(gt/v_\text{t})$, so the errors can be measured. At $t = 5\unit{s}$ the exact speed is $37.6749\unit{m/s}$.

*Euler by hand*, with $h = 1\unit{s}$. The first slope is $9.81$, so $v_1 = 9.81\unit{m/s}$. There the slope is $9.81(1 - 9.81^2/50^2) = 9.432$, so $v_2 = 19.24\unit{m/s}$, and so on up to $v_5 = 39.58\unit{m/s}$, too fast by $1.91\unit{m/s}$ because each slope is out of date by the end of its step.

*RK4*, first step: $k_1 = 9.8100$, $k_2 = 9.7156$, $k_3 = 9.7174$, $k_4 = 9.4395$, so $v_1 = 9.6859\unit{m/s}$, against the exact $9.6860$.

Errors at $t = 5\unit{s}$, in $\mathrm{m/s}$:

| $h$ | Euler | midpoint | RK4 |
|---|---|---|---|
| $1\unit{s}$ | $1.91$ | $-0.084$ | $-1.1\times10^{-3}$ |
| $0.5\unit{s}$ | $0.92$ | $-0.020$ | $-6.6\times10^{-5}$ |
| $0.25\unit{s}$ | $0.45$ | $-0.0048$ | $-4.0\times10^{-6}$ |

Halving the step divides the errors by about $2$, $4$ and $17$, as orders 1, 2 and 4 predict. RK4 with $h = 1\unit{s}$ evaluates $f$ as many times as Euler with $h = 0.25\unit{s}$, and is four hundred times more accurate.

## Stability and stiffness

Accuracy describes small steps. To see what happens at a finite step, apply Euler to the test equation $y' = -\lambda y$ with a decay rate $\lambda > 0$, in $\mathrm{s^{-1}}$. Each step multiplies $y$ by $1 - h\lambda$. The true solution decays, and the numerical one does only if $|1 - h\lambda| < 1$, that is

$$
h < \frac{2}{\lambda}.
$$

![Left: error at $t = 1$ against the step for $y' = -y$, $y(0) = 1$, on logarithmic axes; Euler (circles), midpoint (triangles) and RK4 (squares) fall along lines of slope 1, 2 and 4. Right: explicit Euler on a decaying solution; with $h\lambda = 0.5$ it decays smoothly, with 1.5 it overshoots but settles, with 2.1 it oscillates and grows.](../../../figures/numerical-analysis/differential-equations/ode-order-and-stability.svg)

The right panel of the figure shows the three regimes. RK4 multiplies by $1 - z + z^2/2 - z^3/6 + z^4/24$ with $z = h\lambda$, which stays below $1$ in size only for $z < 2.785$. Higher order hardly enlarges the stable range.

This hurts in a **stiff** problem, one with very different time scales. If a system has components decaying at $1\unit{s^{-1}}$ and $1000\unit{s^{-1}}$, the fast one is gone after a few milliseconds, yet Euler must keep $h < 0.002\unit{s}$ for ever: more than $5000$ steps to follow ten seconds of slow change. The cure is an *implicit* method such as **backward Euler**, $y_{n+1} = y_n + h\,f(t_{n+1}, y_{n+1})$. On the test equation it multiplies by $1/(1 + h\lambda)$, which is below $1$ for every $h$. The price is that $y_{n+1}$ appears on both sides and must be found by [root finding](../core-algorithms/root-finding.md) at each step.

## Checks, common mistakes and limits

- **Dimensions.** $h f$ has the unit of $y$, and $h\lambda$ is a pure number, so the stability limit can only be of the form $h < \text{number}/\lambda$.
- **Limit** $h \to 0$. The schemes converge to the exact solution, until [rounding errors](../core-algorithms/rounding-errors.md), which accumulate over the growing number of steps, take over. Beyond that point smaller steps make things worse.
- **Always test the step.** Repeat the run with $h/2$ and compare. Adaptive codes do this automatically, using two estimates of different order to choose each step.
- **Mistaking instability for physics.** A zigzag that grows and flips sign every step comes from the method.
- **Trusting order alone.** RK4 assumes a smooth $f$; stepping across a jump, such as a switch being closed, destroys the fourth order.
- **Long conservative motion.** On an orbit followed for many periods these methods slowly gain or lose energy, however smooth the problem.

## Connections

The page builds on [first-order ODEs](../../differential-equations/ordinary-differential-equations/first-order-odes.md); the stability of the *exact* solutions is a different question, treated in [stability of ODE solutions](../../differential-equations/ordinary-differential-equations/stability-of-ode-solutions.md). The energy problem of the last point is solved by [symplectic integrators](symplectic-integrators.md). [Finite difference methods](finite-difference-methods.md) extend the same ideas of order and stability to partial differential equations.
