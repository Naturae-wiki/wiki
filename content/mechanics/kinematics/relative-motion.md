---
id: mechanics/kinematics/relative-motion
title: Relative motion
summary: How position, velocity and acceleration of a particle in two frames are related when one frame translates relative to the other, and the Galilean addition of velocities.
prerequisites: [mechanics/kinematics/reference-frames, mechanics/kinematics/velocity]
tags: [kinematics, frames, velocity-addition]
aliases: [moto relativo]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Sitting in a train, you see the station platform slide backwards. Someone on the platform sees you slide forwards. Neither is wrong: position and velocity always refer to an observer, and two observers who move relative to each other give different values for the same particle. **Relative motion** is the set of rules for translating one description into the other. The picture to keep is a chain of arrows: from me to you, then from you to the particle. The sum of the two arrows leads from me to the particle, and the same addition holds for velocities and accelerations. This page treats [reference frames](reference-frames.md) whose axes stay parallel, so that only the origin moves. Frames that turn are left to [rotating reference frames](rotating-reference-frames.md).

## Position, velocity and acceleration in two frames

Let $S$ be a frame with origin $O$ and $S'$ a frame with origin $O'$, whose axes stay parallel to those of $S$. The vector $\vec R(t)$ gives the position of $O'$ in $S$. A particle has position $\vec r$ in $S$ and $\vec r'$ in $S'$, all in metres. Going from $O$ to $O'$ and from there to the particle,

$$
\vec r = \vec R + \vec r' .
$$

Differentiate with respect to time. Write $\vec r' = x'\,\uI' + y'\,\uJ' + z'\,\uK'$. The unit vectors of $S'$ are parallel to those of $S$ and do not change, so

