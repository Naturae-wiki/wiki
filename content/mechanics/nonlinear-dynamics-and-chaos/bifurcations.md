---
id: mechanics/nonlinear-dynamics-and-chaos/bifurcations
title: Bifurcations
summary: Qualitative changes in a system's phase portrait as a parameter varies, such as the creation, destruction or change of stability of fixed points and limit cycles, with their normal forms.
prerequisites: [mechanics/nonlinear-dynamics-and-chaos/fixed-points]
tags: [dynamical-systems, bifurcations, stability]
aliases: [biforcazioni]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Press gently down on a plastic ruler held upright. It stays straight, and stays straight, until at a certain force it suddenly bows to one side. The force changed smoothly; the behaviour did not. A **bifurcation is a qualitative change in the motion of a system when a parameter passes a critical value**: [fixed points](fixed-points.md) appear, vanish or swap stability, or an oscillation is born. The useful surprise is that very different systems do this in only a handful of ways, each described by a tiny equation. The picture to keep in mind is a landscape of valleys and hills that slowly deforms: a ball resting in a valley follows it quietly until the valley flattens out or splits, and then must go elsewhere.

## Where bifurcations can happen

Let $\dot x = f(x,\mu)$, where $x$ is the state and $\mu$ a control parameter. A fixed point $x^*(\mu)$ satisfies $f(x^*,\mu) = 0$. It is stable if $\partial f/\partial x < 0$ there and unstable if $\partial f/\partial x > 0$. As long as this derivative is not zero, the implicit function theorem says that the fixed point merely shifts a little when $\mu$ changes, and keeps its stability. Something new can happen locally only when

$$
f = 0 \quad\text{and}\quad \frac{\partial f}{\partial x} = 0 .
$$

With several variables the condition is that an eigenvalue of the Jacobian reaches the imaginary axis. The other directions relax quickly, and the centre-manifold theorem (quoted without proof) says that the slow motion can be followed with one or two variables only.

Shift $x$ and $\mu$ so that the critical point is at $x = 0$, $\mu = 0$, and expand:

$$
\dot x = a\mu + \tfrac12bx^2 + \dots, \qquad a = \frac{\partial f}{\partial\mu}, \quad b = \frac{\partial^2f}{\partial x^2}.
$$

The terms left out are smaller, since $x$ will turn out to be of order $\sqrt{|\mu|}$. If $a$ and $b$ are not zero, rescaling $x$ and $\mu$ turns this into $\dot x = \mu - x^2$. Such a minimal equation is called a **normal form**.

## The standard normal forms

**Saddle-node**, $\dot x = \mu - x^2$. For $\mu > 0$ there are fixed points at $\pm\sqrt\mu$. The derivative is $-2x$, so $+\sqrt\mu$ is stable and $-\sqrt\mu$ unstable. They merge at $\mu = 0$ and are gone for $\mu < 0$. This is the generic way in which equilibria are created or destroyed.

**Transcritical**, $\dot x = \mu x - x^2$. Here $x = 0$ is always a fixed point, as an empty population is. The other is $x = \mu$. The derivative $\mu - 2x$ equals $\mu$ at the first and $-\mu$ at the second, so they exchange stability at $\mu = 0$.

**Pitchfork**, $\dot x = \mu x - x^3$. This is typical of systems with the mirror symmetry $x\to-x$. For $\mu < 0$ only $x = 0$ exists, and it is stable. For $\mu > 0$ it is unstable, and two states $\pm\sqrt\mu$ appear, with derivative $\mu - 3\mu = -2\mu < 0$: stable.

**Hopf**. A complex pair of eigenvalues $\mu\pm i\omega$ crosses the imaginary axis. In polar form $\dot r = \mu r - r^3$, $\dot\phi = \omega$. The radial equation is a pitchfork restricted to $r\ge0$, so for $\mu > 0$ a stable [limit cycle](limit-cycles.md) of radius $\sqrt\mu$ surrounds an unstable focus.

![Bifurcation diagrams: the fixed states plotted against the parameter, solid where stable and dashed where unstable. Arrows show how the state moves. Bottom left: in the subcritical case the state jumps up at $\mu = 0$ but drops back only at $\mu = -1/4$. Bottom right: rest angles of the bead for $R = 0.1$ m, with the worked example at 15 rad/s marked.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/bifurcation-diagrams.svg)

## Soft and hard transitions

The pitchfork and Hopf forms above are **supercritical**: the new states grow continuously from zero as $\sqrt\mu$. Reverse the parameter and the system retraces its path, as in a continuous phase transition.

If the cubic term has the opposite sign the bifurcation is **subcritical**. The side branches are then unstable and exist before the critical point, so at $\mu = 0$ the state loses stability with nothing nearby to catch it. A higher-order term usually limits the growth:

