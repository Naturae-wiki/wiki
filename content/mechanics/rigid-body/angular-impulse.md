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
Hit a ball with the wrong part of a bat and your hands sting; hit it with the right part and you hardly feel it. The blow is the same, and what differs is where it lands. A short, violent force changes the momentum of a body by its impulse, and it also changes the angular momentum by an amount that depends on the point struck. That second change is the **angular impulse**. The picture to keep in mind is a ruler on a smooth table: a flick at the middle sends it off without turning, a flick near the end sends it off spinning. This page derives the rule, applies it to free and pivoted bodies, and finds the point where a blow is not felt at the pivot.

## Definition and theorem

Let $\vec\tau_O = \sum\vec r\times\vec F$ be the total torque of the external forces about a point $O$, in $\mathrm{N\,m}$. The angular impulse between times $t_1$ and $t_2$ is the time integral of the torque. The [angular momentum theorem](../angular-momentum/angular-momentum-of-a-system.md) says $\vec\tau_O = \dd\vec L_O/\dd t$ when $O$ is fixed in an inertial frame or is the centre of mass. Integrating,

$$
\int_{t_1}^{t_2}\vec\tau_O\,\dd t = \vec L_O(t_2) - \vec L_O(t_1) = \Delta\vec L_O .
$$

**The angular impulse equals the change of angular momentum.** Its unit is $\mathrm{N\,m\,s} = \mathrm{kg\,m^2/s}$.

For a blow, the contact is so short that the body has no time to move: velocities jump while positions stay the same. The position $\vec r$ of the point struck can then be taken out of the integral,

$$
\Delta\vec L_O = \int\vec r\times\vec F\,\dd t = \vec r\times\int\vec F\,\dd t = \vec r\times\vec J ,
$$

where $\vec J$ is the ordinary [impulse](../newtonian-dynamics/impulse.md) of the blow, in $\mathrm{N\,s}$. Gravity and other forces that stay finite contribute nothing in the limit of a very short contact. The reactions of hinges are different: they grow as large as needed, and their impulses must be kept.

For a rotation about a [fixed axis](fixed-axis-rotation.md) the rule becomes $I\,\Delta\omega = Jr_\perp$, where $I$ is the moment of inertia about the axis, in $\mathrm{kg\,m^2}$, $\Delta\omega$ the change of angular velocity and $r_\perp$ the lever arm of the blow.

## A blow on a free body

A uniform rod of mass $M$ and length $\ell$ lies at rest on a smooth table. It is struck at right angles with impulse $J$ at distance $b$ from its centre. The two theorems, for momentum and for angular momentum about the centre of mass, give

$$
v_\text{cm} = \frac{J}{M}, \qquad \omega = \frac{Jb}{I_\text{cm}} = \frac{12Jb}{M\ell^2},
$$

with $I_\text{cm} = \tfrac1{12}M\ell^2$. The centre of mass moves off at the same speed wherever the rod is struck. The off-centre blow adds a rotation on top.

A point of the rod at distance $y$ from the centre, positive towards the side struck, has the velocity $v_\text{cm} + \omega y$. It is zero at

$$
y_0 = -\frac{v_\text{cm}}{\omega} = -\frac{I_\text{cm}}{Mb} ,
$$

on the far side of the centre. At the first instant the rod turns about this point.

![Left: velocities along a free rod just after the same blow J at the centre, at two thirds of the length and at the end. The open circle marks the point at rest; for the middle rod it is the upper end. Right: for a rod pivoted at its upper end, the impulse of the pivot relative to the blow. It vanishes when the blow is at two thirds of the length and changes sign there.](../../../figures/mechanics/rigid-body/struck-rod-percussion.svg)

**Numbers.** Take $M = 1.2\unit{kg}$, $\ell = 0.90\unit{m}$ and $J = 6.0\unit{N\,s}$. Then $v_\text{cm} = 5.0\unit{m/s}$ and $I_\text{cm} = 0.081\unit{kg\,m^2}$. For a blow at $b = \ell/6 = 0.15\unit{m}$, $\omega = 6.0\times0.15/0.081 = 11.1\unit{rad/s}$, and the point at rest is at $y_0 = -0.081/(1.2\times0.15) = -0.45\unit{m}$: exactly the far end. If somebody were holding that end loosely, the blow would not tug at the hand.

**Energy.** The kinetic energy $\tfrac12Mv_\text{cm}^2 + \tfrac12I_\text{cm}\omega^2$ is $15\unit{J}$ for a central blow, $20\unit{J}$ at $b = 0.15\unit{m}$ and $60\unit{J}$ at the end. Equal impulses do not mean equal work. The end of the rod yields faster, so the hammer must follow it further to deliver the same impulse.

## The centre of percussion

