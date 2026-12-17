---
id: mechanics/angular-momentum/angular-momentum-theorem
title: "Angular momentum theorem"
summary: "The rate of change of angular momentum equals the applied torque about the same point."
prerequisites: [mechanics/angular-momentum/angular-momentum, mechanics/angular-momentum/torque]
tags: [dynamics, rotation, angular-momentum, torque]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, sections \"Two Theorems About Angular Momentum\" and \"Relationship between force and torque\"."
aliases: [teorema del momento angolare, seconda equazione cardinale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The rate of change of the [angular momentum](angular-momentum.md) of a particle equals the [torque](torque.md) of the net force on it, both taken about the same fixed point:

$$
\frac{\dd\vec L_O}{\dd t} = \vec\tau_O
$$

This is the rotational form of Newton's second law.

## Proof

Differentiate $\vec L_O = \vec r\times\vec p$ with the product rule for the [cross product](../../geometry/vector-algebra/vector-functions-of-a-scalar.md):

$$
\frac{\dd\vec L_O}{\dd t} = \frac{\dd\vec r}{\dd t}\times\vec p + \vec r\times\frac{\dd\vec p}{\dd t} = \vec v\times m\vec v + \vec r\times\vec F = \vec r\times\vec F
$$

The first term vanishes because $\vec v$ is parallel to itself. The point $O$ must be fixed in an inertial frame (or be the center of mass, see [angular momentum of a system](angular-momentum-of-a-system.md)).

## Angular impulse

Integrating over time,

$$
\Delta\vec L_O = \int_{t_1}^{t_2}\vec\tau_O\,\dd t
$$

the **angular impulse**. A large torque acting briefly, like a hammer blow off-centre, can change angular momentum suddenly.

## Using the theorem

The torque equation is often simpler than $\vec F = m\vec a$ when there is a natural centre of rotation.

**Example: simple pendulum.** About the suspension point, the tension has no torque and gravity has torque $-mgL\sin\theta$ (restoring). With $L_z = mL^2\dot\theta$:

$$
mL^2\ddot\theta = -mgL\sin\theta \quad\Rightarrow\quad \ddot\theta = -\frac{g}{L}\sin\theta
$$

the equation of the [simple pendulum](../oscillations/simple-pendulum.md), obtained without having to find the tension.

## Relation to the second law

For a single particle the theorem contains no new physics: it follows from $\vec F = \dd\vec p/\dd t$. Its power appears for systems of particles and rigid bodies, where internal forces drop out of the torque balance just as they do from the force balance, leaving a law that holds whatever the internal forces are.
