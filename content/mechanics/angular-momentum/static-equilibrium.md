---
id: mechanics/angular-momentum/static-equilibrium
title: "Static equilibrium"
summary: "The two conditions for equilibrium of an extended body: zero net force and zero net torque."
prerequisites: [mechanics/angular-momentum/torque, mechanics/newtonian-dynamics/free-body-diagrams]
tags: [dynamics, statics, torque, equilibrium]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, section \"Applications to statics\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Simple Machines: The Lever\"."
aliases: [equilibrio statico, statica del corpo rigido]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
An extended rigid body is in **static equilibrium** when it stays at rest. This requires more than zero net force: the torques must balance too, or the body would start to rotate.

## The two conditions

$$
\sum\vec F^\text{ext} = \vec 0, \qquad \sum\vec\tau_O^\text{ext} = \vec 0
$$

The first prevents the center of mass from accelerating; the second, from the [angular momentum theorem for systems](angular-momentum-of-a-system.md), prevents rotation.

## The torque condition holds about any point

If the net force is zero, the net torque is the same about every point: moving $O$ by $\vec d$ changes the total torque by $-\vec d\times\sum\vec F = \vec 0$. So the point $O$ can be chosen freely, and the smart choice is where unknown forces act: their torques vanish and they drop out of the equation.

## Method

1. Draw a [free-body diagram](../newtonian-dynamics/free-body-diagrams.md) of the body, placing each force at its point of application, with the weight at the [center of gravity](center-of-gravity.md).
2. Write the force balance in components.
3. Write the torque balance about a convenient point.
4. Solve. In a plane there are three independent equations, so three unknowns can be found.

## Example: a ladder against a wall

A ladder of length $\ell$ and weight $W$ leans against a frictionless wall at angle $\theta$ with the floor; the floor has static friction coefficient $\mu_s$. Forces: weight at the middle, normal force $N_1$ and friction $f$ from the floor, horizontal normal force $N_2$ from the wall. Balance: $N_1 = W$, $f = N_2$. Torques about the foot of the ladder:

$$
N_2\,\ell\sin\theta = W\,\tfrac{\ell}{2}\cos\theta \quad\Rightarrow\quad f = N_2 = \frac{W}{2\tan\theta}
$$

It does not slip if $f \le \mu_s N_1$, i.e. $\tan\theta \ge 1/(2\mu_s)$. With $\mu_s = 0.4$, the ladder must make at least $51^\circ$ with the floor.

![A ladder leaning against a frictionless wall: floor normal force and friction, wall normal force and weight at the middle must balance in force and in torque.](../../../figures/mechanics/angular-momentum/ladder.svg)

## Statically indeterminate problems

A table with four legs on a flat floor has more unknown forces than equations: with rigid bodies, the forces on the individual legs cannot be found from statics alone. They depend on the tiny elastic deformations of the legs and floor, which is the domain of elasticity. This is why a three-legged stool never wobbles and a four-legged table often does.

## Stability

An equilibrium can be stable or unstable. A body resting on a base is stable if the vertical through its center of gravity falls inside the base; tilting it raises the center of gravity until that vertical reaches the edge ([stability of equilibrium](../work-and-energy/stability-of-equilibrium.md)).
