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
The **gravitational field** $\vec g(\vec r)$ is the gravitational force per unit mass that a small test mass would feel at the point $\vec r$. It describes gravity as a property of space around the masses that produce it.

## Definition

$$
\vec g(\vec r) = \frac{\vec F}{m}
$$

where $\vec F$ is the gravitational force on a test mass $m$ at $\vec r$. Its unit is $\mathrm{N/kg} = \mathrm{m/s^2}$: the field is the acceleration a body would have in free fall at that point.

## Field of a point mass

From [universal gravitation](universal-gravitation.md), a mass $M$ at the origin produces

$$
\vec g(\vec r) = -\frac{GM}{r^2}\,\vers{r}
$$

pointing towards $M$, with magnitude falling off as $1/r^2$.

## Superposition

The fields of several masses add as vectors:

$$
\vec g(\vec r) = -\sum_i\frac{GM_i}{|\vec r - \vec r_i|^2}\,\frac{\vec r - \vec r_i}{|\vec r - \vec r_i|}
$$

and for a continuous distribution with density $\rho$,

$$
\vec g(\vec r) = -G\int\rho(\vec r\,')\,\frac{\vec r - \vec r\,'}{|\vec r - \vec r\,'|^3}\,\dd V'
$$

**Example.** Halfway between the Earth and the Moon, at $1.92\times10^8\unit{m}$ from each, the Earth's field is $GM_\oplus/r^2 \approx 1.08\times10^{-2}\unit{m/s^2}$ and the Moon's is $81$ times smaller and opposite. The two fields cancel at about $90\,\%$ of the way to the Moon.

![Field lines of the gravitational field of two masses: they point towards the masses and the fields add as vectors.](../../../figures/mechanics/gravitation-and-central-forces/gravitational-field-lines.svg)

## Field lines

Field lines are drawn tangent to $\vec g$, ending on masses. Their density is proportional to the field strength. Since gravity is always attractive, field lines never start on a mass: they come in from infinity and end on it.

## Why a field

In Newton's theory the field is a convenient way of writing the force. In general relativity, and for electromagnetism, fields are physical entities in their own right that carry energy and propagate at finite speed: changes in a mass distribution are felt elsewhere only after a delay, carried by gravitational waves.

## Related pages

The field is the gradient of the [gravitational potential](gravitational-potential.md); its flux obeys [Gauss's law for gravity](gausss-law-for-gravity.md); spherical bodies produce the field of a point mass outside them ([shell theorem](shell-theorem.md)).
