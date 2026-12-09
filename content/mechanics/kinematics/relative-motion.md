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

The same particle is described differently by observers in different [reference frames](reference-frames.md). This page treats the case in which the axes of the two frames stay parallel and only the origin moves; rotating frames are the subject of [non-inertial frames](non-inertial-frames.md).

## Position, velocity and acceleration

Let $S$ be a frame with origin $O$ and $S'$ a frame with origin $O'$, whose axes stay parallel to those of $S$. Let $\vec R(t)$ be the position of $O'$ in $S$. A particle $P$ has position $\vec r$ in $S$ and $\vec r'$ in $S'$, with

$$
\vec r = \vec R + \vec r'
$$

Differentiating with respect to time, and using that the unit vectors of $S'$ are constant (parallel axes), gives the relations between velocities and accelerations:

$$
\vec v = \vec V + \vec v', \qquad \vec a = \vec A + \vec a'
$$

where $\vec V = \dd\vec R/\dd t$ and $\vec A = \dd\vec V/\dd t$ are the velocity and acceleration of $S'$ relative to $S$, and $\vec v', \vec a'$ those of the particle measured in $S'$. In words: the velocity relative to $S$ is the velocity of the frame plus the velocity relative to the frame.

## Consequences

If $S'$ moves uniformly ($\vec A = 0$), then $\vec a = \vec a'$: both observers agree on accelerations, which is the content of the Galilean principle of relativity. If $\vec A \neq 0$ the accelerations differ and Newton's second law cannot hold in both frames in the same form.

The relative velocity of two particles $1$ and $2$ is $\vec v_{12} = \vec v_1 - \vec v_2$, the same in all frames related by a translation with the same $\vec V$, since $\vec V$ cancels in the difference.

**Example 1 (river crossing).** A river flows at $3\unit{m/s}$ relative to the bank. A boat heads straight across the river at $4\unit{m/s}$ relative to the water. Taking $S$ as the bank and $S'$ as the water, $\vec V$ is the stream velocity, perpendicular to the boat's heading. The speed relative to the bank is $\sqrt{3^2 + 4^2} = 5\unit{m/s}$, directed at $\arctan(3/4) \approx 36.9^\circ$ from the direction across. If the river is $100\unit{m}$ wide, the crossing takes $100/4 = 25\unit{s}$ and the boat drifts $3\cdot 25 = 75\unit{m}$ downstream.

**Example 2 (collinear motion).** Two cars drive in the same direction at $25\unit{m/s}$ and $20\unit{m/s}$. The faster one sees the slower recede backwards at $\vec v_{12} = 5\unit{m/s}$; if they drive in opposite directions, the closing speed is $25 + 20 = 45\unit{m/s}$.

## Limit of validity

The simple addition $\vec v = \vec V + \vec v'$ holds only when all speeds are much smaller than the speed of light $c$. For a light signal ($v' = c$) it would give $v = c + V > c$, contradicting experiment, and is replaced by the relativistic velocity addition law, which reduces to the Galilean one for $V, v' \ll c$.
