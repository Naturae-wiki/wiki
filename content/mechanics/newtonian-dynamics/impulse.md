---
id: mechanics/newtonian-dynamics/impulse
title: Impulse
summary: Impulse is the time integral of a force and equals the change in momentum; it describes brief, intense interactions where only the total effect is known.
prerequisites: [mechanics/newtonian-dynamics/momentum]
tags: [dynamics, momentum, impulse]
aliases: [impulso]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
When a bat hits a ball or a hammer hits a nail, the force is huge, lasts a fraction of a second, and changes in a way nobody knows in detail. Yet the result of the blow is easy to measure: the ball leaves with a new velocity. The **impulse** is the quantity that links the two. The picture to keep in mind is the area under a graph of force against time: a tall, narrow blow and a low, long push have the same effect on a body's motion if they enclose the same area. This page defines the impulse, shows that it equals the change of momentum, and uses it to estimate forces that would be hard to measure directly.

## Definition and the impulse-momentum theorem

The impulse of a force $\vec F(t)$, in newtons, acting on a body between the times $t_1$ and $t_2$, in seconds, is

$$
\vec J = \int_{t_1}^{t_2} \vec F(t)\,\dd t .
$$

It is a vector. Its dimensions are $[M][L][T]^{-2}[T] = [M][L][T]^{-1}$ and its unit is $\mathrm{N\,s} = \mathrm{kg\,m/s}$, the same as [momentum](momentum.md).

That agreement is no accident. Let $\vec F$ be the net force on a particle of momentum $\vec p$. Newton's second law says $\vec F = \dd\vec p/\dd t$. Integrate both sides over the interval; the right side is the integral of a derivative, so only the end values remain:

$$
\vec J = \int_{t_1}^{t_2}\frac{\dd\vec p}{\dd t}\,\dd t = \vec p(t_2) - \vec p(t_1) = \Delta\vec p .
$$

This is the **impulse-momentum theorem**: the impulse of the net force equals the change of momentum. Nothing about the shape of $\vec F(t)$ is needed, only its integral. If several forces act, the integral of their sum is the sum of their integrals, so the impulses add as vectors, and it is their total that equals $\Delta\vec p$.

## Average force and the area picture

The **average force** over an interval of length $\Delta t = t_2 - t_1$ is the constant force that would give the same impulse:

$$
\vec F_\text{avg} = \frac{\vec J}{\Delta t} = \frac{\Delta\vec p}{\Delta t} .
$$

For motion along a line, $J$ is the area under the graph of $F(t)$, counted as negative where $F < 0$. The average force is the height of the rectangle with the same base and the same area.

A contact force usually rises from zero to a peak and falls back. A simple model is half a sine wave, $F(t) = F_0\sin(\pi t/\Delta t)$ for $0 \le t \le \Delta t$. Its impulse is

$$
J = \int_0^{\Delta t} F_0\sin\frac{\pi t}{\Delta t}\,\dd t = \frac{F_0\Delta t}{\pi}\Bigl[-\cos\frac{\pi t}{\Delta t}\Bigr]_0^{\Delta t} = \frac{2F_0\Delta t}{\pi} ,
$$

so $F_\text{avg} = 2F_0/\pi \approx 0.64\,F_0$. Read the other way, the peak is $\pi/2 \approx 1.57$ times the average. The average force therefore gives the right size, but whatever breaks will feel the peak.

![Left: a force pulse on a batted ball, modelled as half a sine wave with a peak of 20.5 kN, and the constant average force of 13.05 kN (dashed) that encloses the same area over the same millisecond. Right: the net force on a person who lands and stops, with stiff legs in 20 ms (solid) and with bent knees in 200 ms (dashed). The two areas are equal, 350 N s, but the peaks differ by a factor of ten.](../../../figures/mechanics/newtonian-dynamics/impulse-equal-areas.svg)

## Worked examples

**A batted ball.** A baseball of mass $0.145\unit{kg}$ arrives at $40\unit{m/s}$ and leaves in the opposite direction at $50\unit{m/s}$. Take the outgoing direction as positive. Then

