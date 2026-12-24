---
id: electromagnetism/electrostatics-in-vacuum/electric-field
title: Electric field
summary: The vector field giving the force per unit charge at each point, built by superposing the fields of charges.
prerequisites: [electromagnetism/electrostatics-in-vacuum/coulombs-law]
tags: [electromagnetism, electrostatics, electric-field, superposition, field-lines]
aliases: [campo elettrico, campo elettrostatico]
references:
  - title: Electric field
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electric_field
    license: CC-BY-SA-4.0
    note: Checked the definition by a test charge, the units, superposition, the integrals over volume, surface and line charge, and the conventions for field lines.
  - title: Vacuum permittivity
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Vacuum_permittivity
    license: CC-BY-SA-4.0
    note: Checked the value of the vacuum permittivity used in the numerical examples.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Coulomb's law speaks of pairs: this charge pushes that one. The electric field splits the story in two. First, charges fill the space around them with something, a vector attached to every point. Then any other charge, wherever it is placed, responds to the vector at its own position, without needing to know which charges made it. A weather map works in the same way: it shows the wind at each place, and a sailor needs only the arrow where the boat is.

At first this is only bookkeeping, a way to compute the sources once and reuse the result for any charge. It becomes physics when charges move: changes in the field travel at the speed of light and carry energy and momentum, so the field is as real as the particles.

## Definition and units

Place a small charge $q_0$, a **test charge**, at rest at the point $\vec r$ and measure the electric force $\vec F$ on it. The **electric field** at that point is

$$
\vec E(\vec r) = \frac{\vec F}{q_0}
$$

It is measured in newtons per coulomb ($\mathrm{N/C}$), a unit more often written as volts per metre ($\mathrm{V/m}$); the two are identical, because one volt is one joule per coulomb. The field points along the force on a *positive* charge.

