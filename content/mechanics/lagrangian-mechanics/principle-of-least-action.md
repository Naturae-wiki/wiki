---
id: mechanics/lagrangian-mechanics/principle-of-least-action
title: Principle of least action
summary: The path of a system makes the action integral stationary, yielding the Euler-Lagrange equations.
prerequisites: [mechanics/lagrangian-mechanics/lagranges-equations, analysis/variational-and-asymptotic-methods/euler-lagrange-equation]
tags: [action, lagrangian, variational-principle]
aliases: [principio di minima azione, principio di Hamilton]
references:
  - title: "Action principles"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Action_principles"
    license: "CC-BY-SA-4.0"
    note: "Hamilton's principle with fixed end points and times, stationary rather than least action (minimum or saddle), phase S/ħ of quantum paths."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Newton's laws work instant by instant: given the forces now, they say what happens next. The principle of least action, also called Hamilton's principle, looks at a whole motion at once. Fix where the system is at the start and where it is at the end, imagine every way of getting from one to the other in the given time, and attach to each a single number, the *action*. The motion that really happens is one for which small changes of the path leave this number unchanged. A thrown ball is a good picture: it gains by being high up, where its potential energy is large, but going too high costs a lot of kinetic energy. Its real arc is the best compromise.

## Action and Lagrangian

Describe the system by [generalized coordinates](generalized-coordinates.md) $q=(q_1,\dots,q_n)$. Its **Lagrangian** is $L(q,\dot q,t)=T-V$, the kinetic minus the potential energy, in joules. The **action** of a path $q(t)$ between times $t_1$ and $t_2$ is

$$
S[q]=\int_{t_1}^{t_2}L\big(q(t),\dot q(t),t\big)\,\dd t .
$$

It depends on the whole path, so it is a functional in the sense of the [calculus of variations](../../analysis/variational-and-asymptotic-methods/calculus-of-variations.md). Its dimension is energy times time, $[M][L]^2[T]^{-1}$, the same as angular momentum, and its unit is $\mathrm{J\,s}$.

**Hamilton's principle.** Among all paths with the same end points $q(t_1)$ and $q(t_2)$ and the same times, the actual motion makes the action stationary: $\delta S=0$.

## Equations of motion

Change the path by small amounts $\delta q_i(t)$ that vanish at both ends. The velocities change by $\delta\dot q_i=\dd(\delta q_i)/\dd t$, so to first order

$$
\delta S=\int_{t_1}^{t_2}\sum_i\left(\frac{\partial L}{\partial q_i}\,\delta q_i+\frac{\partial L}{\partial\dot q_i}\,\frac{\dd\,\delta q_i}{\dd t}\right)\dd t .
$$

Integrate the second term by parts:

$$
\delta S=\Big[\sum_i\frac{\partial L}{\partial\dot q_i}\,\delta q_i\Big]_{t_1}^{t_2}+\int_{t_1}^{t_2}\sum_i\left(\frac{\partial L}{\partial q_i}-\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_i}\right)\delta q_i\,\dd t .
$$

The first bracket is zero because the ends are fixed. The $\delta q_i$ are arbitrary and independent, so the integral can vanish for all of them only if each round bracket is zero at every time (the lemma behind this step is proved with the [Euler-Lagrange equation](../../analysis/variational-and-asymptotic-methods/euler-lagrange-equation.md)):

$$
\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q_i}-\frac{\partial L}{\partial q_i}=0,\qquad i=1,\dots,n .
$$

