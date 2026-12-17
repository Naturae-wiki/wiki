---
id: mechanics/rigid-body/angular-impulse
title: "Angular impulse"
summary: "Impulsive torques, with impacts on rigid bodies and the centre of percussion."
prerequisites: [mechanics/rigid-body/fixed-axis-rotation, mechanics/newtonian-dynamics/impulse]
tags: [rigid-body, impulse, rotation]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, section \"Two Theorems About Angular Momentum\"."
aliases: [impulso angolare]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A large force acting for a very short time, such as a blow from a bat or a collision, changes both the momentum and the angular momentum of a rigid body. The change of angular momentum is the **angular impulse**.

## Definition

$$
\Delta\vec L_O = \int\vec\tau_O\,\dd t = \int\vec r\times\vec F\,\dd t
$$

For an impulsive force $\vec F$ acting at a point $\vec r$ during a short time, $\vec r$ hardly changes and the angular impulse is $\vec r\times\vec J$, where $\vec J = \int\vec F\,\dd t$ is the [impulse](../newtonian-dynamics/impulse.md).

## Impulse on a free body

A rod of mass $M$, length $\ell$, lying at rest on a frictionless table, is struck perpendicularly with impulse $J$ at distance $b$ from its centre. Immediately after,

$$
v_\text{cm} = \frac{J}{M}, \qquad \omega = \frac{Jb}{I_\text{cm}} = \frac{12\,Jb}{M\ell^2}
$$

The center of mass moves exactly as if the blow were applied there; the off-centre blow adds a rotation.

## Centre of percussion

A body pivoted at a point $O$ (a bat held in the hands, a door on its hinges) is struck at distance $s$ from the pivot. The pivot must in general exert its own impulse to keep $O$ fixed, which is felt as a sting in the hands. There is a point where a blow produces no impulsive reaction at the pivot: the **centre of percussion**, at

$$
s = \frac{I_O}{M d}
$$

where $d$ is the distance from the pivot to the center of mass and $I_O$ the moment of inertia about the pivot. For a uniform rod pivoted at one end, $d = \ell/2$ and $I_O = \frac13 M\ell^2$, so $s = \frac23\ell$.

**Derivation.** Immediately after the blow, rotation about $O$ gives $v_\text{cm} = \omega d$, and the angular impulse about $O$ gives $Js = I_O\omega$. Momentum without a pivot impulse requires $J = Mv_\text{cm} = M\omega d$. Dividing, $s = I_O/(Md)$.

The centre of percussion of a physical pendulum is at the distance of its equivalent simple pendulum length ([physical pendulum](../oscillations/physical-pendulum.md)), and the "sweet spot" of a bat or racket is close to it.

## Collisions of rigid bodies

In a collision between rigid bodies, momentum and angular momentum about any fixed point are conserved if external impulses are negligible. **Example.** A lump of clay of mass $m$ and speed $v$ sticks to the end of a rod free to rotate about a fixed pivot at its other end. Angular momentum about the pivot (not linear momentum, because the pivot exerts an impulse) is conserved: $mv\ell = (\frac13 M\ell^2 + m\ell^2)\,\omega$.