By [Coulomb's law](coulombs-law.md) the force on $q_0$ is proportional to $q_0$, so the ratio does not depend on the test charge at all. In practice a large test charge could push the source charges out of place and so change the very field being measured; that is why the test charge is taken to be small.

Read the other way, the definition gives the force on any charge $q$ in a known field:

$$
\vec F = q\vec E
$$

For $q > 0$ the force is along $\vec E$; for $q < 0$, as for an electron, it is opposite. Here $\vec E$ is the field of all the *other* charges: a point charge does not push itself.

## The field of given charges

**One point charge.** Dividing Coulomb's force by the test charge, a charge $q$ at $\vec r'$ produces

$$
\vec E(\vec r) = \frac{1}{4\pi\varepsilon_0}\,\frac{q}{R^2}\,\vers R,\qquad \vec R = \vec r - \vec r'
$$

where $R = |\vec R|$ is the distance from the source to the point of observation, $\vers R = \vec R/R$, and $\varepsilon_0 = 8.854\times10^{-12}\unit{C^2/(N\,m^2)}$. The field points away from a positive charge and towards a negative one.

**Several point charges.** Forces superpose, and dividing a sum of forces by $q_0$ gives a sum of fields:

$$
\vec E(\vec r) = \frac{1}{4\pi\varepsilon_0}\sum_i q_i\,\frac{\vec r - \vec r_i}{|\vec r - \vec r_i|^3}
$$

**A continuous distribution.** Bulk matter contains so many charges that a density describes them better. Cut the charged region into pieces small enough to count as points, each carrying $\dd q$, and let the sum become an integral:

$$
\vec E(\vec r) = \frac{1}{4\pi\varepsilon_0}\int \frac{\vec r - \vec r'}{|\vec r - \vec r'|^3}\,\dd q
$$

where $\dd q = \rho\,\dd V'$ for a volume density $\rho$ ($\mathrm{C/m^3}$), $\dd q = \sigma\,\dd A'$ for a surface density $\sigma$ ($\mathrm{C/m^2}$), and $\dd q = \lambda\,\dd\ell'$ for a line density $\lambda$ ($\mathrm{C/m}$). The primed position runs over the sources, the unprimed one stays fixed where we want the field. This is an integral of vectors, to be done component by component, and symmetry often kills some components before any integration.

## Derivation: from a ring to a disc to a plane

**A ring on its axis.** A thin ring of radius $a$ carries a charge $Q$ spread evenly. Find the field on the axis, a distance $x$ from the centre. Every element $\dd q$ of the ring is at the same distance $s = \sqrt{x^2 + a^2}$ from the point and gives a field of magnitude $\dd E = \dd q/(4\pi\varepsilon_0s^2)$.

The element diametrically opposite gives a field with the same axial component and the opposite sideways component, so the sideways parts cancel in pairs. The axial component is $\dd E$ times $\cos\alpha = x/s$, where $\alpha$ is the angle between the axis and the line to the element. Neither $x$ nor $s$ changes along the ring, so they come out of the integral:

$$
E_x = \frac{1}{4\pi\varepsilon_0}\,\frac{x}{s^3}\int\dd q = \frac{1}{4\pi\varepsilon_0}\,\frac{Qx}{(x^2 + a^2)^{3/2}}
$$

The field is zero at the centre, by symmetry, and tends to zero far away, so it has a maximum in between. Setting the derivative to zero,

$$
\frac{\dd}{\dd x}\,\frac{x}{(x^2 + a^2)^{3/2}} = \frac{(x^2 + a^2) - 3x^2}{(x^2 + a^2)^{5/2}} = \frac{a^2 - 2x^2}{(x^2 + a^2)^{5/2}} = 0
$$

gives $x = a/\sqrt2$.

**A disc on its axis.** Build a disc of radius $b$ and uniform surface density $\sigma$ from rings of radius $a$ and width $\dd a$, each with charge $\dd Q = \sigma\,2\pi a\,\dd a$. For $x > 0$,

$$
E_x = \frac{\sigma x}{2\varepsilon_0}\int_0^b\frac{a\,\dd a}{(x^2 + a^2)^{3/2}} = \frac{\sigma x}{2\varepsilon_0}\left[-\frac{1}{\sqrt{x^2 + a^2}}\right]_0^b = \frac{\sigma}{2\varepsilon_0}\left(1 - \frac{x}{\sqrt{x^2 + b^2}}\right)
$$

**An infinite plane.** Let $b \to \infty$ at fixed $x$: the second term vanishes and

$$
E = \frac{\sigma}{2\varepsilon_0}
$$

directed away from the plane if $\sigma > 0$. The distance has dropped out: the field is **uniform** on each side. Moving away weakens the push of each patch, but the patches farther out now push at a less oblique angle, and the two effects balance exactly. Close to any flat, uniformly charged sheet, and far from its edges, this is a good approximation.

## Field lines

A **field line** is a curve whose tangent at each point is along $\vec E$. Lines start on positive charges, or at infinity, and end on negative charges, or at infinity; a few exceptional lines run into, or out of, a point where $\vec E = 0$. They never cross at a point where $\vec E \neq 0$, since the field there has only one direction. In three dimensions, if the number of lines leaving each charge is proportional to the charge, the number of lines per unit area crossing a perpendicular surface is proportional to $|\vec E|$: crowded lines mean a strong field.

![Left: computed field lines in a plane through charges +2q and −q. Of the sixteen lines drawn from the positive charge, eight end on the negative one and eight go to infinity; the cross marks the point where the field is zero. Right: field on the axis of a charged ring (solid), with its maximum at 0.71 radii, and field of the same charge concentrated at the centre (dashed); far away the two agree](../../../figures/electromagnetism/electrostatics-in-vacuum/electric-field-lines-and-ring.svg)

## Worked examples

**Where is the field zero?** Put $+2q$ at $x = 0$ and $-q$ at $x = d$, as in the left panel. Between the charges both fields point to the right, so they cannot cancel. To the left of $+2q$ the larger charge is also the nearer one, and always wins. To the right of $-q$ cancellation is possible:

$$
\frac{2q}{x^2} = \frac{q}{(x - d)^2}\quad\Rightarrow\quad x = \sqrt2\,(x - d)\quad\Rightarrow\quad x = \frac{\sqrt2}{\sqrt2 - 1}\,d \approx 3.41\,d
$$

**Ring with numbers.** Take $a = 5.0\unit{cm}$ and $Q = 2.0\unit{nC}$. The maximum lies at $x = a/\sqrt2 = 3.5\unit{cm}$, where

$$
E_x = 8.988\times10^9\times\frac{(2.0\times10^{-9})(0.03536)}{(0.03536^2 + 0.050^2)^{3/2}}\unit{V/m} = 2.77\times10^3\unit{V/m}
$$

At $x = 50\unit{cm}$ the formula gives $70.8\unit{V/m}$; a point charge of the same size would give $71.9\unit{V/m}$, only $1.5\%$ more.

**An electron in that field.** At the maximum an electron feels $eE = (1.602\times10^{-19}\unit{C})(2.77\times10^3\unit{V/m}) = 4.4\times10^{-16}\unit{N}$, towards the ring. Divided by its mass, $9.11\times10^{-31}\unit{kg}$, this is an acceleration of $4.9\times10^{14}\unit{m/s^2}$. Gravity is entirely negligible for electrons and ions in everyday fields.

## Checks

- **Dimensions.** $\sigma/\varepsilon_0$ has units $(\mathrm{C/m^2})/[\mathrm{C^2/(N\,m^2)}] = \mathrm{N/C}$.
- **Ring from far away.** For $x \gg a$, $(x^2 + a^2)^{3/2} \to x^3$ and $E_x \to Q/(4\pi\varepsilon_0x^2)$: a distant ring looks like a point.
- **Disc from far away.** For $x \gg b$, $x/\sqrt{x^2 + b^2} \approx 1 - b^2/(2x^2)$, so $E_x \approx \sigma b^2/(4\varepsilon_0x^2) = \sigma\pi b^2/(4\pi\varepsilon_0x^2)$, the field of a point charge $\sigma\pi b^2$.
- **Crossing the plane.** The field is $+\sigma/2\varepsilon_0$ on one side and $-\sigma/2\varepsilon_0$ on the other: the normal component jumps by $\sigma/\varepsilon_0$, a fact that returns for *conductors*.

## Common mistakes and limits

- **Taking the field to depend on the test charge.** The force does; the field does not.
- **Taking field lines for trajectories.** A line gives the direction of the force, hence of the acceleration, not of the velocity. A charge released from rest follows a line only if the line is straight.
- **Adding magnitudes.** Fields add as vectors. At the centre of the ring every element gives a strong field, and the sum is zero.
- **Reading the density of lines off a flat drawing.** The rule about crowded lines holds in space. A plane section, like the one above, gives only a rough impression.
- **Expecting a finite field at a point charge.** The formula diverges as $R \to 0$. The point charge is an idealization, valid at distances large compared with the size of the body.
- **Using these formulas for rapidly moving charges.** They hold for charges at rest. The definition $\vec F = q\vec E$ survives in general, for the electric part of the force.

## Connections

The field repackages [Coulomb's law](coulombs-law.md) in the same way as the [gravitational field](../../mechanics/gravitation-and-central-forces/gravitational-field.md) repackages Newton's law of gravitation. *Gauss's law* turns the counting of field lines into an exact statement about flux and recovers the field of the plane in two lines. The *electric potential* replaces the vector integral by a scalar one. The field also drives charges through matter (*current density*, *Ohm's law*), and it is one half of the *Lorentz force*.
