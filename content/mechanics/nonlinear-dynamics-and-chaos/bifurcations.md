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

A bifurcation is a change in the qualitative structure of a dynamical system as a control parameter passes through a critical value: [fixed points](fixed-points.md) appear or disappear, exchange stability, or give birth to [limit cycles](limit-cycles.md). Bifurcation theory explains why physical systems often switch abruptly between behaviours when a smoothly varied parameter, such as a driving amplitude or a rotation rate, crosses a threshold.

## Local bifurcations and normal forms

Let $\dot{\vec x} = \vec f(\vec x,\mu)$ depend smoothly on a real parameter $\mu$. By the Hartman–Grobman theorem nothing qualitative happens near a hyperbolic fixed point, so a local bifurcation can occur only when an eigenvalue of the Jacobian reaches the imaginary axis. Near such a point the dynamics reduces, by the centre-manifold theorem (stated here without proof), to one or two variables, and a smooth change of variables brings it to a simple **normal form**. The generic one-parameter cases are listed below, with $x$ a real variable and $\mu$ shifted so that the bifurcation is at $\mu = 0$.

- **Saddle-node:** $\dot x = \mu - x^2$. For $\mu > 0$ there are two fixed points $x = \pm\sqrt\mu$, the positive one stable; they merge at $\mu = 0$ and vanish for $\mu < 0$. It occurs when $\partial f/\partial x = 0$ at the fixed point, with $\partial f/\partial\mu\ne 0$ and $\partial^2 f/\partial x^2\ne 0$.
- **Transcritical:** $\dot x = \mu x - x^2$. The fixed points $x = 0$ and $x = \mu$ pass through each other and exchange stability. It is generic when a fixed point is forced to exist for all $\mu$, as an empty population or a zero-amplitude state.
- **Pitchfork:** $\dot x = \mu x - x^3$ (supercritical). For $\mu < 0$ only $x = 0$ exists and is stable; for $\mu > 0$ it is unstable and two stable branches $x = \pm\sqrt\mu$ appear. It is generic in systems with the symmetry $x\to -x$. In the subcritical form $\dot x = \mu x + x^3$ the side branches are unstable and exist for $\mu < 0$.
- **Hopf:** a pair of complex-conjugate eigenvalues crosses the imaginary axis. In complex form $\dot z = (\mu + i\omega)z - |z|^2 z$, with $z = re^{i\phi}$, the amplitude obeys $\dot r = \mu r - r^3$: for $\mu > 0$ a stable limit cycle of radius $\sqrt\mu$ and angular frequency $\omega$ surrounds an unstable focus. The theorem requires the eigenvalues to cross with non-zero speed and the cubic coefficient to be non-zero; if that coefficient has the opposite sign, the Hopf bifurcation is subcritical.

## Supercritical and subcritical: hysteresis

In a supercritical bifurcation the new stable states grow continuously from zero, as $\sqrt\mu$: the transition is smooth and reversible, like a second-order phase transition. In a subcritical one the system loses its stable state with no nearby replacement and jumps to a distant branch, and when the parameter is reversed it does not jump back at the same value. This **hysteresis** is common in buckling structures, lasers and the onset of some fluid instabilities. For maps the same ideas apply, with the unit circle in place of the imaginary axis; an eigenvalue through $-1$ gives a **period-doubling** bifurcation, the route to chaos of the [logistic map](logistic-map.md). Global bifurcations, such as a limit cycle colliding with a saddle (homoclinic bifurcation), are not captured by any local analysis.

## Worked example: bead on a rotating hoop

A bead slides without friction on a circular hoop of radius $R$ spinning at constant angular velocity $\Omega$ about its vertical diameter. With $\theta$ the angle from the bottom, the equation of motion is

$$
\ddot\theta = \sin\theta\left(\Omega^2\cos\theta - \frac{g}{R}\right),
$$

where $g$ is the gravitational acceleration. The bottom $\theta = 0$ is always a fixed point; linearising gives $\ddot\theta = (\Omega^2 - g/R)\,\theta$, so it is stable for $\Omega^2 < g/R$ and unstable above. For $\Omega^2 > g/R$ two new fixed points appear at $\cos\theta^* = g/(R\Omega^2)$, symmetric under $\theta\to-\theta$: a pitchfork bifurcation at $\Omega_c = \sqrt{g/R}$. Without friction the branches are centres; with a little friction they become stable foci. With $R = 0.1\unit{m}$ and $g = 9.81\unit{m/s^2}$, $\Omega_c = \sqrt{98.1}\unit{s^{-1}} = 9.90\unit{rad/s}$. At $\Omega = 15\unit{rad/s}$, $\cos\theta^* = 9.81/(0.1\cdot 225) = 0.436$ and $\theta^* = 64.2^\circ$. **Limiting cases:** as $\Omega\to\Omega_c^+$, $\theta^*\to 0$, with $\theta^{*2}\approx 2(1 - \Omega_c^2/\Omega^2)$, the $\sqrt{\mu}$ growth of the normal form; as $\Omega\to\infty$, $\theta^*\to 90^\circ$ and the bead is flung to the level of the hoop's centre. **Dimensional check:** $g/R$ has dimensions $[T]^{-2}$, like $\Omega^2$.
