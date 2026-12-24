---
id: mechanics/newtonian-dynamics/normal-force
title: "Normal force"
summary: "The contact force perpendicular to a surface, fixed by the constraint rather than by a force law."
prerequisites: [mechanics/newtonian-dynamics/forces-in-mechanics]
tags: [dynamics, contact-forces, constraints]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Normal forces\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"Forces between solids\"."
aliases: [reazione vincolare, forza normale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Put a book on a table and it stays there, although gravity keeps pulling it down. The table must be pushing it up. When a body presses on a surface, the surface pushes back perpendicular to itself, and this push is the **normal force** $\vec N$, where "normal" is the geometer's word for perpendicular. The picture to keep in mind is a very stiff mattress: the surface gives way by an invisible amount and pushes back just as hard as needed to stop the body from sinking in. That is what makes this force unusual. It has no formula of its own, and its value has to be found from the motion.

## A force set by a constraint

A solid surface imposes a condition on the body: it may not pass through. The normal force is the **constraint force** that enforces this condition. It follows three rules.

1. Its **direction** is perpendicular to the surface at the contact, pointing away from it, towards the body.
2. Its **magnitude** $N$, in newtons, is whatever makes the body's acceleration perpendicular to the surface the one the surface allows.
3. It can only **push**: $N \ge 0$. Ordinary surfaces do not pull.

To turn rule 2 into an equation, call $a_\perp$ the acceleration component along the outward perpendicular and $F_\perp$ the sum of the components of all the *other* forces along the same direction. [Newton's second law](newtons-laws.md) reads

$$
N + F_\perp = m a_\perp \quad\Rightarrow\quad N = m a_\perp - F_\perp .
$$

The geometry supplies $a_\perp$: it is zero on a flat surface at rest, and $v^2/r$ towards the centre on a curved track of radius $r$. If the equation returns $N < 0$, the assumption of contact was wrong: the surface would have to pull, it cannot, and the body leaves it.

**Where the force comes from.** The contact squeezes the outermost atoms of both bodies together, and they repel like stiff [springs](spring-force.md). If a table top behaves like a spring of constant $10^6\unit{N/m}$, a $1\unit{kg}$ book sinks by $9.81/10^6 \approx 10^{-5}\unit{m}$, a hundredth of a millimetre. Heavier loads sink a little more and are pushed back harder. We ignore the sinking and keep only the force.

## Flat surfaces: four cases

Here $a_\perp$ equals the acceleration of the surface itself, usually zero.

- **Book on a level table.** Only the weight has a perpendicular component, $F_\perp = -mg$, so $N = mg$.
- **Same book, pushed down by a hand with force $F$.** Now $F_\perp = -mg - F$ and $N = mg + F$. Pulled up with $F < mg$, it is $N = mg - F$; for $F > mg$ the book lifts off.
- **Block on an [inclined plane](inclined-plane.md) of angle $\theta$.** The weight makes the angle $\theta$ with the perpendicular to the slope, so $F_\perp = -mg\cos\theta$ and $N = mg\cos\theta$.
- **Floor of an elevator accelerating upward with $a$.** The body must share the acceleration, $a_\perp = a$, so $N = m(g + a)$, the [apparent weight](weight.md).

![The normal force on a block depends on the situation: on a level surface it balances the weight, on an incline it balances only the perpendicular component $mg\cos\theta$.](../../../figures/mechanics/newtonian-dynamics/normal-force-cases.svg)

As a check on the incline, $\theta \to 0$ gives back $N = mg$, and $\theta \to 90^\circ$ gives $N \to 0$: a block beside a vertical wall does not press on it.

## Curved surfaces and loss of contact

A car of mass $m$ drives at speed $v$ over the top of a hill whose profile there is an arc of radius $r$. At the top the centre of the arc is straight below, so the car's [centripetal acceleration](../kinematics/uniform-circular-motion.md) $v^2/r$ points down. The outward perpendicular points up, so $a_\perp = -v^2/r$, while $F_\perp = -mg$. Then

$$
N = mg - \frac{mv^2}{r} = m\left(g - \frac{v^2}{r}\right).
$$

At the bottom of a dip of the same radius the centre is above, $a_\perp = +v^2/r$, and

$$
N = m\left(g + \frac{v^2}{r}\right).
$$

On the hill $N$ falls as the speed grows and reaches zero at $v = \sqrt{gr}$. At higher speeds gravity alone cannot bend the path as sharply as the road curves, and the car flies off. In the dip $N$ only grows.

![Normal force on a car divided by its weight, against its speed, at the top of a hill (solid) and the bottom of a dip (dashed) of radius 40 m. On the hill it falls to zero at 19.8 m/s and stays there, because the road cannot pull the car down. The dots and the sketches show the two cases at 15 m/s.](../../../figures/mechanics/newtonian-dynamics/normal-force-crest.svg)

**Worked example.** Take $m = 1200\unit{kg}$, $r = 40\unit{m}$ and $v = 15\unit{m/s}$, that is $54\unit{km/h}$. The weight is $mg = 11\,770\unit{N}$ and $v^2/r = 225/40 = 5.625\unit{m/s^2}$.

- On the hill, $N = 1200\,(9.81 - 5.625) = 5020\unit{N}$, only $43\,\%$ of the weight.
- In the dip, $N = 1200\,(9.81 + 5.625) = 18\,520\unit{N}$, or $157\,\%$ of the weight.
- Contact is lost on the hill at $v = \sqrt{9.81\cdot40} = 19.8\unit{m/s} \approx 71\unit{km/h}$.

The critical speed does not depend on the mass, and $\sqrt{gr}$ has the dimensions $([L][T]^{-2}[L])^{1/2} = [L][T]^{-1}$ of a speed.

## Where on the surface it acts

The contact is spread over an area, and $\vec N$ is the sum of many small pushes. It can be replaced by a single force at one point, which need not lie under the middle of the body. Push a block of width $w$ with a horizontal force $F$ at height $h$ while friction holds it still. About a point of the base below the centre of mass, the push has [torque](../angular-momentum/torque.md) $Fh$; friction, acting along the base, has none, and neither has the weight. The normal force $N = mg$ must therefore act a distance $d$ ahead of the centre, with

$$
mg\,d = Fh \quad\Rightarrow\quad d = \frac{Fh}{mg}.
$$

The distance $d$ cannot exceed $w/2$, the edge of the base. If the balance asks for more, that is if $F > mgw/(2h)$, the block tips over. High pushes on narrow bodies topple them, as anyone who has moved a wardrobe knows.

## Common mistakes

- **"$N = mg$."** This is the result for one case, a level surface with no vertical acceleration and no other vertical force. Always derive $N$ from the equation perpendicular to the surface.
- **"The normal force is the reaction to the weight."** On a resting book they are equal and opposite, but they are not a third-law pair: they act on the same body and are of different kinds. The partner of the table's push on the book is the book's push on the table; the partner of the weight is the book's pull on the Earth.
- **Keeping $N < 0$.** A negative value means that contact has been lost. Set $N = 0$ and solve again.
- **"The normal force does no work."** True for a fixed surface, where the motion is perpendicular to $\vec N$. The floor of a rising elevator does do work on its passengers.

The model has limits too. It treats bodies as rigid, so it does not describe the brief contact forces of [collisions](collisions.md), where the deformation matters. It also cannot tell how the load is shared between the four legs of a rigid table: there are more unknown forces than equations, and the answer depends on small deformations.

## Connections

This page builds on [forces in mechanics](forces-in-mechanics.md). The normal force sets the scale of friction: both the maximum [static friction](static-friction.md) and the [kinetic friction](kinetic-friction.md) are proportional to it. Tilted, it helps a car round a banked curve in the [dynamics of circular motion](dynamics-of-circular-motion.md). Analytical mechanics makes the idea of a constraint force general, and computes such forces with [Lagrange multipliers](../lagrangian-mechanics/constraint-forces-and-lagrange-multipliers.md).
