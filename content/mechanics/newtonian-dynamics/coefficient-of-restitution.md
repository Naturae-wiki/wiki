---
id: mechanics/newtonian-dynamics/coefficient-of-restitution
title: "Coefficient of restitution"
summary: "The ratio of separation to approach speed, interpolating between elastic and perfectly inelastic collisions."
prerequisites: [mechanics/newtonian-dynamics/elastic-collisions, mechanics/newtonian-dynamics/inelastic-collisions]
tags: [dynamics, collisions]
aliases: [coefficiente di restituzione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Real collisions lie between perfectly elastic and perfectly inelastic. Newton described them with a single empirical number, the **coefficient of restitution** $e$.

## Definition

For a head-on collision of two bodies,

$$
e = \frac{v_2' - v_1'}{v_1 - v_2}
$$

the ratio of the speed of separation after the collision to the speed of approach before it. $e = 1$ for an [elastic collision](elastic-collisions.md), $e = 0$ for a [perfectly inelastic](inelastic-collisions.md) one, $0 < e < 1$ in between.

## Velocities after the collision

Combining with momentum conservation,

$$
v_1' = \frac{m_1v_1 + m_2v_2 + m_2e\,(v_2 - v_1)}{m_1 + m_2}, \qquad v_2' = \frac{m_1v_1 + m_2v_2 + m_1e\,(v_1 - v_2)}{m_1 + m_2}
$$

which reduce to the elastic and inelastic results for $e = 1$ and $e = 0$.

## Energy lost

The kinetic energy in the [center-of-mass frame](center-of-mass-frame.md) is multiplied by $e^2$, since the relative speed is multiplied by $e$:

$$
\Delta K = \tfrac12\mu\,(1 - e^2)(v_1 - v_2)^2
$$

## Bouncing ball

A ball hitting the floor (a body of practically infinite mass) rebounds with $v' = e\,v$. Dropped from height $h_0$, it rebounds to $h_1 = e^2h_0$, so

$$
e = \sqrt{\frac{h_1}{h_0}}
$$

**Example.** A tennis ball dropped from $2.54\unit{m}$ that rebounds to about $1.4\unit{m}$ has $e \approx 0.74$. After $n$ bounces the height is $e^{2n}h_0$; the total time of the infinite series of bounces is finite, $t = \sqrt{2h_0/g}\,(1 + e)/(1 - e)$.

![Height of a bouncing ball with $e = 0.8$: each rebound reaches $e^2$ of the previous height and lasts $e$ times as long.](../../../figures/mechanics/newtonian-dynamics/bouncing-ball.svg)

## Limits

$e$ is not a true constant: it depends on the impact speed (it decreases at higher speeds), on temperature, and on the shape of the bodies. It is a convenient summary of complicated deformation processes. For oblique impacts, friction and spin also matter.