$$
\frac{\dd\vec r'}{\dd t} = \dot x'\,\uI' + \dot y'\,\uJ' + \dot z'\,\uK' = \vec v' ,
$$

which is exactly the velocity that an observer in $S'$ measures. With $\vec V = \dd\vec R/\dd t$ the velocity of $S'$ relative to $S$, and $\vec A = \dd\vec V/\dd t$ its acceleration, a first and a second derivative give

$$
\vec v = \vec V + \vec v', \qquad \vec a = \vec A + \vec a' .
$$

In words: the velocity relative to the ground is the velocity of the vehicle plus the velocity relative to the vehicle. Two assumptions were used. The axes do not rotate, and the time $t$ is the same in both frames.

If $\vec V$ is constant, $\vec A = 0$ and both observers measure the same acceleration; this case is the [Galilean transformation](galilean-transformations.md). If $\vec A \ne 0$ the accelerations differ, and $S$ and $S'$ cannot both be inertial: see [non-inertial frames](non-inertial-frames.md).

## Relative velocity of two particles

Let the second frame ride on a particle. The velocity of particle $1$ relative to particle $2$ is

$$
\vec v_{12} = \vec v_1 - \vec v_2 .
$$

The order of the indices matters, since $\vec v_{21} = -\vec v_{12}$: if I see you go north, you see me go south. In another translating frame both velocities change by the same $\vec V$, which cancels in the difference, so the relative velocity is the same for all such observers.

Two cars on a straight road illustrate the signs. If they travel the same way at $25$ and $20\unit{m/s}$, the velocity of the first relative to the second is $+5\unit{m/s}$, and that of the second relative to the first is $-5\unit{m/s}$: the driver of the faster car sees the other drop back. If they approach each other, $\vec v_{12} = 25 - (-20) = 45\unit{m/s}$, the closing speed.

## Worked example: crossing a river

A river $100\unit{m}$ wide flows at $V = 3\unit{m/s}$. A boat moves at $v' = 4\unit{m/s}$ relative to the water. Take $S$ as the bank and $S'$ as the water, and let $x$ point downstream and $y$ across.

**Heading straight across.** Then $\vec v' = (0, 4)$ and $\vec V = (3, 0)$, so $\vec v = (3, 4)\unit{m/s}$. The speed relative to the bank is $5\unit{m/s}$, at $\arctan(3/4) = 36.9^\circ$ from the direction across. Only the $y$ component brings the boat to the other side, so the crossing takes $100/4 = 25\unit{s}$, and in that time the stream carries it $3\times25 = 75\unit{m}$ down.

**Landing straight across.** Now $v_x$ must vanish. If the boat heads upstream by an angle $\gamma$ from straight across, $\vec v' = (-4\sin\gamma, 4\cos\gamma)$ and the condition is $4\sin\gamma = 3$, that is $\gamma = 48.6^\circ$. What is left for the crossing is $4\cos\gamma = \sqrt{4^2 - 3^2} = 2.65\unit{m/s}$, and the time is $37.8\unit{s}$. If the stream were faster than the boat, no heading would do.

![The boat seen from the bank, with velocities in m/s. In both cases the velocity relative to the water (dashed, 4) plus the velocity of the stream (3) gives the velocity relative to the bank. Heading straight across is the fastest crossing but ends 75 m downstream; heading $48.6^\circ$ upstream lands opposite and takes longer.](../../../figures/mechanics/kinematics/river-crossing-headings.svg)

The figure shows both cases to scale. The first heading gives the shortest possible time, because all of the boat's own speed is used for crossing. The stream neither helps nor hinders: with still water the time would also be $25\unit{s}$.

## Worked example: how close do two ships pass?

Choosing the right frame can turn a problem with two moving bodies into one with a single moving body. Ship 1 sails east at $8\unit{m/s}$. Ship 2, at first $2400\unit{m}$ to the east and $1000\unit{m}$ to the north of it, sails south at $6\unit{m/s}$. In the frame of ship 1, with $x$ east and $y$ north, ship 1 stays at the origin and ship 2 moves in a straight line:

$$
\vec r_{21}(t) = (2400 - 8t,\; 1000 - 6t)\unit{m}, \qquad \vec v_{21} = (-8, -6)\unit{m/s} .
$$

The distance is smallest when $\vec r_{21}\cdot\vec v_{21} = 0$, since $\dd(r_{21}^2)/\dd t = 2\,\vec r_{21}\cdot\vec v_{21}$. This gives $-8(2400 - 8t) - 6(1000 - 6t) = 0$, so $25200 = 100\,t$ and $t = 252\unit{s}$. Then $\vec r_{21} = (384, -512)\unit{m}$ and the ships pass at $\sqrt{384^2 + 512^2} = 640\unit{m}$. Navigators read this off a radar screen, which plots positions relative to the ship that carries it.

## When the frame accelerates: a bolt in a lift

A lift accelerates upwards at $A = 2\unit{m/s^2}$ when a bolt comes loose from the ceiling, $2.5\unit{m}$ above the floor. Taking upwards as positive, the free bolt has $a = -9.81\unit{m/s^2}$ relative to the building, so relative to the lift

$$
a' = a - A = -11.81\unit{m/s^2} .
$$

At release the bolt is at rest relative to the lift, so it reaches the floor after $t = \sqrt{2\times2.5/11.81} = 0.651\unit{s}$, instead of $0.714\unit{s}$ in a lift at constant velocity. The speed of the lift at that moment does not enter at all. As a check from the building: apart from the common initial velocity, the bolt drops $\tfrac12\times9.81\,t^2 = 2.08\unit{m}$ and the floor rises $\tfrac12\times2\,t^2 = 0.42\unit{m}$. Together they close the $2.50\unit{m}$.

## Checks, limits and common mistakes

**Dimensions and limits.** Each formula adds quantities of the same kind. With $\vec V = 0$ the two observers agree on velocities; with $\vec v' = 0$ the particle rides with the frame and $\vec v = \vec V$.

- **Adding speeds instead of vectors.** The speed $v$ lies between $|V - v'|$ and $V + v'$. The upper value holds only for parallel velocities; the boat's $3$ and $4$ give $5$, not $7$.
- **Losing track of "relative to what".** Give every velocity two labels, *of* the particle and *relative to* the frame. "The boat's speed is 4" is incomplete.
- **Using the speed over the ground for the crossing time.** Time across is the width divided by the component across.
- **Applying the rule to a turning frame.** Seen from a merry-go-round the unit vectors change, and further terms appear.

The rule $\vec v = \vec V + \vec v'$ also assumes one common time. Near the speed of light $c$ this fails: a ship at $0.5\,c$ that fires a probe forward at $0.5\,c$ relative to itself gives the probe a speed of $0.8\,c$, not $c$. The [postulates of special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md) replace the assumption.

## Connections

This page builds on [reference frames](reference-frames.md) and [velocity](velocity.md). The most useful moving frame in dynamics is the [centre-of-mass frame](../newtonian-dynamics/center-of-mass-frame.md) of a collision, and the relative position of two bodies is the central variable of the [two-body problem](../gravitation-and-central-forces/two-body-problem.md).