$$
J = \Delta p = 0.145\times\bigl(50 - (-40)\bigr) = 13.05\unit{N\,s} .
$$

If the contact lasts $1.0\unit{ms}$, the average force is $13.05/0.0010 = 1.3\times10^4\unit{N}$, about $9200$ times the ball's weight of $1.42\unit{N}$. With the half-sine model the peak is $20.5\unit{kN}$, as in the left panel of the figure.

**Landing on your feet.** A $70\unit{kg}$ person reaches the floor at $5.0\unit{m/s}$ and stops. The change of momentum is $70\times5.0 = 350\unit{N\,s}$, upwards, however they land. Stopping in $0.020\unit{s}$ with stiff legs needs an average net force of $17\,500\unit{N}$; stopping in $0.20\unit{s}$ with bent knees needs $1750\unit{N}$, ten times less. These are *net* forces. The floor must also support the weight, $687\unit{N}$, so it pushes with $18.2\unit{kN}$ in the first case and $2.4\unit{kN}$ in the second. Airbags, crumple zones and climbing ropes work in the same way: they cannot change $\Delta p$, so they lengthen $\Delta t$.

**An oblique bounce.** A $0.060\unit{kg}$ ball hits a smooth wall at $20\unit{m/s}$, at $30^\circ$ to the normal, and rebounds symmetrically at the same speed. The velocity along the wall is unchanged; the normal component reverses. So the impulse is purely normal, $J = 2\times0.060\times20\cos30^\circ = 2.08\unit{N\,s}$. A smooth surface can only push perpendicular to itself, and the theorem, applied component by component, respects that.

## The impulse approximation

During a blow, other forces such as gravity and friction usually act as well. If they stay finite while the contact lasts a very short time $\Delta t$, their impulse is about $F_\text{other}\Delta t$, which goes to zero with $\Delta t$, while the impulse of the blow does not. For the baseball, the weight contributes $1.42\times0.0010 = 1.4\times10^{-3}\unit{N\,s}$, one part in ten thousand of $13.05\unit{N\,s}$. Neglecting it is the **impulse approximation**.

In the ideal limit of an instantaneous blow, the momentum jumps by $\vec J$ while the position does not change. The ball above moves at most $5\unit{cm}$ during its millisecond of contact, small compared with the flight that follows. This approximation is what allows [conservation of momentum](conservation-of-momentum.md) to be used in [collisions](collisions.md), even in the presence of gravity.

It has a limit. A force that grows in response to the blow, such as the reaction of a hinge, a rigid floor or a taut rope, is itself impulsive and cannot be dropped, however short the contact.

## From many small blows to a steady force

A stream of small impacts adds up to a steady force. If mass arrives at the rate $\dot m$, in $\mathrm{kg/s}$, and each kilogram changes its velocity by $\Delta v$, the momentum transferred per second is

$$
F = \dot m\,|\Delta v| .
$$

A jet delivering $2.0\unit{kg/s}$ of water at $15\unit{m/s}$ straight at a wall, where it stops and runs down, pushes with $30\unit{N}$. If the water bounced straight back at the same speed, the force would double to $60\unit{N}$, because reversing a velocity takes twice the impulse of stopping it. The [pressure of a gas](../../thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion.md) is this effect with molecules in place of water.

## Common mistakes

- **Losing the sign of a reversed velocity.** For the baseball the change is $50 + 40$, not $50 - 40$.
- **Taking the net force for the contact force.** The theorem gives the net impulse. In a long contact, such as the bent-knee landing, the weight is a noticeable part of the balance.
- **Confusing impulse with work.** Impulse is force accumulated over *time* and changes momentum; [work](../work-and-energy/work.md) is force accumulated over *distance* and changes kinetic energy. The normal force on a person standing still gives a large impulse every minute and does no work.
- **Quoting "the force" of an impact.** The impulse alone does not fix it. Without the duration, no force can be deduced.

## Connections

This page builds on [momentum](momentum.md), where the force between two carts is followed through a whole contact. The next steps are [collisions](collisions.md), in which the two bodies receive opposite impulses, and [angular impulse](../rigid-body/angular-impulse.md), the same idea for torques and rotation.
