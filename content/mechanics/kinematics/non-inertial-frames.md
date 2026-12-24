---
id: mechanics/kinematics/non-inertial-frames
title: Non-inertial frames
summary: Frames that accelerate or rotate relative to an inertial frame; the acceleration of a particle measured in them differs from the inertial one by extra terms, derived here.
prerequisites: [mechanics/kinematics/relative-motion, mechanics/kinematics/angular-velocity-vector]
tags: [kinematics, frames, rotation]
aliases: [sistemi di riferimento non inerziali]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
When a train pulls out of the station, a suitcase with good wheels rolls towards the back of the carriage. Nothing pushed it. Seen from the platform it stayed almost where it was while the train moved off. Seen from inside, a body with practically no net force on it started to accelerate, which Newton's first law does not allow. The train is a **non-inertial frame**. The picture to keep is just this: the odd acceleration belongs to the frame, not to the suitcase, and it is the same for everything that is left free. This page finds the acceleration measured in such a frame, first when the frame moves in a straight line and then in general, and asks how nearly inertial the ground under our feet is.

## Definition

An **inertial frame** is one in which a particle with no net force on it moves with constant velocity (see [reference frames](reference-frames.md)). A frame $S'$ is **non-inertial** if it accelerates or rotates relative to an inertial frame $S$. The motion of $S'$ is described by two vectors:

- $\vec A$, the acceleration of its origin $O'$ relative to $S$, in $\mathrm{m/s^2}$;
- $\vec\Omega$, the [angular velocity](angular-velocity-vector.md) of its axes relative to $S$, in $\mathrm{rad/s}$.

The frame is inertial when both vanish at all times. A constant velocity of the origin does no harm, since it leaves accelerations unchanged, as the [Galilean transformations](galilean-transformations.md) show.

## A frame that accelerates in a straight line

Let $\vec\Omega = 0$, so that the axes stay parallel. From [relative motion](relative-motion.md), the acceleration $\vec a$ of a particle in $S$ and the acceleration $\vec a'$ in $S'$ are related by $\vec a = \vec A + \vec a'$. In the inertial frame Newton's second law gives $\vec a = \vec F/m$, where $\vec F$ is the sum of the real forces, in newtons, and $m$ the mass, in kilograms. Hence

$$
\vec a' = \frac{\vec F}{m} - \vec A .
$$

A free body, with $\vec F = 0$, accelerates at $-\vec A$ whatever its mass. When the only force is gravity, $\vec F = m\vec g$ and

$$
\vec a' = \vec g - \vec A = \vec g' .
$$

Inside the frame everything happens as if gravity had a new strength and a new direction, $\vec g'$. Multiplied by the mass, the term $-m\vec A$ can be handled as an extra force; that point of view is developed in [fictitious forces](fictitious-forces.md).

## Worked example: a ball dropped in a train

A carriage accelerates forwards at $A = 3.0\unit{m/s^2}$. At the instant when its speed is $3.0\unit{m/s}$, a ball is released from rest relative to the carriage, $2.0\unit{m}$ above the floor.

**From the ground** the ball is a projectile with horizontal velocity $3.0\unit{m/s}$. It falls for $t = \sqrt{2\times2.0/9.81} = 0.639\unit{s}$ and travels $3.0\times0.639 = 1.92\unit{m}$. In the same time the carriage advances $1.92 + \tfrac12\times3.0\times0.639^2 = 1.92 + 0.61 = 2.53\unit{m}$. The ball lands $0.61\unit{m}$ behind the point of the floor that was below it at release.

**From inside**, $\vec a'$ has a component $-A$ backwards and $-g$ downwards. Both are constant and the ball starts from rest, so it moves in a straight line, tilted from the vertical by

$$
\delta = \arctan\frac Ag = \arctan\frac{3.0}{9.81} = 17.0^\circ ,
$$

with $g' = \sqrt{g^2 + A^2} = 10.26\unit{m/s^2}$. The backward shift is $2.0\tan\delta = 0.61\unit{m}$, the same as before. A lamp hanging at rest in the carriage settles along the same direction: its cord must supply an upward acceleration that balances $g$ and a forward one equal to $A$. An angle read inside the carriage is therefore enough to measure $A$.

![A ball dropped in a carriage that accelerates at $3\unit{m/s^2}$, drawn at equal time intervals. From the ground it follows a parabola while the carriage gains on it. From inside it moves in a straight line, tilted by $17^\circ$ like the hanging lamp. The crosses mark the point of the floor below the release point; the ball lands 0.61 m behind it in both descriptions.](../../../figures/mechanics/kinematics/accelerating-carriage-drop.svg)

## Worked example: scales in a lift

