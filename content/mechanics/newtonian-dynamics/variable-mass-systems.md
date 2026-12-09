---
id: mechanics/newtonian-dynamics/variable-mass-systems
title: "Variable-mass systems"
summary: "Newton's second law for bodies that gain or lose mass, such as conveyor belts and falling chains."
prerequisites: [mechanics/newtonian-dynamics/conservation-of-momentum]
tags: [dynamics, momentum]
aliases: [sistemi a massa variabile]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Newton's second law in the form $\vec F = m\vec a$ assumes a fixed mass. For a body that gains or loses mass, such as a rocket, a raindrop growing in a cloud or a conveyor belt being loaded, one must apply momentum conservation to the whole system, including the mass that is added or expelled.

## The general equation

In a short time $\dd t$ the body, of mass $m$ and velocity $\vec v$, gains a mass $\dd m$ that had velocity $\vec u$ just before joining it ($\dd m < 0$ if mass is lost, which then leaves with velocity $\vec u$). Applying the impulse–momentum theorem to body plus added mass:

$$
(m + \dd m)(\vec v + \dd\vec v) - \left(m\vec v + \dd m\,\vec u\right) = \vec F^\text{ext}\,\dd t
$$

Neglecting the second-order term and dividing by $\dd t$:

$$
m\frac{\dd\vec v}{\dd t} = \vec F^\text{ext} + (\vec u - \vec v)\,\frac{\dd m}{\dd t}
$$

The last term is the **thrust**: $\vec u - \vec v$ is the velocity of the added (or ejected) mass relative to the body.

Writing $\vec F = \dd(m\vec v)/\dd t$ is correct only when the added mass was at rest ($\vec u = 0$); in general it is not Galilean invariant and should be avoided.

## Conveyor belt

Sand falls vertically onto a horizontal belt moving at constant speed $v$, at a rate $\dot m = \dd m/\dd t$. The sand arrives with zero horizontal velocity, $u = 0$, so to keep $v$ constant the motor must supply a force

$$
F = \dot m\,v
$$

and a power $Fv = \dot m v^2$. Only half of this, $\frac12\dot m v^2$, becomes kinetic energy of the sand; the other half is dissipated by friction while the sand slips before reaching the belt's speed.

## Falling chain

A chain lying in a heap is lifted by one end at constant speed $v$. Each link is jerked from rest to $v$, so besides the weight of the lifted part a force $\lambda v^2$ is needed, where $\lambda$ is the mass per unit length.

## Rockets

For a rocket, mass is lost ($\dd m < 0$) with a constant exhaust velocity $-v_\text{ex}$ relative to the rocket. The thrust is $v_\text{ex}\,|\dd m/\dd t|$, forward, and the result is the [rocket equation](rocket-equation.md).
