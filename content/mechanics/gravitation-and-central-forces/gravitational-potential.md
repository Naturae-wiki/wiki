---
id: mechanics/gravitation-and-central-forces/gravitational-potential
title: "Gravitational potential"
summary: "The potential energy per unit mass of the gravitational field, -GM/r for a point mass."
prerequisites: [mechanics/gravitation-and-central-forces/gravitational-field, mechanics/work-and-energy/potential-energy]
tags: [gravity, energy, potential]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, section \"Gravitational energy in general\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Work and Potential Energy\"."
aliases: [potenziale gravitazionale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A hiker needs two kinds of map. One would show at every place an arrow, giving the direction and steepness of the slope. The other, the one actually printed, shows a single number at every place, the height, from which every slope can be read off. For gravity the arrows are the [gravitational field](gravitational-field.md) $\vec g$ and the height is the **gravitational potential** $\phi$. One number per point carries the same information as three components, it adds without any vector geometry, and it answers questions about energy at once.

## Definition

The work done by gravity on a body that goes from one point to another does not depend on the path. For a point mass $M$ at the origin the reason can be written in one line. Along a small displacement $\dd\vec r$, the field $-GM\,\vers r/r^2$ does the work per unit mass

$$
\vec g\cdot\dd\vec r = -\frac{GM}{r^2}\,\vers r\cdot\dd\vec r = -\frac{GM}{r^2}\,\dd r ,
$$

because $\vers r\cdot\dd\vec r$ is just the change $\dd r$ in the distance from $M$. Sideways steps contribute nothing, so only the initial and final distances matter. A body of any shape is a sum of point masses, so the result holds for every static mass distribution.

A [potential energy](../work-and-energy/potential-energy.md) $U$ therefore exists. It is proportional to the mass $m$ of the body moved, and dividing by $m$ leaves a property of the place alone:

$$
\phi(\vec r) = \frac{U(\vec r)}{m}, \qquad \phi(B) - \phi(A) = -\int_A^B \vec g\cdot\dd\vec r .
$$

The minus sign makes $\phi$ rise when one moves against the field, as height does when one climbs. The unit of $\phi$ is $\mathrm{J/kg} = \mathrm{m^2/s^2}$. Only differences have physical meaning. For bodies of finite size the usual choice is $\phi = 0$ infinitely far away.

## Potential of a point mass

Bring a unit mass from infinity to the distance $r$ from $M$. With $\phi(\infty) = 0$,

$$
\phi(r) = -\int_\infty^r\left(-\frac{GM}{r'^2}\right)\dd r' = GM\left[-\frac{1}{r'}\right]_\infty^r = -\frac{GM}{r}, \qquad U = -\frac{GMm}{r}.
$$

Here $G = 6.674\times10^{-11}\unit{N\,m^2/kg^2}$ and $M$ is in kilograms. **Dimensions:** $GM/r$ has $[L]^3[T]^{-2}/[L] = [L]^2[T]^{-2}$, an energy per unit mass.

The sign deserves attention. The potential is negative everywhere because gravity attracts: a body falling in from rest at infinity gains kinetic energy, so its potential energy must drop below zero. A mass at $r$ sits at the side of a well, and $GM/r$ is the energy per kilogram needed to lift it out. By the [shell theorem](shell-theorem.md), the formula holds outside any spherically symmetric body.

## From the potential back to the field

The definition in terms of an integral can be inverted. For a small displacement, $\dd\phi = -\vec g\cdot\dd\vec r$, and this is what defines the [gradient](../../geometry/vector-and-tensor-calculus/gradient.md):

$$
\vec g = -\nabla\phi .
$$

**Check for the point mass.** With $r = \sqrt{x^2 + y^2 + z^2}$ one has $\partial r/\partial x = x/r$, so

$$
g_x = -\frac{\partial}{\partial x}\left(-\frac{GM}{r}\right) = -\frac{GM}{r^2}\,\frac{\partial r}{\partial x} = -\frac{GM}{r^2}\,\frac{x}{r},
$$

and likewise for $y$ and $z$. Together they are $-GM\,\vers r/r^2$, the field we started from.

The surfaces $\phi = \text{const}$ are the **equipotentials**, the contour lines of the hiker's map. Moving along one costs no work, so $\vec g$ has no component along it: the field is perpendicular to the equipotentials and points towards lower $\phi$. Between two surfaces that differ by $\Delta\phi$, the spacing is about $\Delta\phi/|\vec g|$, so crowded surfaces mean a strong field.

![Top: equipotentials around the Earth, drawn every 10 MJ/kg; the arrows show $\vec g$ at their tails, perpendicular to the circles and longer where the circles are crowded. Bottom: the potential against distance on the same horizontal scale. Equal steps down the vertical axis meet the curve at distances that spread out as the curve flattens.](../../../figures/mechanics/gravitation-and-central-forces/equipotentials-point-mass.svg)

As an example from the figure, the potential rises from $-30$ to $-20\unit{MJ/kg}$ between $r = 13\,290$ and $19\,930\unit{km}$. The average field there is $10^7/(6.64\times10^6) = 1.5\unit{N/kg}$.

## Near the surface: recovering mgh

At height $h$ above a planet of radius $R$,

$$
U(R + h) - U(R) = GMm\left(\frac1R - \frac{1}{R + h}\right) = \frac{GMm}{R^2}\,\frac{h}{1 + h/R} = \frac{mgh}{1 + h/R},
$$

with $g = GM/R^2$. This is exact. For $h \ll R$ the denominator is close to $1$, and the familiar [$mgh$](../work-and-energy/gravitational-potential-energy-near-the-earth.md) appears: it is the tangent to the true curve at the surface.

![Gravitational potential energy $-GMm/r$ outside a planet of radius $R$, and its linear approximation $mgh$ near the surface. The straight line always overestimates the climb.](../../../figures/mechanics/gravitation-and-central-forces/gravitational-potential.svg)

**Example.** Lifting a $1000\unit{kg}$ satellite from the Earth's surface ($R = 6.371\times10^6\unit{m}$, $g = 9.82\unit{m/s^2}$) to $h = 400\unit{km}$ gives $mgh = 3.93\times10^9\unit{J}$. The exact value is smaller by the factor $1 + 0.4/6.371 = 1.063$, that is $3.70\times10^9\unit{J}$. The error of $mgh$ is $h/R$: $6\,\%$ here, but only $0.0016\,\%$ for a climb of $100\unit{m}$.

## Worked example: the ridge between Earth and Moon

Potentials of several bodies add as plain numbers, $\phi = -\sum_i GM_i/r_i$. How fast must a probe leave the Earth to reach the Moon? Treat both as at rest, $3.844\times10^8\unit{m}$ apart. Along the line joining them $\phi$ climbs out of the Earth's well, passes a maximum where the two fields cancel, at $3.460\times10^8\unit{m}$ from the Earth and $3.84\times10^7\unit{m}$ from the Moon, and falls into the Moon's well. At that ridge

$$
\phi = -\frac{3.986\times10^{14}}{3.460\times10^8} - \frac{4.900\times10^{12}}{3.84\times10^7} = -(1.152 + 0.128)\times10^6 = -1.28\unit{MJ/kg}.
$$

At the Earth's surface $\phi = -62.58\unit{MJ/kg}$, of which the Moon contributes only $0.01$. Energy conservation gives the smallest launch speed, $v = \sqrt{2\cdot61.30\times10^6} = 11.07\unit{km/s}$, barely less than the $11.19\unit{km/s}$ needed to leave the Earth for good. Real trajectories must also allow for the motion of the Moon and for the atmosphere. Notice how little geometry the calculation needed: two distances and one sum, with no directions and no knowledge of the path.

## Poisson's equation

For a continuous distribution of density $\rho$, [Gauss's law for gravity](gausss-law-for-gravity.md) in differential form is $\nabla\cdot\vec g = -4\pi G\rho$. Inserting $\vec g = -\nabla\phi$,

$$
\nabla^2\phi = 4\pi G\rho ,
$$

which is [Poisson's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md); in empty space it reduces to $\nabla^2\phi = 0$. As a check, inside a uniform sphere of mass $M$ and radius $R$ the potential is $\phi = -GM(3R^2 - r^2)/(2R^3)$. Since $\nabla^2 r^2 = 6$, this gives $\nabla^2\phi = 3GM/R^3$, and with $M = \tfrac43\pi R^3\rho$ that equals $4\pi G\rho$.

## Common mistakes

- **"Zero field means zero potential."** At the centre of the uniform sphere $\vec g = 0$, but $\phi = -3GM/(2R)$, the deepest value of all. The field is the slope of $\phi$, not its value.
- **Confusing $\phi$ and $U$.** $U = m\phi$ belongs to a particular body; $\phi$ belongs to the place.
- **Losing the sign.** Going up, $\phi$ increases: it becomes *less negative*.
- **Counting the pair energy twice.** $-GMm/r$ is the energy of the two bodies together, not one share for each.

## Connections

The potential turns questions about motion into bookkeeping of energy: the [escape velocity](escape-velocity.md) is the speed that pays for the whole climb, and [orbital energy](orbital-energy.md) fixes the size of an orbit. Adding the energy of rotation gives the [effective potential](effective-potential.md). On the rotating Earth, the surface of a sea at rest is an equipotential of gravity plus the centrifugal term, called the *geoid*.