$$
\dot x = \mu x + x^3 - x^5 .
$$

Non-zero fixed points obey $\mu = x^4 - x^2$, so $x^2 = \tfrac12\left(1\pm\sqrt{1 + 4\mu}\right)$, and they exist only for $\mu\ge-\tfrac14$. Increase $\mu$ slowly from $-0.5$. The state stays at $x = 0$ until $\mu = 0$, then jumps to $|x| = 1$. Now decrease $\mu$. The state remains on the outer branch, past $\mu = 0$, down to $\mu = -\tfrac14$, where $|x| = 1/\sqrt2 = 0.71$, and only there does it drop to zero. Between $-\tfrac14$ and $0$ the state depends on history. This is **hysteresis**.

## Slowing down as a warning

Near a bifurcation the restoring rate goes to zero, so recovery from a disturbance becomes slow. In the saddle-node form the rate at the stable point is $2\sqrt\mu$, giving a relaxation time $1/(2\sqrt\mu)$. Even after the fixed points have vanished, their ghost holds the state back. For $\mu < 0$ the time needed to pass through is

$$
t = \int_{-\infty}^{\infty}\frac{\dd x}{|\mu| + x^2} = \frac{\pi}{\sqrt{|\mu|}} .
$$

In these dimensionless units $\mu = -0.01$ gives $t = 31$, and $\mu = -0.0001$ gives $t = 314$. A system can appear settled long after its equilibrium has gone.

## Worked example: bead on a rotating hoop

A bead slides without friction on a circular hoop of radius $R$ that turns at constant angular velocity $\Omega$ about its vertical diameter. Let $\theta$ be the angle from the bottom, and work in the frame of the hoop. Along the hoop, gravity contributes $-g\sin\theta$. The [centrifugal](../kinematics/centrifugal-force.md) term $\Omega^2R\sin\theta$ points away from the axis, and its component along the hoop is $\Omega^2R\sin\theta\cos\theta$. Dividing by $R$,

$$
\ddot\theta = \sin\theta\left(\Omega^2\cos\theta - \frac gR\right).
$$

The mass has cancelled. The bottom, $\theta = 0$, is always a fixed point. Close to it $\ddot\theta\approx(\Omega^2 - g/R)\,\theta$, so it is stable while $\Omega < \Omega_c = \sqrt{g/R}$ and unstable beyond. For $\Omega > \Omega_c$ the bracket can vanish, which gives two new rest positions $\pm\theta^*$ with

$$
\cos\theta^* = \frac{g}{R\Omega^2} = \frac{\Omega_c^2}{\Omega^2} .
$$

This is a supercritical pitchfork, and the symmetry behind it is $\theta\to-\theta$. Without friction the bead oscillates about $\pm\theta^*$; with a little friction it settles there.

**Numbers.** For $R = 0.1\unit{m}$ and $g = 9.81\unit{m/s^2}$, $\Omega_c = \sqrt{98.1}\unit{s^{-1}} = 9.90\unit{rad/s}$, about $95$ turns per minute. At $\Omega = 15\unit{rad/s}$, $\cos\theta^* = 98.1/225 = 0.436$ and $\theta^* = 64.2^\circ$. At $10\unit{rad/s}$, only one per cent above critical, the angle is already $11.2^\circ$: a square root rises steeply at first.

**Checks.** $g/R$ has dimensions $[T]^{-2}$, like $\Omega^2$. Just above threshold $1 - \theta^{*2}/2\approx\Omega_c^2/\Omega^2$, so $\theta^*\approx\sqrt{2(1 - \Omega_c^2/\Omega^2)}$, the $\sqrt\mu$ law. For $\Omega\to\infty$, $\theta^*\to90^\circ$, level with the centre of the hoop.

## Common mistakes and limits

- **Mixing up two kinds of plot.** A bifurcation diagram shows states against a parameter. It is not a phase portrait, and the system does not move along its branches unless someone turns the knob.
- **Expecting a perfect pitchfork.** A slight asymmetry, such as an axis that passes slightly to one side of the centre of the hoop, breaks it into one smooth branch and a separate saddle-node.
- **Looking only at fixed points.** *Global* bifurcations, such as a limit cycle running into a saddle, need not show up in the eigenvalues of any fixed point.
- **Using the same rule for maps.** For iterated maps the critical boundary is the unit circle. An eigenvalue passing through $-1$ gives **period doubling**, which has no counterpart at a fixed point of a flow.

## Connections

The method rests on the linearisation of [fixed points](fixed-points.md). Repeated period doubling leads to chaos in the [logistic map](logistic-map.md), a pitchfork starts the convection in the [Lorenz system](lorenz-system.md), and folds with hysteresis bend the resonance curve of the [Duffing oscillator](duffing-oscillator.md).
