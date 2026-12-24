---
id: mechanics/hamiltonian-mechanics/action-angle-variables
title: Action-angle variables
summary: Canonical coordinates in which integrable motion is uniform rotation on tori.
prerequisites: [mechanics/hamiltonian-mechanics/hamilton-jacobi-equation]
tags: [action-angle, integrable-systems, hamiltonian]
aliases: [variabili azione-angolo]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Many motions repeat: a pendulum swings, a planet goes round, a molecule vibrates. For these, positions and momenta are awkward labels, because both change all the time. Action-angle variables describe the same motion with one number that says *which* orbit the system is on, the action, and one that says *where* on the orbit it is, the angle. The action stays constant and the angle grows at a steady rate. The picture to keep in mind is a clock: however unevenly the pendulum moves, its hand turns uniformly. The frequency of the motion then follows from the energy alone, without solving the equations of motion.

## Definition for one degree of freedom

Let $H(q,p)$ be a time-independent Hamiltonian, in joules, and suppose that the orbit of energy $E$ is a closed curve in the $(q,p)$ plane. The **action variable** is the area enclosed by this curve divided by $2\pi$:

$$
J=\frac1{2\pi}\oint p\,\dd q ,
$$

with the integral taken in the direction of the motion. It is measured in $\mathrm{J\,s}$. Some books leave out the factor $1/2\pi$; their "angle" then grows by $1$ per cycle instead of $2\pi$. In a region filled with such orbits, $J$ increases with $E$ if the orbits of higher energy lie outside those of lower energy. The relation can then be inverted to give the energy as a function $H(J)$.

The **angle** comes from the characteristic function of the [Hamilton-Jacobi equation](hamilton-jacobi-equation.md), $W(q,J)=\int^qp\,\dd q'$, in which $p(q',E)$ is found from $H=E$ and $E$ is written as $H(J)$. Used as a [generating function](generating-functions.md) of the second type, with $J$ as the new momentum, it gives

$$
\theta=\frac{\partial W}{\partial J} .
$$

## Why the angle turns uniformly

The transformation does not depend on time, so the new Hamiltonian is just $H(J)$. Hamilton's equations for the pair $(\theta,J)$ are

$$
\dot J=-\frac{\partial H}{\partial\theta}=0,\qquad \dot\theta=\frac{\dd H}{\dd J}=\omega(J) .
$$

The action is constant and the angle grows linearly in time. It remains to see that $\theta$ really is an angle. Over one cycle it changes by

$$
\Delta\theta=\oint\frac{\partial}{\partial q}\frac{\partial W}{\partial J}\,\dd q=\frac{\dd}{\dd J}\oint\frac{\partial W}{\partial q}\,\dd q=\frac{\dd}{\dd J}\oint p\,\dd q=\frac{\dd}{\dd J}(2\pi J)=2\pi .
$$

So $\omega$ is the angular frequency and the period is $T=2\pi/\omega$. The factor $1/2\pi$ in the definition was chosen for this.

**An independent check.** Differentiate the definition of $J$ with respect to the energy. (The moving end points contribute nothing, since $p=0$ there.) At fixed $q$, $\partial p/\partial E=1/(\partial H/\partial p)=1/\dot q$, so

$$
\frac{\dd J}{\dd E}=\frac1{2\pi}\oint\frac{\dd q}{\dot q}=\frac{T}{2\pi}=\frac1\omega .
$$

This is the same result without any canonical transformation: the area of the orbit grows with energy at a rate equal to the period.

## Two simple examples

**Harmonic oscillator.** The curve $p^2/2m+\tfrac12m\omega_0^2q^2=E$ is an ellipse with semi-axes $\sqrt{2mE}$ and $\sqrt{2E/(m\omega_0^2)}$. Its area is $2\pi E/\omega_0$, so

$$
J=\frac E{\omega_0},\qquad H=\omega_0J,\qquad \omega=\omega_0 .
$$

The frequency is the same on every orbit. Solving for the original variables gives $q=\sqrt{2J/(m\omega_0)}\,\sin\theta$ and $p=\sqrt{2m\omega_0J}\,\cos\theta$. For $E=0.1\unit J$ and $\omega_0=2\unit{rad/s}$, $J=0.05\unit{J\,s}$.

**Particle in a box.** A particle of mass $m$ bounces elastically between walls a distance $a$ apart. Over a cycle, $\oint p\,\dd q=2pa$, so $J=pa/\pi$ and $H=\pi^2J^2/(2ma^2)$. Therefore $\omega=\pi^2J/(ma^2)=\pi v/a$. For $a=1\unit m$ and $v=2\unit{m/s}$, $\omega=2\pi\unit{rad/s}$ and $T=1\unit s$, as expected from $2a/v$. Here the frequency grows with the action.

## Worked example: a pendulum swinging to 90 degrees

