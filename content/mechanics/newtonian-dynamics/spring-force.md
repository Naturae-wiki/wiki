---
id: mechanics/newtonian-dynamics/spring-force
title: "Spring force and Hooke's law"
summary: "The restoring force of an ideal spring, F = -k x, and springs in series and in parallel."
prerequisites: [mechanics/newtonian-dynamics/forces-in-mechanics]
tags: [dynamics, elasticity, springs]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Objects Under Strain\": Hooke's law."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.5 \"Simple Harmonic Motion\": Hooke's law and spring constant."
  - title: "Hooke's law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hooke%27s_law"
    license: "CC-BY-SA-4.0"
    note: "History (ut tensio, sic vis, 1678), linear approximation, limits of validity."
aliases: [forza elastica e legge di Hooke, legge di Hooke, forza elastica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Pull on a spring and it pulls back; pull twice as far and it pulls back twice as hard; squeeze it and it pushes. A spring always tries to return to its natural length, with a force proportional to how far it is from it. Robert Hooke published this in 1678 as *ut tensio, sic vis*, "as the extension, so the force". The picture to keep in mind is a straight line through the origin: force against extension. The law matters far beyond coils of wire, because almost anything solid, when slightly deformed, responds in the same way.

## Hooke's law

Fix one end of a spring and attach a body to the other. Let $x$ be the extension, the length of the spring minus its natural length: $x > 0$ when stretched, $x < 0$ when compressed. The force of the spring on the body, along the axis of $x$, is

$$
F = -kx .
$$

Here $F$ is in newtons, $x$ in metres, and $k > 0$ is the **spring constant** in $\mathrm{N/m}$. A large $k$ means a stiff spring. The minus sign makes the force **restoring**: when $x$ is positive $F$ is negative, and the reverse, so it always points back towards $x = 0$. For a spring along the unit vector $\vers u$, pointing from the fixed end to the body, $\vec F = -kx\,\vers u$.

The force that *you* must apply to hold the spring extended is the opposite one, $+kx$. An ideal spring has no mass, so the forces at its two ends are equal and opposite: it pulls on the wall as hard as on the body.

![Hooke's law: the spring force is proportional to the extension and opposite to it. Beyond the elastic limit the straight line no longer holds.](../../../figures/mechanics/newtonian-dynamics/hookes-law.svg)

## Why a straight line

Hooke's law is not a fundamental law but the first term of an expansion. Let $F(x)$ be any smooth force that vanishes at the equilibrium position $x = 0$. Its Taylor series is

$$
F(x) = F(0) + F'(0)\,x + \tfrac12F''(0)\,x^2 + \dots
$$

The first term is zero by assumption. If $F'(0)$ is not zero, the second dominates when $x$ is small enough, and $F(x) \approx -kx$ with $k = -F'(0)$. If the equilibrium is stable, the force points back and $k > 0$. The atoms of a solid sit at such equilibrium positions, so small deformations of a beam, a table top or a molecule obey Hooke's law too. The approximation is good while the neglected term is small compared with the one kept, that is for $|x| \ll 2\,|F'(0)/F''(0)|$.

For a straight wire or bar, the constant follows from the material and the shape: $k = EA/L$, with $E$ the Young's modulus of the material in pascals, $A$ the cross-section and $L$ the length. A steel wire $1\unit{m}$ long and $1\unit{mm}$ thick, with $E = 2.0\times10^{11}\unit{Pa}$, has $k \approx 1.6\times10^5\unit{N/m}$. A $5\unit{kg}$ load stretches it by only $0.3\unit{mm}$, which is why wires and ropes are usually treated as inextensible.

## Worked example: measuring k and using it

Hang a mass $m$ from a vertical spring and let it come to rest. The spring pulls up with $kx_0$, the [weight](weight.md) pulls down with $mg$, and equilibrium gives

$$
kx_0 = mg \quad\Rightarrow\quad k = \frac{mg}{x_0} .
$$

A $0.50\unit{kg}$ mass stretches a spring by $x_0 = 4.0\unit{cm}$, so $k = 0.50\cdot9.81/0.040 = 123\unit{N/m}$. The spring is now a force meter. If an unknown object stretches it by $6.5\unit{cm}$, its weight is $122.6\cdot0.065 = 7.97\unit{N}$ and its mass $7.97/9.81 = 0.81\unit{kg}$.

Gravity does not change the behaviour of the spring, only its resting point. Move the hanging mass a further distance $y$ down from equilibrium. The net downward force is $mg - k(x_0 + y) = -ky$, since $mg = kx_0$. Measured from the new equilibrium, the law is again Hooke's, with the same $k$.

## Springs in parallel and in series

**In parallel** two springs are side by side and share the same extension $x$. Their forces add, $F = -k_1x - k_2x = -(k_1 + k_2)x$, so together they act as one spring with

$$
k = k_1 + k_2 .
$$

**In series** they are joined end to end. The junction has no mass, so the forces on it must balance: both springs carry the same pull $P$. What adds is the extension, $x = x_1 + x_2 = P/k_1 + P/k_2$. Setting this equal to $P/k$,

$$
\frac1k = \frac1{k_1} + \frac1{k_2} .
$$

The figure hangs the $0.50\unit{kg}$ mass on springs identical to the one measured above. One spring stretches by $4.0\unit{cm}$. Two in parallel each carry half the load and stretch by $2.0\unit{cm}$. Two in series each carry the whole load and stretch by $4.0\unit{cm}$ each, $8.0\unit{cm}$ in all.

![The same 0.50 kg load on one spring of constant $k = 123$ N/m, on two such springs in parallel and on two in series, drawn to scale. The extensions, measured from the dashed lines, are 4.0, 2.0 and 8.0 cm, so the combinations have constants $k$, $2k$ and $k/2$.](../../../figures/mechanics/newtonian-dynamics/springs-series-parallel.svg)

It follows that cutting a spring makes it stiffer. A uniform spring is a chain of $n$ equal pieces in series, each of constant $k'$, so $1/k = n/k'$ and $k' = nk$. Half a spring is twice as stiff as the whole.

**Checks.** In series, if $k_2 \to \infty$ the second spring becomes a rigid rod and $k \to k_1$, as it should. The combination is always softer than the softer of the two, and a parallel pair is always stiffer than the stiffer one.

## Limits of the model

- **Elastic limit.** Stretched too far, a real spring does not return to its original length: the metal has deformed permanently. For many materials the straight line bends even before that point.
- **Non-Hookean materials.** Rubber bands follow no straight line except for very small extensions, and give back less force on the way in than they needed on the way out.
- **Closed coils.** Compressed until its coils touch, a spring suddenly becomes almost rigid.
- **Massive springs.** A heavy spring hanging from a hook stretches under its own weight, more at the top than at the bottom, and the forces at the two ends differ.

## Common mistakes

- **Using the length instead of the extension.** In $F = -kx$, $x$ is measured from the natural length, not from the fixed end.
- **Losing the sign.** For magnitudes write $kx$; in an equation of motion keep $-kx$, or the spring will push the body away for ever.
- **Swapping the rules for series and parallel.** Springs in parallel add like *resistors in series*. Ask what is shared: the same extension, or the same force.
- **Doubling the force because both ends are pulled.** A spring pulled with $10\unit{N}$ at each end carries $10\unit{N}$, not $20\unit{N}$, just as when one end is fixed to a wall.

## Connections

This page builds on [forces in mechanics](forces-in-mechanics.md). A mass on a spring is the [harmonic oscillator](../oscillations/harmonic-oscillator.md), with angular frequency $\omega = \sqrt{k/m}$; its units check, since $\mathrm{N/m}$ divided by $\mathrm{kg}$ is $\mathrm{s^{-2}}$. The Taylor argument is the basis of [small oscillations](../oscillations/small-oscillations.md) about any stable equilibrium. The spring force is conservative, and the area under its straight line gives the [elastic potential energy](../work-and-energy/elastic-potential-energy.md) $\tfrac12kx^2$.
