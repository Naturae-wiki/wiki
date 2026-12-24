---
id: mechanics/kinematics/fictitious-forces
title: Fictitious forces
summary: The inertial, centrifugal and Coriolis terms that must be added to Newton's second law when it is applied in an accelerating or rotating frame, with Earth-based examples.
prerequisites: [mechanics/kinematics/non-inertial-frames, mechanics/newtonian-dynamics/newtons-laws]
tags: [dynamics, frames, rotation, coriolis]
aliases: [forze apparenti, forze fittizie]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Newton's second law is so useful that we want to keep it even where it does not hold: inside a braking bus, on a turning platform, on the spinning Earth. The price is small. If the frame accelerates, add to the real forces a few extra terms that make up for the frame's own acceleration, and then reason as usual: draw the forces, set them equal to $m\vec a'$, look for equilibrium. The added terms are the **fictitious forces**, also called *inertial forces*. The picture to keep is a passenger thrown forward when the driver brakes. No one pushes the passenger; the bus slows down and the passenger does not. "A force of $-m\vec A$ acts on me" is how that fact looks from inside.

## From acceleration to force

Let $S$ be an inertial frame and $S'$ a frame whose origin has acceleration $\vec A$, in $\mathrm{m/s^2}$, and whose axes turn with angular velocity $\vec\Omega$, in $\mathrm{rad/s}$, both relative to $S$. A particle of mass $m$, in kilograms, has position $\vec r'$, velocity $\vec v'$ and acceleration $\vec a'$ as measured in $S'$. The page on [non-inertial frames](non-inertial-frames.md) derives its acceleration in $S$:

