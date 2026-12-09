---
id: mechanics/newtonian-dynamics/inclined-plane
title: "Inclined plane"
summary: "Motion of a block on a slope with and without friction, and the decomposition of weight."
prerequisites: [mechanics/newtonian-dynamics/weight, mechanics/newtonian-dynamics/normal-force, mechanics/newtonian-dynamics/static-friction, mechanics/newtonian-dynamics/kinetic-friction]
tags: [dynamics, friction]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.4 \"Inclined Planes\": components of weight, normal force and friction on a slope."
aliases: [piano inclinato]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A block on a slope is the standard example of how to decompose forces along convenient axes. It also shows how friction decides whether the block stays, slides at constant speed, or accelerates.

## Forces and axes

On a plane inclined at angle $\theta$ act the weight $m\vec g$, the [normal force](normal-force.md) $\vec N$ and friction. Choose $x$ along the slope (pointing down it) and $y$ perpendicular to it. The weight has components

$$
W_x = mg\sin\theta, \qquad W_y = -mg\cos\theta
$$

Since there is no motion perpendicular to the plane, $N = mg\cos\theta$.

![Forces on a block on an inclined plane: the weight splits into $mg\sin\theta$ along the slope and $mg\cos\theta$ into it; the normal force balances the second, friction opposes the first.](../../../figures/mechanics/newtonian-dynamics/inclined-plane.svg)

## Frictionless plane

$$
a = g\sin\theta
$$

independent of the mass. Galileo used gentle slopes to "dilute" gravity and time the motion. A block released from rest after sliding a distance $L$ has speed $\sqrt{2gL\sin\theta} = \sqrt{2gh}$, the same as falling the height $h = L\sin\theta$.

## With friction

- **At rest:** [static friction](static-friction.md) up the slope balances $mg\sin\theta$, possible while $\tan\theta \le \mu_s$.
- **Sliding down:** [kinetic friction](kinetic-friction.md) $\mu_k mg\cos\theta$ points up the slope:

$$
a = g(\sin\theta - \mu_k\cos\theta)
$$

The block slides at constant speed if $\tan\theta = \mu_k$.

- **Sliding up** (pushed with an initial speed): both gravity and friction point down the slope, $a = -g(\sin\theta + \mu_k\cos\theta)$.

**Example.** $\theta = 30^\circ$, $\mu_k = 0.20$: $a = 9.81\,(0.500 - 0.20\cdot0.866) \approx 3.2\unit{m/s^2}$ down the slope.

## Pushing a block up

A force $F$ parallel to the slope moves the block up at constant speed if $F = mg(\sin\theta + \mu_k\cos\theta)$. Without friction $F = mg\sin\theta < mg$: the slope is a [simple machine](../work-and-energy/simple-machines.md) that trades a longer path for a smaller force.
