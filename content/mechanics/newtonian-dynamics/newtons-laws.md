---
id: mechanics/newtonian-dynamics/newtons-laws
title: Newton's laws
summary: "The three laws of motion: free particles move uniformly in inertial frames, the net force equals the rate of change of momentum, and forces between two bodies come in equal and opposite pairs."
prerequisites: [mechanics/kinematics/acceleration, mechanics/kinematics/reference-frames]
tags: [dynamics, force, newton]
aliases: [principi della dinamica, leggi di Newton, F = ma, laws of motion, secondo principio della dinamica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Kinematics describes motion; dynamics explains it. The explanation, published by Isaac Newton in 1687, rests on one change of viewpoint. The natural question had been "what keeps a body moving?". Newton's answer is that nothing needs to: a body left alone keeps its velocity, and forces are what *change* it. The picture to keep is a puck on smooth ice. It glides on by itself; a push speeds it up, slows it down or turns it; and whoever pushes it is pushed back. Those three statements are the three laws. Together with a list of the forces that act, they let us calculate the motion of anything from a dropped stone to a planet.

## First law: inertia

**A particle on which no net force acts keeps a constant [velocity](../kinematics/velocity.md)**: it stays at rest, or moves in a straight line at constant speed.

This cannot be true for every observer. To a passenger in a braking bus, a bag on the floor slides forward by itself. The law therefore also makes a choice: it says that there exist frames of reference in which free particles move uniformly, and it is in these [inertial frames](../kinematics/reference-frames.md) that the other two laws hold. For most purposes the ground is close enough to one.

Rest is not special. A lift rising at constant speed needs exactly the same cable tension as a lift standing still.

## Second law: force and momentum

The **momentum** of a particle of mass $m$, in $\mathrm{kg}$, and velocity $\vec v$, in $\mathrm{m/s}$, is $\vec p = m\vec v$. The **net force** $\vec F$ is the vector sum of all the forces that other bodies exert on the particle. The second law states that

$$
\vec F = \frac{\dd\vec p}{\dd t} .
$$

If the mass is constant, $\dd(m\vec v)/\dd t = m\,\dd\vec v/\dd t$, and with the [acceleration](../kinematics/acceleration.md) $\vec a$

$$
\vec F = m\vec a .
$$

The unit of force is the newton, $1\unit{N} = 1\unit{kg\,m/s^2}$, with dimensions $[M][L][T]^{-2}$. The law says several things at once:

- **Forces add as vectors.** Each Cartesian component obeys its own equation, $F_x = ma_x$ and so on.
- **The acceleration follows the net force**, in direction and in time. The velocity may point elsewhere: a ball thrown upwards moves up while it accelerates down.
- **Mass measures inertia.** The same force gives half the acceleration to twice the mass. As $m \to \infty$ the acceleration tends to zero, which is why a wall seems not to move.
- **The future is determined.** Since $\vec a = \dd^2\vec r/\dd t^2$, the law is a differential equation for the position $\vec r(t)$. Given the forces, the position and the velocity at one instant fix the motion at all others.

**Example.** A net force of $3000\unit{N}$ acts on a car of mass $1200\unit{kg}$ on a level road. Then $a = 3000/1200 = 2.5\unit{m/s^2}$. Starting from rest, after $4.0\unit{s}$ the car moves at $10\unit{m/s}$ and has travelled $\tfrac12\times2.5\times4.0^2 = 20\unit{m}$. If the engine then supplies just enough to cancel drag and friction, the net force is zero and the car carries on at $10\unit{m/s}$.

## Third law: action and reaction

Forces are interactions, and an interaction has two ends. If body $A$ exerts a force $\vec F_{BA}$ on body $B$, then $B$ exerts on $A$ a force

$$
\vec F_{AB} = -\vec F_{BA} .
$$

The two forces have the same magnitude and opposite directions, act at the same time, and are of the same kind: both gravitational, both contact forces, and so on. They act on **different bodies**, so they never cancel in the equation of motion of either one. A useful test is to swap the names: the partner of "the Earth pulls the book down" is "the book pulls the Earth up".

**Example.** Two skaters of $60\unit{kg}$ and $90\unit{kg}$, at rest on smooth ice, push each other with a steady $90\unit{N}$ for $0.50\unit{s}$. Their accelerations are $90/60 = 1.5\unit{m/s^2}$ and $90/90 = 1.0\unit{m/s^2}$, in opposite directions, so they part at $0.75\unit{m/s}$ and $0.50\unit{m/s}$. Equal forces do not mean equal effects. What is equal is the momentum gained: $60\times0.75 = 90\times0.50 = 45\unit{kg\,m/s}$ each way.

## Worked example: two boxes in a row

Two boxes, $m_A = 4.0\unit{kg}$ and $m_B = 2.0\unit{kg}$, stand in contact on a smooth floor. A horizontal push $P = 30\unit{N}$ acts on $A$, which pushes $B$ along. How hard does $A$ push $B$?

Draw each box alone, as in the lower part of the figure. Let $C$ be the size of the contact force. By the third law $A$ pushes $B$ forward with $C$ and $B$ pushes $A$ backward with the same $C$. The boxes stay together, so they share the acceleration $a$. The second law for each box reads

$$
P - C = m_A a, \qquad C = m_B a .
$$

Adding the two equations eliminates $C$: $P = (m_A + m_B)\,a$, so

$$
a = \frac{30}{6.0} = 5.0\unit{m/s^2}, \qquad C = 2.0\times5.0 = 10\unit{N} .
$$

**Check.** The net force on $A$ is $30 - 10 = 20\unit{N}$, and $20/4.0 = 5.0\unit{m/s^2}$, as required. In the limit $m_B \to 0$ the contact force vanishes; if $m_B$ is much larger than $m_A$, nearly the whole push is passed on. The internal pair disappeared when the equations were added. This always happens, and it is the reason why a [system of particles](systems-of-particles.md) can be treated as a whole.

![Two boxes pushed along a smooth floor by 30 N. Taken together, only the push appears. Taken one at a time, the contact force appears twice: 10 N forward on B and 10 N backward on A, a third-law pair acting on different bodies. Each box then has the same acceleration, 5 metres per second squared.](../../../figures/mechanics/newtonian-dynamics/pushed-boxes-third-law.svg)

## Limits of the laws

- **Accelerated and rotating frames.** There the second law holds only if [fictitious forces](../kinematics/fictitious-forces.md) are added.
- **Changing mass.** For a body that gains or loses matter, such as a rocket, $\vec F = \dd(m\vec v)/\dd t$ must not be applied to the body alone. The matter that enters or leaves carries momentum too; see [variable-mass systems](variable-mass-systems.md).
- **High speeds.** Near the speed of light, $\vec F = \dd\vec p/\dd t$ survives with a different expression for the momentum, while $\vec F = m\vec a$ does not.
- **Forces at a distance.** The third law in this simple form assumes that the two forces are equal at every instant. For moving electric charges it can fail, because the electromagnetic field carries momentum as well. Conservation of the total momentum, field included, still holds.
- **Atomic scales.** There particles have no definite trajectory, and quantum mechanics takes over.

## Common mistakes

- **"Motion needs a force."** Everyday bodies stop because of friction, which is a force.
- **Treating $m\vec a$ as one more force.** It is the result of the forces and never belongs in the list.
- **Pairing weight with the normal force.** For a book on a table they are equal and opposite, but both act on the book, and one is gravitational while the other is a contact force. They balance because of the second law with $\vec a = 0$, not because of the third.
- **"The horse cannot pull the cart, since the cart pulls back equally."** The cart moves according to the forces on the cart alone; the horse moves forward because the ground pushes on its hooves.
- **"The heavier skater pushes harder."** Both forces are the same size.

## Connections

The laws build on [acceleration](../kinematics/acceleration.md) and [reference frames](../kinematics/reference-frames.md). To use them one needs to know [the forces](forces-in-mechanics.md) and to draw [free-body diagrams](free-body-diagrams.md). Written for [momentum](momentum.md), the second and third laws lead to its conservation. The mass that appears here is the [inertial mass](inertial-and-gravitational-mass.md), whose equality with gravitational mass is a separate experimental fact.