These are [Lagrange's equations](lagranges-equations.md), which [d'Alembert's principle](dalemberts-principle.md) gives when all applied forces come from a potential. For one particle with $L=\tfrac12m\dot x^2-V(x)$ they read $m\ddot x=-\dd V/\dd x$, Newton's second law. The steps can be followed in both directions, so for such systems the principle and the equations say the same thing.

## Worked example: a thrown ball

A ball of mass $m=0.2\unit{kg}$ is thrown straight up and caught at the same height after $\tau=1\unit{s}$. With $g=9.81\unit{m/s^2}$ and no air resistance the true motion is $y=\tfrac12gt(\tau-t)$, which rises to $g\tau^2/8=1.226\unit{m}$. Its velocity is $\dot y=g(\tau/2-t)$, so

$$
\int_0^\tau\tfrac12m\dot y^2\,\dd t=\frac{mg^2\tau^3}{24},\qquad
\int_0^\tau mgy\,\dd t=\frac{mg^2\tau^3}{12},\qquad
S=-\frac{mg^2\tau^3}{24}=-0.802\unit{J\,s}.
$$

Now try other paths with the same ends, $y+\varepsilon\sin(\pi t/\tau)$. The terms linear in $\varepsilon$ cancel, as the principle demands. The potential energy is linear in $y$ and has no quadratic term, so only the kinetic energy contributes at second order:

$$
S(\varepsilon)-S(0)=\tfrac12m\varepsilon^2\frac{\pi^2}{\tau^2}\int_0^\tau\cos^2\frac{\pi t}{\tau}\,\dd t=\frac{m\pi^2}{4\tau}\,\varepsilon^2=(0.4935\unit{J\,s/m^2})\,\varepsilon^2 .
$$

A path that stays too low, $\varepsilon=-0.6\unit{m}$, has $S=-0.624\unit{J\,s}$. One that goes too high, $\varepsilon=0.4\unit{m}$, has $S=-0.723\unit{J\,s}$. A ball simply held at $y=0$ has $S=0$. All are larger than $-0.802\unit{J\,s}$.

![Left: height against time for the true motion of a thrown ball (solid) and two trial paths with the same ends, one too low (dashed) and one too high (dotted), with their actions. Right: change of the action against the size $\varepsilon$ of the variation, for the ball (solid, a minimum) and for a mass on a spring watched for more than half a period (dashed, not a minimum).](../../../figures/mechanics/lagrangian-mechanics/action-of-trial-paths.svg)

## Least, or only stationary?

For the ball the true path is a genuine minimum, because every variation adds a positive kinetic term. This is not general. Take the same mass on a spring of stiffness $k$, with $L=\tfrac12m\dot x^2-\tfrac12kx^2$, and the ends $x(0)=x(\tau)=0$. Staying at rest, $x=0$, is a true motion with $S=0$. For the neighbouring path $\varepsilon\sin(\pi t/\tau)$,

$$
S(\varepsilon)=\frac{m\varepsilon^2}{4}\left(\frac{\pi^2}{\tau}-\omega^2\tau\right),\qquad \omega=\sqrt{\frac km} .
$$

This is positive while $\tau<\pi/\omega$, half a period, and negative beyond it. With $k=3.2\unit{N/m}$, $\omega=4\unit{rad/s}$ and half a period is $0.785\unit{s}$. Over $\tau=1\unit{s}$ the coefficient is $-0.307\unit{J\,s/m^2}$, the falling curve in the figure. Rapid wiggles still raise the action, so the true motion is a saddle, neither a minimum nor a maximum. What the principle requires is $\delta S=0$; "least" is a historical name that is right for short enough times.

The failure appears when neighbouring true motions that leave the same point meet again. For the spring, all motions starting from $x=0$ return there after half a period, whatever their speed. Before that moment the action is a minimum; after it, a cheaper neighbour exists. For the thrown ball such a meeting never happens, because balls thrown together at different speeds separate for good.

## Freedom in the choice of Lagrangian

Different Lagrangians can describe the same motion. Add the total time derivative of any function $F(q,t)$:

$$
L'=L+\frac{\dd F}{\dd t}\quad\Longrightarrow\quad S'=S+F\big(q(t_2),t_2\big)-F\big(q(t_1),t_1\big).
$$

The extra terms depend only on the fixed ends. They are the same for every competing path, so $\delta S'=\delta S$ and the equations of motion do not change. A constant added to $V$ is the simplest case, with $F$ proportional to $t$. This is also why the action has no absolute value: only differences between paths matter.

## Common mistakes and limits

- **Varying the travel time.** All competing paths leave and arrive at the same times. For a free particle that must cover $3\unit{m}$ in $3\unit{s}$, uniform motion is best. With $m=2\unit{kg}$ it has $S=3\unit{J\,s}$, while $x=t^2/3$ (in SI units) has $S=4\unit{J\,s}$. "Faster" is not an option.
- **Using $T+V$.** The sign matters: with $T+V$ the equations would give $m\ddot x=+\dd V/\dd x$.
- **Thinking the ball plans ahead.** The end point is used to pose the question. The resulting equations are local in time and are solved from initial position and velocity as usual.
- **Expecting a unique answer.** Given ends may be joined by several true motions, or none. A spring returns to $x=0$ after half a period whatever its initial speed.
- **Forces without a potential.** Sliding friction does not follow from $\delta S=0$ with $L=T-V$.

## Connections

Because the statement refers to paths and not to axes, it holds in any coordinates, and symmetries of $S$ lead directly to conservation laws through [Noether's theorem](noethers-theorem.md). [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md) is the analogue for light. For fields the integral extends over space as well, with a [Lagrangian density](../classical-field-theory/lagrangian-density.md). The action as a function of its end point leads to the [Hamilton-Jacobi equation](../hamiltonian-mechanics/hamilton-jacobi-equation.md). In quantum mechanics every path contributes a phase $S/\hbar$, and contributions near a stationary path reinforce each other, which is why classical motion follows $\delta S=0$.
