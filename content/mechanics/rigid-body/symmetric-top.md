---
id: mechanics/rigid-body/symmetric-top
title: Symmetric top
summary: A rigid body with two equal principal moments spinning under gravity or torque-free.
prerequisites: [mechanics/rigid-body/eulers-equations, mechanics/rigid-body/euler-angles]
tags: [rigid-body, rotation, top]
aliases: [trottola simmetrica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Why does a spinning top stand on its tip when the same top, at rest, falls over at once? The equations of a general rigid body are hard to solve, but a body that looks the same after turning about its axis is much simpler. Its symmetry, together with that of gravity about the vertical, provides two extra conserved quantities. With them, the whole three-dimensional motion reduces to one question: how does the tilt of the axis move back and forth in an energy valley? The rest, the turning about the vertical and the spin, follows from the tilt.

## What counts as a symmetric top

A **symmetric top** is a rigid body with two equal [principal moments](principal-axes-of-inertia.md), $I_1 = I_2$, in $\mathrm{kg\,m^2}$, and a third one, $I_3$, about the **figure axis**. Any body of revolution qualifies. So does a uniform prism with a square base: only the moments matter, not the exact shape. If $I_3 < I_1$ the body is elongated, or *prolate*, like a pencil; if $I_3 > I_1$ it is flattened, or *oblate*, like a coin.

The orientation is given by the [Euler angles](euler-angles.md): $\theta$ is the angle between the figure axis and a fixed $z$ axis, $\phi$ measures the turning of the figure axis about $z$ and $\psi$ the turning of the body about the figure axis. In all that follows

$$
\omega_3 = \dot\psi + \dot\phi\cos\theta
$$

is the component of the angular velocity along the figure axis, in $\mathrm{rad/s}$.

## The Lagrangian of a heavy top

Let the top turn about a fixed tip. Its mass is $M$, its center of mass lies at distance $l$ from the tip on the figure axis, $z$ points up, and $g = 9.81\unit{m/s^2}$. The moments are taken about the *tip*, so $I_1$ includes the term $Ml^2$ of the [parallel axis theorem](parallel-axis-theorem.md). Subtracting the potential energy $Mgl\cos\theta$ from the kinetic energy found with the Euler angles,

$$
\mathcal L = \tfrac12 I_1\left(\dot\theta^2 + \dot\phi^2\sin^2\theta\right) + \tfrac12 I_3\left(\dot\psi + \dot\phi\cos\theta\right)^2 - Mgl\cos\theta .
$$

The angles $\phi$ and $\psi$ do not appear, only their rates. They are [cyclic coordinates](../lagrangian-mechanics/cyclic-coordinates.md), and their conjugate momenta are constant:

$$
p_\psi = \frac{\partial\mathcal L}{\partial\dot\psi} = I_3\omega_3, \qquad
p_\phi = \frac{\partial\mathcal L}{\partial\dot\phi} = I_1\dot\phi\sin^2\theta + I_3\omega_3\cos\theta .
$$

Both are components of the angular momentum about the tip, in $\mathrm{kg\,m^2/s}$: $p_\psi$ along the figure axis, $p_\phi$ along the vertical. There is a direct reason why they are conserved. The torque of the weight is perpendicular to both the vertical and the figure axis, so it has no component along either. For the vertical, which is fixed, that is enough. The figure axis moves, and there the equality $I_1 = I_2$ is needed too: it removes the term $(I_1 - I_2)\,\omega_1\omega_2$ from [Euler's equation](eulers-equations.md) for $I_3\dot\omega_3$. In particular $\omega_3$ is constant even while the top nods.

## Reduction to one dimension

Solve the second relation for the rate of turning about the vertical:

$$
\dot\phi = \frac{p_\phi - p_\psi\cos\theta}{I_1\sin^2\theta} .
$$

The energy $E$ is also conserved, and it contains the constant piece $p_\psi^2/(2I_3)$. Take that away and insert $\dot\phi$:

$$
E' = E - \frac{p_\psi^2}{2I_3} = \tfrac12 I_1\dot\theta^2 + V_\text{eff}(\theta), \qquad
V_\text{eff}(\theta) = \frac{(p_\phi - p_\psi\cos\theta)^2}{2I_1\sin^2\theta} + Mgl\cos\theta .
$$

This is the energy of a particle moving in one dimension, exactly as with the [effective potential](../gravitation-and-central-forces/effective-potential.md) of an orbit. Gravity alone would push $\theta$ towards larger tilt. The first term, the kinetic energy of the sideways motion, grows without limit near $\theta = 0$ and $\theta = \pi$ (unless $p_\phi = \pm p_\psi$) and builds a valley. The tilt moves between the two angles where $V_\text{eff} = E'$. This is the answer to the opening question. To lean further, the axis must swing sideways, since $p_\phi$ is fixed, and the energy available runs out.

## Worked example: a top released at rest

A toy top has $M = 0.10\unit{kg}$, $l = 5.0\unit{cm}$, $I_3 = 8.0\times10^{-5}$ and $I_1 = 3.0\times10^{-4}\unit{kg\,m^2}$, so $Mgl = 0.0490\unit{J}$. It spins at $\omega_3 = 120\unit{rad/s}$ about its axis, which is held at $\theta_0 = 30^\circ$ and then let go. How far does it tilt?

At the start $\dot\phi = \dot\theta = 0$, so $p_\phi = p_\psi\cos\theta_0$ and $E' = Mgl\cos\theta_0 = 42.5\unit{mJ}$. With $u = \cos\theta$ and $u_0 = \cos\theta_0$, the condition $V_\text{eff} = E'$ is

$$
\frac{p_\psi^2(u_0 - u)^2}{2I_1(1 - u^2)} = Mgl\,(u_0 - u) .
$$

One solution is the start, $u = u_0$. Dividing by $u_0 - u$ leaves

$$
a\,(u_0 - u) = 1 - u^2, \qquad a = \frac{p_\psi^2}{2I_1Mgl} .
$$

Here $p_\psi = 9.6\times10^{-3}\unit{kg\,m^2/s}$ and $a = 3.13$. The root between $-1$ and $1$ is $u = \frac12\left(a - \sqrt{a^2 - 4(au_0 - 1)}\right) = 0.706$, so $\theta = 45.1^\circ$. The axis sinks by $15^\circ$, comes back up to $30^\circ$, and repeats.

![Left: a heavy top on its tip, with the tilt $\theta$, the turning about the vertical $\dot\phi$, the turning about the figure axis $\dot\psi$, and the weight acting at distance $l$ from the tip. Right: effective potential of the top in the example. Its energy (dashed line) meets the curve at $30^\circ$ and $45.1^\circ$, and the tilt oscillates between these angles. Gravity alone (dotted) has no valley.](../../../figures/mechanics/rigid-body/symmetric-top-effective-potential.svg)

**Check.** At the lowest point the potential energy has dropped by $0.0490\,(0.866 - 0.706) = 7.9\unit{mJ}$. There $\dot\phi = p_\psi(u_0 - u)/[I_1(1 - u^2)] = 10.2\unit{rad/s}$, and the sideways kinetic energy $\frac12I_1\dot\phi^2\sin^2\theta$ is also $7.9\unit{mJ}$. A larger spin makes $a$ larger and the dip smaller: at $200\unit{rad/s}$ the same top sinks only to $33.9^\circ$. **Limit:** without spin $a = 0$, the condition becomes $1 - u^2 = 0$, and the axis falls all the way to $u = -1$, hanging straight down (if the table does not get in the way).

## The free symmetric top

Without a torque, for instance for a body in free fall with moments taken about its center of mass, $\vec L$ is constant. Choose $z$ along it. Then $p_\phi = L$, and the component along the figure axis is $L\cos\theta = p_\psi$, a constant. So $\theta$ is constant as well. The formula for $\dot\phi$ gives $L(1 - \cos^2\theta)/(I_1\sin^2\theta)$, and $\dot\psi = \omega_3 - \dot\phi\cos\theta$ with $\omega_3 = L\cos\theta/I_3$. Hence

$$
\dot\phi = \frac{L}{I_1}, \qquad \dot\psi = L\cos\theta\left(\frac{1}{I_3} - \frac{1}{I_1}\right) .
$$

The figure axis moves on a cone around $\vec L$ at a steady rate, and the body turns about its axis at another. Since $\vec\omega = \dot\phi\,\vers{z} + \dot\psi\,\vers{x}_3$, the angular velocity, $\vec L$ and the figure axis always lie in one plane. For an oblate body $\dot\psi$ is negative: the two turns have opposite senses.

**Example.** For $I_1 = 2\unit{kg\,m^2}$, $I_3 = 1\unit{kg\,m^2}$, $L = 4\unit{kg\,m^2/s}$ and $\theta = 60^\circ$ the results are $\dot\phi = 2\unit{rad/s}$ and $\dot\psi = 1\unit{rad/s}$, with $\omega_3 = 2\unit{rad/s}$. The energy is $K = L^2\sin^2\theta/(2I_1) + L^2\cos^2\theta/(2I_3) = 3 + 2 = 5\unit{J}$.

## Common mistakes and limits

- **Confusing $\omega_3$ with $\dot\psi$.** The conserved one is $\omega_3$. In the worked example $\dot\psi$ is $120\unit{rad/s}$ at the top of the motion and $113\unit{rad/s}$ at the bottom.
- **Mixing reference points.** For a top on its tip use moments about the tip; for a free body, about the center of mass. The first $I_1$ is larger by $Ml^2$.
- **A tip that slides.** On a smooth table the tip is not fixed, and the kinetic energy has a different form.
- **Friction.** It slowly reduces $\omega_3$, and rolling and sliding of a rounded tip can even raise the axis, as in the *tippe top*.

## Connections

The [energy diagram](../work-and-energy/energy-diagrams.md) above is the starting point for [precession and nutation](precession-and-nutation.md), which studies the bottom of the valley and the motion around it. The free case is treated geometrically in [torque-free rigid body](torque-free-rigid-body.md) and through [Euler's equations](eulers-equations.md). With three conserved quantities for three angles, the heavy symmetric top is a classic example of an [integrable system](../integrable-systems-and-perturbations/integrable-systems.md).