A pendulum of mass $m$ on a light rod of length $\ell$ has, with $q$ the angle from the vertical, $H=p^2/(2m\ell^2)+mg\ell(1-\cos q)$. Set $\omega_0=\sqrt{g/\ell}$ and $k^2=E/(2mg\ell)$. For swinging motion, $k<1$, the area integral can be expressed with the complete elliptic integrals $K(k)$ and $\mathcal E(k)$:

$$
J=\frac{8m\ell^2\omega_0}{\pi}\left[\mathcal E(k)-(1-k^2)K(k)\right],\qquad \omega=\frac{\pi\,\omega_0}{2K(k)} .
$$

Take $m=1\unit{kg}$, $\ell=1\unit m$, $g=9.81\unit{m/s^2}$, and release the pendulum from rest at $90^\circ$. Then $E=mg\ell=9.81\unit J$ and $k^2=\tfrac12$, for which $K=1.8541$ and $\mathcal E=1.3506$. With $\omega_0=3.132\unit{rad/s}$:

- $J=\frac8\pi\times3.132\times(1.3506-0.9270)=3.38\unit{J\,s}$;
- $\omega=0.847\,\omega_0=2.65\unit{rad/s}$, so $T=2.37\unit s$, against $2.01\unit s$ for small swings.

This is orbit B in the figure, which uses units with $m=\ell=g=1$. The graph on the right is worth remembering: the slope of $H(J)$ is the frequency. For small $J$ it is that of a harmonic oscillator, and it falls as the swings grow. At the dotted separatrix, on which the pendulum takes an infinite time to reach the top, the slope vanishes. The period itself is derived in [large-amplitude pendulum](../oscillations/large-amplitude-pendulum.md).

![Action and frequency of a pendulum, with mass, length and g equal to 1. Left: three closed orbits A, B, C inside the separatrix; the shaded area inside B is 2π times its action. Right: energy against action. The slope at each point is the angular frequency of that orbit; it falls from 1 for small swings, where the curve follows the dashed line H = J of a harmonic oscillator, towards 0 at the separatrix.](../../../figures/mechanics/hamiltonian-mechanics/pendulum-action-frequency.svg)

## Several degrees of freedom

When the motion separates into $n$ oscillating parts, each has its own action and angle. More generally, the bounded motions of an [integrable system](../integrable-systems-and-perturbations/integrable-systems.md) lie on $n$-dimensional tori in phase space. On a torus one can draw $n$ independent closed paths $C_k$, and

$$
J_k=\frac1{2\pi}\oint_{C_k}\sum_ip_i\,\dd q_i,\qquad \dot\theta_k=\omega_k(J)=\frac{\partial H}{\partial J_k} .
$$

The path $C_k$ need not be an orbit. It only has to go once round the torus in the $k$-th way.

**Kepler problem.** For an attractive potential energy $-\kappa/r$ in a plane, the radial and angular actions are $J_r$ and $J_\varphi=L$, the angular momentum (taken positive). The radial integral, quoted here without calculation, leads to $H=-m\kappa^2/\big(2(J_r+L)^2\big)$. Only the sum of the actions appears, so $\omega_r=\omega_\varphi$, and every bounded orbit closes after one turn. Since $E=-\kappa/2a$, with $a$ the semi-major axis, $J_r+L=\sqrt{m\kappa a}$ and

$$
\omega=\frac{m\kappa^2}{(J_r+L)^3}=\sqrt{\frac{\kappa}{ma^3}} ,
$$

which is [Kepler's third law](../gravitation-and-central-forces/keplers-laws.md).

## Common mistakes and limits

- **Taking $\theta$ for a geometrical angle.** For the pendulum, $\theta$ is not the angle of the rod. It is a uniform clock, equal to $2\pi$ times the elapsed fraction of the period.
- **Using $E=\omega J$ for every system.** This holds for the harmonic oscillator. In general $\omega=\dd H/\dd J$; in the box, $\omega J=2E$.
- **Crossing a separatrix.** Swinging and rotating pendulums need separate sets of action-angle variables, because the closed curves are of different kinds.
- **Applying them to chaotic motion.** Without tori there are no global action variables.

**Dimensional check.** $\dd H/\dd J$ is an energy divided by an action, $[T]^{-1}$, as a frequency must be.

## Connections

This page rests on the [Hamilton-Jacobi equation](hamilton-jacobi-equation.md). The action is the quantity that survives slow changes of the system, as explained in [adiabatic invariants](adiabatic-invariants.md). Action-angle variables are also the starting point of [canonical perturbation theory](../integrable-systems-and-perturbations/canonical-perturbation-theory.md). In the old quantum theory it was $J$ that was restricted to multiples of $\hbar$, and the [WKB approximation](../../analysis/variational-and-asymptotic-methods/wkb-approximation.md) gives the modern form of that rule.
