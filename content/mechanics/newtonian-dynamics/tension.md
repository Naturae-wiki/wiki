---
id: mechanics/newtonian-dynamics/tension
title: "Tension"
summary: "The force transmitted by strings, ropes and cables, with ideal massless strings and pulleys."
prerequisites: [mechanics/newtonian-dynamics/forces-in-mechanics]
tags: [dynamics, contact-forces]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Transmission of Forces by Low-Mass Objects\": tension in light ropes."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"Transmission of forces by low-mass objects\"."
  - title: "Capstan equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Capstan_equation"
    license: "CC-BY-SA-4.0"
    note: "Friction of a rope on a post: assumptions and the factor for two turns at 0.3."
aliases: [tensione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Tie a rope to a sledge and pull: the sledge moves although your hand never touches it. The rope carries the force from one end to the other. Every short piece of it is pulled both ways by its neighbours, like a person in the middle of a human chain, and the strength of that pull is the **tension** $T$. The picture to keep in mind is an imaginary cut. If you could cut the rope at a point, the tension there is the force with which you would have to hold the two loose ends together. This page says when the tension is the same all along a rope, when it is not, and what happens at pulleys and angles.

## What tension is

Imagine a rope divided at a point $P$. The part on one side pulls the part on the other with a force of magnitude $T$, in newtons, and by the [third law](newtons-laws.md) it is pulled back equally hard. Three properties follow from the nature of a flexible rope.

- The force acts **along the rope**, since a flexible rope bends instead of resisting a sideways force.
- It can only **pull**: $T \ge 0$. A rope that would have to push goes slack.
- At its ends the rope pulls on the bodies attached to it, always away from the body and into the rope.

Tension is a magnitude, not a vector. The same rope pulls the body at its left end to the right and the one at its right end to the left.

Its origin is elastic. A loaded rope is very slightly stretched, its fibres are pulled apart, and the forces between molecules pull back, as in a very stiff [spring](spring-force.md). In most problems the stretch is negligible and the rope is taken as **inextensible**. The tension is then found from the equations of motion, like the [normal force](normal-force.md).

## Light ropes and heavy ropes

Consider a straight piece of rope of mass $\Delta m$, moving along its own length with acceleration $a$. The rope ahead pulls it with $T_2$ and the rope behind with $T_1$. If no other force acts along the rope, Newton's second law gives

$$
T_2 - T_1 = \Delta m\,a .
$$

For an **ideal, massless rope** $\Delta m = 0$, so $T_1 = T_2$: the tension is the same everywhere, even while the rope accelerates. This is why a light rope can be treated as a device that hands a force on unchanged.

For a rope with mass the tension must vary. Let a uniform rope of mass $m_r$ and length $L$ pull a block of mass $M$ over a frictionless floor with acceleration $a$. Cut the rope at a distance $s$ from the block. The tension there is the only horizontal force on everything behind the cut, namely the block and a mass $m_r s/L$ of rope:

$$
T(s) = \left(M + m_r\frac{s}{L}\right)a .
$$

**Worked example.** With $M = 10\unit{kg}$, $m_r = 2.0\unit{kg}$ and $a = 1.5\unit{m/s^2}$, the tension is $Ma = 15\unit{N}$ at the block and $(M + m_r)a = 18\unit{N}$ at the pulled end. The extra $3\unit{N}$ accelerate the rope itself.

![A 10 kg block pulled at 1.5 m/s² over a frictionless floor by a 4 m rope. The tension at the cut must accelerate everything to its left. With a massless rope (dashed) it is 15 N everywhere; with a 2 kg rope (solid) it rises from 15 N at the block to 18 N at the pulled end.](../../../figures/mechanics/newtonian-dynamics/tension-along-rope.svg)

A rope hanging at rest works in the same way, with $g$ in place of $a$: at each point the tension equals the weight of everything below. If an $80\unit{kg}$ climber hangs on a rope of $4.0\unit{kg}$, the tension is $785\unit{N}$ at the climber and $824\unit{N}$ at the anchor. As a check, for $m_r \ll M$ both formulas return a constant tension, so "massless" really means "much lighter than the load".

## Ropes at an angle

A load of mass $m$ hangs at rest from two equal ropes, each at an angle $\theta$ to the horizontal. The horizontal components $T\cos\theta$ cancel. Vertically the two components $T\sin\theta$ hold the weight:

$$
2T\sin\theta = mg \quad\Rightarrow\quad T = \frac{mg}{2\sin\theta} .
$$

![A load hanging from two ropes: the vertical components of the two tensions add up to the weight, so shallow ropes need large tensions.](../../../figures/mechanics/newtonian-dynamics/tension-two-ropes.svg)

For a $5.0\unit{kg}$ lamp, of weight $49\unit{N}$:

| $\theta$ | $T$ |
|---|---|
| $90^\circ$ | $24.5\unit{N}$ |
| $30^\circ$ | $49\unit{N}$ |
| $10^\circ$ | $141\unit{N}$ |
| $1^\circ$ | $1405\unit{N}$ |

At $90^\circ$ the ropes are vertical and share the weight. At $30^\circ$ *each* carries as much as the full weight, because most of its pull goes into opposing the other rope. As $\theta \to 0$ the tension grows without limit: a perfectly horizontal rope has no vertical component and cannot hold up anything. A washing line always sags, and pulling it tighter only makes the sag smaller.

## Pulleys

A pulley changes the direction of a rope. Let the tensions on its two sides be $T_1$ and $T_2$, its radius $R$ and its moment of inertia $I$. The rope turns the pulley with a net [torque](../angular-momentum/torque.md) $(T_1 - T_2)R$, and if the bearing has no friction this equals $I\alpha$, with $\alpha$ the angular acceleration. For a massless pulley $I = 0$, so $T_1 = T_2$: an **ideal pulley** turns the pull without changing its size.

The rope also presses on the pulley. If the two sides are parallel and both hang down, they pull it down with $2T$, and the support must carry this. Read upside down, this is a way to gain force: a load hung on a *moving* pulley is held by two strands, so $2T = mg$ and the hand needs to pull with only half the weight. With $n$ strands supporting the load the pull is $mg/n$, but $n$ times as much rope must be drawn in, as explained in [simple machines](../work-and-energy/simple-machines.md).

## When friction acts along the rope

If a rope is wrapped around a post that does not turn, [static friction](static-friction.md) acts along it and the tension changes even in a massless rope. A piece that turns through a small angle $\dd\varphi$ is pulled at its two ends in directions that differ by $\dd\varphi$; the two pulls add up to $2T\sin(\dd\varphi/2) = T\,\dd\varphi$ towards the post, which is the normal force. At the point of slipping, friction changes the tension by $\dd T = \mu_s T\,\dd\varphi$. Separating variables and integrating over the total angle $\varphi$, in radians,

$$
\int_{T_\text{hold}}^{T_\text{load}}\frac{\dd T}{T} = \mu_s\varphi \quad\Rightarrow\quad T_\text{load} = T_\text{hold}\,e^{\mu_s\varphi} .
$$

With $\mu_s = 0.3$ and two full turns, $\varphi = 4\pi$, the factor is $e^{3.77} = 43$: a hand pulling with $23\unit{N}$ can hold about $1000\unit{N}$. Sailors use this to hold a ship with a few turns around a bollard. For $\mu_s \to 0$ the factor is 1, and the smooth post behaves like an ideal pulley.

## Common mistakes

- **Adding the pulls at the two ends.** In a tug of war with $500\unit{N}$ on each side, the tension is $500\unit{N}$, not $1000\unit{N}$. A wall holding one end would do the same job.
- **Setting $T = mg$ for a hanging body.** This is true only without vertical acceleration. If the body accelerates upward with $a$, $T = m(g + a)$.
- **Using the same tension on two sides of anything.** It holds for a light rope over an ideal pulley. Two different ropes tied at a knot, a heavy pulley or a rough post all break it.
- **Letting a rope push.** If a calculation gives $T < 0$, the rope is slack: set $T = 0$ and solve again.

## Connections

This page builds on [forces in mechanics](forces-in-mechanics.md). Tension links the accelerations of [connected bodies](connected-bodies.md) such as the Atwood machine, and supplies the centripetal force for a ball on a string in the [dynamics of circular motion](dynamics-of-circular-motion.md). In a string under tension it is the restoring force of [waves on a string](../mechanical-waves/waves-on-a-string.md).