Now fix the body at a pivot $O$, a distance $d$ from the centre of mass, and strike it at right angles to the line through the pivot and the centre of mass, on that line, at distance $s$ from $O$. The pivot may answer with an impulse $J_O$, counted positive in the direction of the blow. It has no lever arm about $O$, so the angular impulse about $O$ involves the blow alone:

$$
I_O\,\omega = Js .
$$

The momentum theorem involves both, and $v_\text{cm} = \omega d$:

$$
J + J_O = M\omega d = \frac{Mds}{I_O}\,J \quad\Longrightarrow\quad J_O = J\left(\frac{Mds}{I_O} - 1\right).
$$

The pivot feels nothing when the blow lands at

$$
s_\text{c} = \frac{I_O}{Md} ,
$$

the **centre of percussion**. For a uniform rod pivoted at its end, $d = \ell/2$ and $I_O = \tfrac13M\ell^2$, so $s_\text{c} = \tfrac23\ell$. **Dimensions:** $\mathrm{kg\,m^2/(kg\,m)} = \mathrm{m}$, a length.

**Numbers for the rod above**, now pivoted at its end, with $I_O = 0.324\unit{kg\,m^2}$:

| blow at $s$ | $\omega$ | $Mv_\text{cm}$ | pivot impulse $J_O$ |
|---|---|---|---|
| $0.30\unit{m}$ | $5.6\unit{rad/s}$ | $3.0\unit{N\,s}$ | $-3.0\unit{N\,s}$ |
| $0.60\unit{m}$ | $11.1\unit{rad/s}$ | $6.0\unit{N\,s}$ | $0$ |
| $0.90\unit{m}$ | $16.7\unit{rad/s}$ | $9.0\unit{N\,s}$ | $+3.0\unit{N\,s}$ |

Close to the pivot, the pivot must hold the body back. Beyond the centre of percussion the end would swing backwards, and the pivot must push it forward. In the middle row the motion is the same as that of the free rod struck at $b = 0.15\unit{m}$, because the pivot does nothing.

The length $I_O/(Md)$ is also the equivalent length of the body swinging as a [physical pendulum](../oscillations/physical-pendulum.md) about $O$. This gives a way to find the centre of percussion of a bat or a hammer: hang it from the grip, measure the period $T$ of small swings, and compute $s_\text{c} = gT^2/(4\pi^2)$. A door stop placed two thirds of the way from the hinges spares them for the same reason.

## A collision with a pivoted body

A lump of clay of mass $m = 0.10\unit{kg}$ flies at $v = 12\unit{m/s}$, at right angles to the same rod, and sticks to its free end. The rod is at rest and can turn about the pivot at the other end. For rod and clay together, the only impulsive external force acts at the pivot and has no torque about it. So the angular momentum about the pivot is conserved:

$$
mv\ell = \left(\tfrac13M\ell^2 + m\ell^2\right)\omega \quad\Longrightarrow\quad \omega = \frac{1.08}{0.324 + 0.081} = 2.67\unit{rad/s} .
$$

Linear momentum is *not* conserved. Before the impact it is $1.20\unit{N\,s}$. Afterwards it is $M\omega\ell/2 + m\omega\ell = 1.44 + 0.24 = 1.68\unit{N\,s}$. The pivot has added $0.48\unit{N\,s}$. **Check:** the clay loses $1.20 - 0.24 = 0.96\unit{N\,s}$, which is the blow on the rod at $s = \ell$, and the formula above gives $J_O = \tfrac12\times0.96 = 0.48\unit{N\,s}$.

Kinetic energy falls from $7.2$ to $1.44\unit{J}$: four fifths becomes heat and deformation. For $m\ll M$ almost all of it is lost, and for $m\gg M$ the clay hardly notices the rod and $\omega\to v/\ell$.

## Common mistakes and limits

- **Conserving linear momentum with a pivot.** The hinge supplies an impulse. Use angular momentum about the hinge.
- **Taking angular impulse about any moving point.** The simple theorem holds for a fixed point or for the centre of mass.
- **Thinking that an off-centre blow moves the centre of mass less.** For a given $J$, $v_\text{cm} = J/M$ always.
- **Treating the centre of percussion as fixed in the body.** It depends on the pivot: another grip gives another point.
- **Identifying it with the "sweet spot" of a bat.** It is one ingredient. A real bat also vibrates, hands are not a fixed hinge, and the point that sends the ball fastest need not be the same.
- **Blows that are not short.** If the body turns appreciably during contact, $\vec r$ cannot be taken out of the integral and the equations of motion must be followed in time.

## Connections

The page combines [impulse](../newtonian-dynamics/impulse.md) with [rotation about a fixed axis](fixed-axis-rotation.md). The instantaneous centre of the free rod is an example of [rigid-body kinematics](rigid-body-kinematics.md). The clay is a rotational version of an [inelastic collision](../newtonian-dynamics/inelastic-collisions.md), solved by [conservation of angular momentum](../angular-momentum/conservation-of-angular-momentum.md).
