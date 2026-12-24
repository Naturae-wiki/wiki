---
id: mechanics/gravitation-and-central-forces/gravitational-field
title: "Gravitational field"
summary: "The field g produced by masses, and its superposition."
prerequisites: [mechanics/gravitation-and-central-forces/universal-gravitation]
tags: [gravity, fields]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 10, section \"The gravitational field\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Vector Addition of Gravitational Forces\"."
aliases: [campo gravitazionale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Hold a stone at some point near the Earth and it is pulled down. Take the stone away: is anything left at that point? The idea of a field is to answer yes. The masses around it give every point of space a definite property, an arrow $\vec g$, which says what would happen to *any* body placed there. The problem of gravity then splits in two: first find the arrows produced by the sources, then ask how a body responds to the arrow where it sits. The picture to keep in mind is a weather map of the wind: an arrow at every place, whether or not there is a leaf there to be blown.

## Definition

The **gravitational field** at the point $\vec r$ is the gravitational force per unit mass on a small test mass $m$ placed there:

$$
\vec g(\vec r) = \frac{\vec F}{m}.
$$

Here $\vec F$ is the force in newtons and $m$ is in kilograms, so $\vec g$ is measured in $\mathrm{N/kg}$, the same unit as $\mathrm{m/s^2}$. "Small" means that the test mass must not disturb the sources it is probing.

The definition makes sense because, by the law of [universal gravitation](universal-gravitation.md), $\vec F$ is proportional to $m$. The ratio does not depend on the test mass, and $\vec g$ belongs to the place and not to the probe. By Newton's second law a body subject to gravity alone has acceleration $\vec a = \vec F/m = \vec g$: **the field is the acceleration of free fall at that point**, the same for a feather and a hammer.

## Field of a point mass

A mass $M$ at the origin pulls a test mass $m$ at $\vec r = r\,\vers r$ with $\vec F = -GMm\,\vers r/r^2$. Dividing by $m$,

$$
\vec g(\vec r) = -\frac{GM}{r^2}\,\vers{r},
$$

where $G = 6.674\times10^{-11}\unit{N\,m^2/kg^2}$ and $\vers r$ points away from $M$. The field points towards the mass, has the same strength everywhere on a sphere around it, and is four times weaker at twice the distance. By the [shell theorem](shell-theorem.md) the same formula holds outside any spherically symmetric body, with $r$ measured from its centre.

For the Earth, $GM_\oplus = 3.986\times10^{14}\unit{m^3/s^2}$. At the surface, $r = 6.371\times10^6\unit{m}$, this gives $9.82\unit{N/kg}$; at the distance of the Moon, $3.844\times10^8\unit{m}$, it gives $2.70\times10^{-3}\unit{N/kg}$.

## Superposition

Forces add as vectors, so fields do too. Masses $M_i$ at the points $\vec r_i$ produce

$$
\vec g(\vec r) = -\sum_i\frac{GM_i}{|\vec r - \vec r_i|^3}\,(\vec r - \vec r_i).
$$

The cube in the denominator is not a new law: one power of it turns $\vec r - \vec r_i$ into a unit vector. A continuous body of density $\rho$ (in $\mathrm{kg/m^3}$) is cut into pieces of mass $\rho(\vec r\,')\,\dd V'$, and the sum becomes an integral,

$$
\vec g(\vec r) = -G\int\rho(\vec r\,')\,\frac{\vec r - \vec r\,'}{|\vec r - \vec r\,'|^3}\,\dd V' .
$$

**Example: a ring.** A thin uniform ring of mass $M$ and radius $a$ lies in the plane $z = 0$, centred on the origin. At a point on its axis, at height $z$, every element $\dd M$ is at the same distance $\sqrt{z^2 + a^2}$. Its field has strength $G\,\dd M/(z^2 + a^2)$. The components perpendicular to the axis cancel between opposite elements; the component along the axis is the strength times $z/\sqrt{z^2 + a^2}$. Adding up all the elements,

$$
g_z = -\frac{GMz}{(z^2 + a^2)^{3/2}} .
$$

Two limits check it. Far away, $z \gg a$, it becomes $-GM/z^2$, the field of a point mass. At the centre, $z = 0$, it vanishes, as symmetry demands.

## Worked example: two stars

Star 1 has two solar masses and star 2 has one; they are $8\unit{AU}$ apart, where $1\unit{AU} = 1.496\times10^{11}\unit{m}$. Find the field at a point $P$ that is $6\unit{AU}$ directly above star 2. By Pythagoras, $P$ is $10\unit{AU}$ from star 1.

One solar mass at $1\unit{AU}$ gives a field $GM_\odot/(1\unit{AU})^2 = 5.931\times10^{-3}\unit{N/kg}$. So

- star 1: $g_1 = 5.931\times10^{-3}\cdot 2/10^2 = 1.186\times10^{-4}\unit{N/kg}$, along the direction $(-0.8, -0.6)$;
- star 2: $g_2 = 5.931\times10^{-3}\cdot 1/6^2 = 1.648\times10^{-4}\unit{N/kg}$, along $(0, -1)$.

Adding components, $g_x = -0.8\,g_1 = -0.949\times10^{-4}$ and $g_y = -0.6\,g_1 - g_2 = -2.359\times10^{-4}\unit{N/kg}$. The total has strength $\sqrt{g_x^2 + g_y^2} = 2.54\times10^{-4}\unit{N/kg}$ and points $21.9^\circ$ away from the vertical, towards star 1. Adding the strengths as numbers would have given $2.83\times10^{-4}\unit{N/kg}$, which is wrong because the two arrows are not parallel. The left panel of the figure is this calculation drawn to scale.

![Left: the fields of two stars at the point $P$ add as arrows; the total is the diagonal of the parallelogram and points at neither star. Right: strengths of the Earth's field (solid) and the Moon's field (dashed) along the line between their centres, on a logarithmic scale. They are equal, and opposite in direction, at 0.90 of the way to the Moon.](../../../figures/mechanics/gravitation-and-central-forces/field-vector-addition.svg)

## Where two fields cancel

Between two masses the fields point in opposite directions, so somewhere they cancel. Let $d$ be the distance from Earth to Moon and $x$ the distance of the null point from the Earth. Equal strengths require

$$
\frac{GM_\oplus}{x^2} = \frac{GM_\text{m}}{(d - x)^2}
\quad\Rightarrow\quad
\frac{x}{d - x} = \sqrt{\frac{M_\oplus}{M_\text{m}}} = q
\quad\Rightarrow\quad
x = \frac{q}{1 + q}\,d .
$$

The mass ratio is $81.3$, so $q = 9.02$ and $x = 0.900\,d$: the point lies $3.46\times10^8\unit{m}$ from the Earth, and there each field has strength $3.3\times10^{-3}\unit{N/kg}$. For equal masses the formula gives $x = d/2$, as it must. This is not one of the [Lagrange points](lagrange-points.md), which take into account that Earth and Moon circle each other.

## Field lines

A map of the field can be drawn with **field lines**, curves tangent to $\vec g$ at every point.

![Field lines of the gravitational field of two masses, the left one larger. Arrows point towards the masses; between them is the point where the two fields cancel, and the lines turn aside before reaching it.](../../../figures/mechanics/gravitation-and-central-forces/gravitational-field-lines.svg)

Gravity only attracts, so field lines come in from infinity and end on masses; none starts on a mass. Two lines cannot cross where $\vec g \neq 0$, because the field has one direction at each point. If lines are drawn in proportion to the mass they end on, their crowding in space also shows the strength of the field. (The figure above shows directions only: its lines are spaced for legibility.) The exact statement behind this counting is [Gauss's law for gravity](gausss-law-for-gravity.md).

## Common mistakes and limits

- **Adding strengths instead of vectors**, as in the example above.
- **Reading a field line as a trajectory.** The line gives the acceleration, not the velocity. A planet on a circular orbit crosses the field lines at right angles.
- **Thinking $\vec g$ needs a body to act on.** The field is defined at every point, occupied or not.
- **Including the test mass's own field.** A body does not pull itself; $\vec g$ is due to all the *other* masses.

In Newton's theory the field responds instantly everywhere when a mass moves. General relativity corrects this: changes travel at the speed of light, as gravitational waves. For slow, weak sources such as those in the Solar System, the Newtonian field is an excellent approximation.

## Connections

The field is minus the gradient of a scalar, the [gravitational potential](gravitational-potential.md), which is often easier to compute. Near the ground $\vec g$ is nearly uniform and gives a body its [weight](../newtonian-dynamics/weight.md). The way $\vec g$ changes from place to place produces the [tides](tides.md), and small local variations of it are what [gravimetry](../../geophysics/solid-earth/gravimetry.md) measures.