$$
\vec a = \vec a' + \vec A + 2\,\vec\Omega\times\vec v' + \vec\Omega\times(\vec\Omega\times\vec r') + \dot{\vec\Omega}\times\vec r' .
$$

In $S$ [Newton's second law](../newtonian-dynamics/newtons-laws.md) holds, so $\vec F = m\vec a$, where $\vec F$ is the sum of the real forces, in newtons. Multiply the relation by $m$, replace $m\vec a$ by $\vec F$, and move everything except $m\vec a'$ to the side of the force:

$$
m\vec a' = \vec F - m\vec A - 2m\,\vec\Omega\times\vec v' - m\,\vec\Omega\times(\vec\Omega\times\vec r') - m\,\dot{\vec\Omega}\times\vec r' .
$$

This is an exact rewriting of $\vec F = m\vec a$. Nothing has been assumed and nothing new has been added to the physics.

## The four terms

| Force | Expression | Present when |
|---|---|---|
| translational | $-m\vec A$ | the origin accelerates |
| [Coriolis](coriolis-force.md) | $-2m\,\vec\Omega\times\vec v'$ | the frame turns and the body moves in it |
| [centrifugal](centrifugal-force.md) | $-m\,\vec\Omega\times(\vec\Omega\times\vec r') = m\Omega^2\vec r'_\perp$ | the frame turns and the body is off the axis |
| Euler | $-m\,\dot{\vec\Omega}\times\vec r'$ | the rotation changes in rate or direction |

Here $\vec r'_\perp$ is the part of $\vec r'$ perpendicular to the axis, so the centrifugal force points away from the axis. The Coriolis force is perpendicular to $\vec v'$: it bends the path and does no work. The Euler force pushes a rider backwards while a merry-go-round is starting up.

Some sizes help to judge which terms matter:

| Situation | Term | Acceleration |
|---|---|---|
| car braking hard | translational | $8\unit{m/s^2}$ |
| centrifuge, 3000 turns per minute, $0.10\unit{m}$ from the axis | centrifugal | $9.87\times10^3\unit{m/s^2}$, about $1006\,g$ |
| ground at the equator | centrifugal | $0.0339\unit{m/s^2}$, $0.35\,\%$ of $g$ |
| projectile at $100\unit{m/s}$, latitude $45^\circ$ (horizontal part) | Coriolis | $0.0103\unit{m/s^2}$ |

The last one looks negligible, but over $10\unit{s}$ it moves the projectile sideways by $\tfrac12\times0.0103\times10^2 = 0.52\unit{m}$.

## What makes them fictitious

A real force comes from another body, and by the third law that body feels an equal and opposite force. A fictitious force has no source and no such partner: ask "what exerts it?" and there is no answer. It also vanishes when the same motion is described in an inertial frame, which no change of description can do to a real force.

All of them are proportional to the mass of the body, so on their own they give all bodies with the same position and velocity the same acceleration, whatever they are made of. Gravity shares this property, and that is the starting point of the [equivalence principle](../../relativity/foundations-of-general-relativity/equivalence-principle.md).

"Fictitious" does not mean that the effects are imaginary. The passenger's bruise is real; in the inertial description it is caused by the seat in front, which was braking when the passenger met it.

## Worked example: a bead on a rotating rod

A smooth horizontal rod turns about one end at constant $\Omega = 4.0\unit{rad/s}$. A bead of mass $m = 50\unit{g}$ is released at rest relative to the rod, $r_0 = 0.10\unit{m}$ from the axis. The rod is $0.50\unit{m}$ long. How does the bead leave it?

In the frame of the rod the bead can move only along the rod. Weight and the vertical push of the rod cancel. **Along** the rod there is no real force, only the centrifugal one:

$$
m\ddot r = m\Omega^2 r \qquad\Rightarrow\qquad r(t) = r_0\cosh\Omega t .
$$

The solution satisfies $r(0) = r_0$ and $\dot r(0) = 0$. **Across** the rod the bead has no acceleration in this frame, so the sideways push $N$ of the rod balances the Coriolis force: $N = 2m\Omega\dot r$.

Since $\cosh^2x - \sinh^2x = 1$, the speed along the rod is $\dot r = \Omega\sqrt{r^2 - r_0^2}$. At the end, $r = 0.50\unit{m}$:

- time: $\cosh\Omega t = 5$, so $t = 0.573\unit{s}$, during which the rod turns by $131^\circ$;
- speed along the rod: $4.0\sqrt{0.25 - 0.01} = 1.96\unit{m/s}$;
- centrifugal force: $0.050\times16\times0.50 = 0.40\unit{N}$;
- push of the rod: $N = 2\times0.050\times4.0\times1.96 = 0.78\unit{N}$.

![A bead slides without friction on a rod turning at 4 rad/s, drawn at six equally spaced times. From the ground it spirals outwards. From the rod it moves along a straight line, driven by the centrifugal force, while the sideways push of the rod balances the Coriolis force. Dashed arrows are fictitious forces; the solid one is real.](../../../figures/mechanics/kinematics/bead-on-rotating-rod.svg)

## Check from the ground

In the inertial frame the only horizontal force is $N$, perpendicular to the rod. Its torque about the axis must equal the rate of change of the angular momentum $L = m\Omega r^2$:

$$
N r = \frac{\dd}{\dd t}\left(m\Omega r^2\right) = 2m\Omega r\dot r \qquad\Rightarrow\qquad N = 2m\Omega\dot r ,
$$

the same value. The energy accounts differ, and both are right. On the rod, the centrifugal force does the work: $\tfrac12m\Omega^2(r^2 - r_0^2) = 0.096\unit{J}$, equal to $\tfrac12m\dot r^2$. On the ground the bead gains $0.192\unit{J}$, because it also turns faster; all of it is work done by $N$, supplied by whatever keeps the rod turning. Work and kinetic energy depend on the frame.

**Dimensions.** $[m\Omega v'] = [M][T]^{-1}[L][T]^{-1}$ and $[m\Omega^2r'] = [M][T]^{-2}[L]$: both are forces. **Limit.** For $\Omega \to 0$, $\cosh\Omega t \to 1$ and the bead stays where it was put, as it should on a rod at rest.

## Common mistakes

- **Using them in an inertial frame.** From the ground, a car on a bend feels a real inward force and nothing outward. Choose one frame and stay in it.
- **Calling them reactions.** The centrifugal force is not the third-law partner of the centripetal force: that partner acts on another body.
- **Leaving out the Coriolis force** when a body moves in a rotating frame. The centrifugal force alone is enough only for bodies at rest there.
- **Forgetting the sign.** The frame's acceleration is $+\vec A$; the force is $-m\vec A$.

The formula itself belongs to Newtonian mechanics: speeds must be far below that of light, and $\vec\Omega$ and $\vec A$ must be known relative to an inertial frame.

## Connections

The method turns dynamics into statics whenever a body is at rest in the moving frame. The [centrifugal force](centrifugal-force.md) explains effective gravity and the shape of the Earth, the [Coriolis force](coriolis-force.md) the winds, and the [Foucault pendulum](foucault-pendulum.md) shows the rotation of the ground directly. At the [Lagrange points](../gravitation-and-central-forces/lagrange-points.md) the centrifugal force balances the gravity of two bodies, and the Coriolis force decides whether the balance can be stable.