A person of mass $70\unit{kg}$ stands on a scale in a lift that accelerates upwards at $2.0\unit{m/s^2}$. In the frame of the lift the person is at rest, $a' = 0$. The scale pushes up with a force $N$ and gravity pulls down with $mg$, so $0 = (N - mg)/m - A$ and

$$
N = m(g + A) = 70\times11.81 = 827\unit{N} ,
$$

against $687\unit{N}$ at rest. The same reading follows in the building's frame, where the person accelerates at $a = A$. If the lift falls freely, its upward acceleration is $A = -g$, so $N = 0$ and the person floats. Astronauts in orbit float for this reason and not because gravity is absent.

## The general case

Now let the axes turn as well. The rate of change of a vector $\vec Q$ seen from $S$ is the rate measured in $S'$ plus the rate at which $\vec Q$ is carried round by the turning axes:

$$
\left(\frac{\dd\vec Q}{\dd t}\right)_S = \left(\frac{\dd\vec Q}{\dd t}\right)_{S'} + \vec\Omega\times\vec Q .
$$

The rule is derived in [rotating reference frames](rotating-reference-frames.md). Write $\vec r = \vec R + \vec r'$, with $\vec R$ the position of $O'$ in $S$ and $\vec r'$ the position of the particle measured from $O'$, and let $\vec V = \dd\vec R/\dd t$. Then

$$
\vec v = \vec V + \vec v' + \vec\Omega\times\vec r' .
$$

Differentiate again in $S$. The first term gives $\vec A$. The rule turns $\vec v'$ into $\vec a' + \vec\Omega\times\vec v'$. The product $\vec\Omega\times\vec r'$ gives $\dot{\vec\Omega}\times\vec r' + \vec\Omega\times(\vec v' + \vec\Omega\times\vec r')$. Collecting,

$$
\vec a = \vec a' + \vec A + 2\,\vec\Omega\times\vec v' + \vec\Omega\times(\vec\Omega\times\vec r') + \dot{\vec\Omega}\times\vec r' .
$$

| Term | Name | Present when |
|---|---|---|
| $\vec A$ | acceleration of the origin | the origin accelerates |
| $2\,\vec\Omega\times\vec v'$ | Coriolis | the particle moves in a rotating frame, not parallel to $\vec\Omega$ |
| $\vec\Omega\times(\vec\Omega\times\vec r')$ | centripetal | the frame rotates and the particle is off the axis through $O'$ |
| $\dot{\vec\Omega}\times\vec r'$ | Euler | the rotation changes in rate or direction |

**Dimensions.** $[\Omega v'] = [T]^{-1}[L][T]^{-1}$, $[\Omega^2r'] = [T]^{-2}[L]$ and $[\dot\Omega r'] = [T]^{-2}[L]$: all are accelerations. **Limits.** With $\vec\Omega = 0$ the formula returns to $\vec a = \vec a' + \vec A$, and with $\vec A = 0$ too it gives $\vec a = \vec a'$.

## Is the ground inertial?

Not exactly. The accelerations involved are, in order of size:

| Motion | Acceleration ($\mathrm{m/s^2}$) |
|---|---|
| daily rotation, at the equator | $3.4\times10^{-2}$ |
| orbit round the Sun | $5.9\times10^{-3}$ |
| orbit of the Sun in the Galaxy | about $2\times10^{-10}$ |

The first is $0.35\,\%$ of $g$. In most laboratory experiments it is absorbed into the measured value of $g$. The rotation shows up in long-lasting or large-scale motions, such as the winds and the [Foucault pendulum](foucault-pendulum.md). The orbital acceleration matters even less than its size suggests: the Sun's gravity gives the Earth and everything on it nearly the same acceleration, so in $\vec F/m - \vec A$ the two almost cancel, and only the small differences that raise the [tides](../gravitation-and-central-forces/tides.md) remain. "Inertial" is thus always a statement about the accuracy needed.

## Common mistakes

- **"The frame is non-inertial because it moves."** Only acceleration and rotation count.
- **Setting $\vec a' = 0$ for a body with no forces on it.** That is true only in an inertial frame.
- **Mixing the two descriptions.** Use either $\vec a$ with the real forces alone, or $\vec a'$ with the extra terms. Including $\vec A$ in both counts it twice.
- **Testing a frame by dropping a ball without knowing gravity.** Inside a closed box a uniform $-\vec A$ cannot be told apart from extra gravity. This is the root of the [equivalence principle](../../relativity/foundations-of-general-relativity/equivalence-principle.md).

## Connections

The page extends [relative motion](relative-motion.md) to frames that turn. The rotating terms are examined one by one in [rotating reference frames](rotating-reference-frames.md), and [fictitious forces](fictitious-forces.md) puts the whole formula to work in dynamics.
