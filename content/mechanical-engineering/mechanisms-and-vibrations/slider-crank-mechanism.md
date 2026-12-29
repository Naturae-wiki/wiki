---
id: mechanical-engineering/mechanisms-and-vibrations/slider-crank-mechanism
title: "Slider-crank mechanism"
summary: "Position, velocity and acceleration of a piston, and the inertia forces it produces."
prerequisites: [mechanical-engineering/mechanisms-and-vibrations/planar-linkages]
tags: [slider-crank, piston, kinematics, inertia-forces, engine]
aliases: [manovellismo di spinta rotativa, meccanismo biella-manovella, forze d'inerzia del pistone]
references:
  - title: Piston motion equations
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Piston_motion_equations
    license: CC-BY-SA-4.0
    note: "Checked: definitions of rod length, crank radius and angle, and the velocity extreme at 73.1753 degrees for rod 6 and crank 2, reproduced with the formulas here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A piston moves back and forth in a cylinder, and a crankshaft turns. A single bar, the **connecting rod**, joins the two. This is the **slider-crank mechanism**. Engines use it to turn the push of a gas into rotation, and piston pumps and compressors use it the other way round. At first sight the piston seems to move like a point on the crank seen from the side, that is, as a cosine. It does not quite do so. The rod also tilts, and this pulls the piston a little closer to the crankshaft in the middle of the turn. The small correction has large consequences: the acceleration is stronger at one end of the stroke than at the other, and the engine shakes at twice the crank speed.

## Geometry

The crank $OA$ has length $r$ and the rod $AB$ has length $l > r$, both in metres. The piston pin $B$ slides on a line through $O$. This is a [planar linkage](planar-linkages.md) with four links, three hinges and one slider, so its mobility is $3\cdot3 - 2\cdot4 = 1$: the crank angle fixes everything. Let $\theta$ be the crank angle measured from the line $OB$, and $\beta$ the tilt of the rod. The position $x$ is the distance $OB$, positive away from the crankshaft.

The heights of $A$ computed along the crank and along the rod must agree, so $l\sin\beta = r\sin\theta$. With the **rod ratio** $\lambda = r/l$, a pure number,

$$
\sin\beta = \lambda\sin\theta, \qquad
x = r\cos\theta + l\cos\beta = r\cos\theta + l\sqrt{1 - \lambda^2\sin^2\theta} .
$$

At $\theta = 0$ the piston is at **top dead centre** (TDC), $x = l + r$. At $\theta = 180^\circ$ it is at **bottom dead centre** (BDC), $x = l - r$. The stroke is $2r$ and does not depend on the rod.

![Left: a slider-crank with $r = 45$ mm and $l = 150$ mm, to scale, at $\theta = 60$ degrees. Right: velocity and acceleration of the piston over one turn, divided by $r\omega$ and $r\omega^2$. Solid lines: exact, for $r/l = 0.3$. Dashed lines: a very long rod, which gives pure sinusoids. The dot marks the greatest speed, before 90 degrees.](../../../figures/mechanical-engineering/mechanisms-and-vibrations/slider-crank-motion.svg)

## Velocity and acceleration

Let the crank turn at constant angular speed $\omega = \dot\theta$, in $\mathrm{rad/s}$. Write $q = \sqrt{1 - \lambda^2\sin^2\theta} = \cos\beta$. Differentiating $x$ once, with $\dd q/\dd\theta = -\lambda^2\sin\theta\cos\theta/q$ and $l\lambda^2 = r\lambda$,

$$
\dot x = -r\omega\left(\sin\theta + \frac{\lambda\sin\theta\cos\theta}{q}\right)
= -r\omega\,\frac{\sin(\theta + \beta)}{\cos\beta} .
$$

The second form uses $\lambda\sin\theta = \sin\beta$. For the next derivative, the quotient rule on $\sin\theta\cos\theta/q$ gives $[\cos2\theta\,(1 - \lambda^2\sin^2\theta) + \lambda^2\sin^2\theta\cos^2\theta]/q^3$. In the numerator $\cos^2\theta - \cos2\theta = \sin^2\theta$, so

$$
\ddot x = -r\omega^2\left[\cos\theta + \lambda\,\frac{\cos2\theta + \lambda^2\sin^4\theta}{(1 - \lambda^2\sin^2\theta)^{3/2}}\right] .
$$

These expressions are exact. In most machines $\lambda$ is well below $1$. Expanding the square root, $q \approx 1 - \tfrac12\lambda^2\sin^2\theta$, and keeping the lowest order in $\lambda$ beyond the cosine,

$$
\dot x \approx -r\omega\left(\sin\theta + \frac\lambda2\sin2\theta\right), \qquad
\ddot x \approx -r\omega^2\left(\cos\theta + \lambda\cos2\theta\right) .
$$

The first term is the **primary** part, at crank frequency. The second is the **secondary** part, at twice that frequency. It comes from the tilt of the rod: the rod is tilted most at $90^\circ$ and again at $270^\circ$, twice per turn.

At the dead centres the exact and the approximate formulas agree: $\ddot x = -r\omega^2(1 + \lambda)$ at TDC and $+r\omega^2(1 - \lambda)$ at BDC. The first is always the largest acceleration of the cycle. If $\lambda > \tfrac14$ the approximate curve has a shallow dip at BDC, and the greatest outward acceleration occurs before and after it. For $\lambda = 0.30$ the exact curve peaks at about $148^\circ$ and $212^\circ$, but only $1\%$ above its value at BDC.

## Inertia forces

Let $m$ (in $\mathrm{kg}$) be the reciprocating mass: piston, pin and the part of the rod that is treated as moving with the piston. To accelerate it, the rod must push or pull it with an axial force $m\ddot x$. It is convenient to speak of the opposite, the **inertia force**

$$
F_\text{i} = -m\ddot x \approx m r\omega^2(\cos\theta + \lambda\cos2\theta) ,
$$

positive away from the crankshaft. If $F$ is the total axial force on the piston, the sum of $F_\text{i}$ and the gas force (negative when the gas pushes towards the crankshaft), then balance of the pin along and across the cylinder gives

- the force in the rod, $S = F/\cos\beta$, positive in tension;
- the **side thrust** of the piston on the wall, $F\tan\beta$, because the rod is oblique;
- the torque on the crank. With friction neglected, power is conserved, so the torque in the direction of rotation is $F\dot x/\omega = -Fr\sin(\theta+\beta)/\cos\beta$.

At both dead centres $\sin(\theta + \beta) = 0$: no axial force, however large, gives any torque there. A [flywheel](flywheels.md) carries the crank through. Over a full turn at constant speed the inertia force does no net work, since the piston returns with the same kinetic energy.

The inertia force also acts on the engine frame, as a **shaking force** along the cylinder.

## Worked example

Take $r = 45\unit{mm}$, $l = 150\unit{mm}$, $m = 0.50\unit{kg}$ and $6000$ revolutions per minute. Then $\lambda = 0.30$, $\omega = 628.3\unit{rad/s}$, $r\omega = 28.3\unit{m/s}$ and $r\omega^2 = 1.777\times10^4\unit{m/s^2}$.

| $\theta$ | distance from TDC | $\dot x$ | $\ddot x$ | $F_\text{i}$ |
|---|---|---|---|---|
| $0^\circ$ | $0$ | $0$ | $-23\,095\unit{m/s^2}$ | $+11.5\unit{kN}$ |
| $60^\circ$ | $27.7\unit{mm}$ | $-28.3\unit{m/s}$ | $-6223\unit{m/s^2}$ | $+3.1\unit{kN}$ |
| $90^\circ$ | $51.9\unit{mm}$ | $-28.3\unit{m/s}$ | $+5587\unit{m/s^2}$ | $-2.8\unit{kN}$ |
| $180^\circ$ | $90\unit{mm}$ | $0$ | $+12\,436\unit{m/s^2}$ | $-6.2\unit{kN}$ |

At $90^\circ$ the piston has covered $51.9\unit{mm}$, already more than half the stroke. The greatest speed is $29.5\unit{m/s}$ at $\theta = 74.5^\circ$, whereas the *mean* speed over a stroke is $2r\cdot2\cdot100\unit{s^{-1}} = 18\unit{m/s}$.

At TDC, without gas pressure, the rod is in tension with $11.5\unit{kN}$, more than two thousand times the weight of the moving parts ($4.9\unit{N}$). The primary amplitude is $mr\omega^2 = 8.88\unit{kN}$ and the secondary $\lambda mr\omega^2 = 2.66\unit{kN}$. At $60^\circ$, $\beta = 15.1^\circ$, and inertia alone presses the piston on the wall with $837\unit{N}$.

**Quality of the approximation.** For $\lambda = 0.30$ the two-term acceleration differs from the exact one by at most $1.4\%$ of $r\omega^2$, at $90^\circ$. The primary term alone is wrong by $30\%$ of $r\omega^2$ at the dead centres.

## Checks, mistakes and limits

- **Dimensions.** $r\omega^2$ is $\mathrm{m\,s^{-2}}$; $\lambda$ and the trigonometric terms are pure numbers.
- **Limiting case.** For $l \to \infty$, $\lambda \to 0$ and the motion becomes the pure cosine $r\cos\theta$ about a fixed centre.
- **"The piston is fastest at $90^\circ$."** This holds only for the infinite rod. A finite rod moves the maximum before $90^\circ$, but not exactly to the point where rod and crank are perpendicular.
- **Halving the load by halving the speed.** Inertia forces grow with $\omega^2$, so half the speed gives a quarter of the force.
- **Dropping the sign of the rod force.** Near TDC inertia pulls the rod while gas pressure pushes it, so the stress alternates and [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md) matters.
- **Limits.** The rod is not a point mass: replacing it by one mass at each end reproduces its total mass and centre of mass but, in general, not its moment of inertia. Many engines offset the cylinder axis from $O$, which changes the formulas. Real crank speed also fluctuates.

The primary and secondary forces are the starting point for [balancing of machines](balancing-of-machines.md), where several cylinders are arranged so that their forces cancel. The volume swept by the piston enters the [Otto cycle](../../thermodynamics/second-law/otto-cycle.md) and the study of [internal combustion engines](../../energy-engineering/thermal-power-and-refrigeration/internal-combustion-engines.md).
