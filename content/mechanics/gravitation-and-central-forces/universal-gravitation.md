---
id: mechanics/gravitation-and-central-forces/universal-gravitation
title: Law of universal gravitation
summary: "Every pair of masses attracts with a force proportional to the product of the masses and inversely proportional to the square of their distance; potential energy, surface gravity and escape speed follow."
prerequisites: [mechanics/newtonian-dynamics/newtons-laws]
tags: [gravitation, central-force, potential-energy]
aliases: [legge di gravitazione universale, gravitazione universale]
references:
  - title: "Newton's law of universal gravitation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Newton%27s_law_of_universal_gravitation"
    license: "CC-BY-SA-4.0"
    note: "Value of G, publication in 1687, Cavendish's experiment of 1798, limits of validity and the 43 arcseconds per century of Mercury."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
An apple falls from a tree; the Moon does not. In the seventeenth century that looked like two different kinds of physics, one for the ground and one for the sky. Newton's insight was that the Moon *is* falling: it keeps curving towards the Earth instead of flying off along a straight line, and what bends its path is the same pull that brings the apple down, only weakened by distance. The law he published in 1687 says how strong the pull is between any two bodies. This page states it, shows which observations force its form, tests it on the Moon, and draws the first consequences.

## The law

Two point masses $m_1$ and $m_2$, at positions $\vec r_1$ and $\vec r_2$, attract each other. Let $\vec r = \vec r_2 - \vec r_1$ be the vector from the first to the second, $r = |\vec r|$ their distance in metres, and $\vers r = \vec r/r$ the unit vector along it. The force on $m_2$ due to $m_1$, in newtons, is

$$
\vec F_{2} = -\frac{G\,m_1 m_2}{r^2}\,\vers r ,
$$

with the masses in kilograms and the **gravitational constant** $G = 6.674\times 10^{-11}\unit{N\,m^2/kg^2}$. The minus sign says that the force points back towards $m_1$: gravity attracts. The force on $m_1$ is the opposite vector, $\vec F_1 = -\vec F_2$, as [Newton's third law](../newtonian-dynamics/newtons-laws.md) requires.

Three features matter in what follows. The force is **central**, directed along the line joining the bodies. It is an **inverse-square** force: at twice the distance it is four times weaker. And it obeys **superposition**: with several bodies present, each pair attracts as if the others were absent, and the forces on a body add as vectors.

**Dimensions.** $G m_1m_2/r^2$ has dimensions $[M]^{-1}[L]^3[T]^{-2}\cdot[M]^2\cdot[L]^{-2} = [M][L][T]^{-2}$, a force.

## Why this form

The law was not a guess. Each factor answers to an observation.

**The square of the distance.** Take the planets to move on circles of radius $r$ with period $T$. Uniform circular motion needs an acceleration towards the centre $a = 4\pi^2 r/T^2$. Kepler had found that $T^2 = C r^3$, with the same constant $C$ for all the planets. Substituting,

$$
a = \frac{4\pi^2 r}{C r^3} = \frac{4\pi^2}{C}\,\frac{1}{r^2}.
$$

The acceleration towards the Sun falls as the inverse square of the distance. (The orbits are really ellipses; [Kepler's laws](keplers-laws.md) treats that case.)

**The product of the masses.** All bodies at the same place fall with the same acceleration, whatever their mass. Since $F = ma$, the pull on a body must be proportional to its own mass, $F \propto m_2$. By the third law $m_2$ pulls on $m_1$ equally hard, and the same argument with the roles exchanged gives $F \propto m_1$. A force proportional to each mass is proportional to their product. That the mass in the law of gravitation equals the mass in $F = ma$ is a fact of experience, discussed in [inertial and gravitational mass](../newtonian-dynamics/inertial-and-gravitational-mass.md).

**The constant.** Astronomy gives only the product $GM$ of a central body. To separate the two, one must measure the pull between bodies of known mass. Henry Cavendish did so in 1798 with lead spheres and a torsion balance; $G$ was later worked out from his results.

## The Moon test

If one law governs apple and Moon, the acceleration of the Moon must be that of the apple reduced by the square of the ratio of their distances *from the Earth's centre*. The apple is at $R = 6.371\times10^6\unit{m}$; the Moon is at $r = 3.844\times10^8\unit{m} = 60.3\,R$. The law predicts

$$
a = \frac{9.82}{60.3^2} = 2.70\times10^{-3}\unit{m/s^2}.
$$

The orbit gives the same quantity independently. The Moon goes round in $T = 27.32$ days, or $2.360\times10^6\unit{s}$, so

$$
a = \frac{4\pi^2 r}{T^2} = \frac{4\pi^2\cdot 3.844\times10^8}{(2.360\times10^6)^2} = 2.72\times10^{-3}\unit{m/s^2}.
$$

They agree to $1\,\%$, and most of that remainder has a known cause: the Moon also pulls on the Earth, so the acceleration of one *relative to the other* is $G(M + m)/r^2$, larger by the factor $1 + 1/81.3$. With it the prediction becomes $2.73\times10^{-3}\unit{m/s^2}$.

![Accelerations towards the Earth against distance, on logarithmic axes. The three measured points use no value of $G$: free fall at the surface, and $4\pi^2 r/T^2$ for a geostationary satellite and for the Moon. All three lie on the solid $1/r^2$ line drawn from the first point; a pull falling as $1/r$ (dotted) or $1/r^3$ (dashed) would miss the Moon by a factor of about 60.](../../../figures/mechanics/gravitation-and-central-forces/moon-test-inverse-square.svg)

The figure shows how sharp the test is: a different power of the distance would be wrong at the Moon not by a few per cent but by a factor of sixty.

## Extended bodies and surface gravity

The law is stated for points, and the Earth is not one. For an extended body one adds the pulls of all its pieces. For a spherically symmetric body the sum is remarkably simple: outside, it attracts exactly as if all its mass were at its centre. This is the [shell theorem](shell-theorem.md), and it is what justified using $R$, the distance to the centre, for the apple.

A body of mass $m$ at the surface of a planet of mass $M$ and radius $R$ is therefore pulled with $F = GMm/R^2 = mg$, where

$$
g = \frac{GM}{R^2} = \frac{6.674\times10^{-11}\cdot5.972\times 10^{24}}{(6.371\times 10^6)^2} = 9.82\unit{m/s^2}
$$

for the Earth. Measured values run from $9.78\unit{m/s^2}$ at the equator to $9.83\unit{m/s^2}$ at the poles, because the Earth rotates and is slightly flattened. Read the other way, the formula weighs the planet: once $G$ is known, $M = gR^2/G$. This is why Cavendish's experiment was described as weighing the Earth.

**How weak gravity is.** Two $1000\unit{kg}$ spheres with centres $2\unit{m}$ apart attract with $6.674\times10^{-11}\cdot10^6/4 = 1.7\times10^{-5}\unit{N}$, while the weight of each is $9800\unit{N}$. Between everyday objects gravity is negligible; it dominates in astronomy because large bodies are electrically neutral, while mass has only one sign and always adds up.

## Energy and escape

The gravitational force is conservative. Moving a mass $m$ from distance $r$ to infinity against the pull of $M$ takes the work

$$
\int_r^\infty \frac{GMm}{r'^2}\,\dd r' = \left[-\frac{GMm}{r'}\right]_r^\infty = \frac{GMm}{r},
$$

so, with the zero of energy at infinite separation, the potential energy is $U(r) = -GMm/r$. A body launched from the surface at speed $v$ can get away if its total energy $\tfrac12mv^2 - GMm/R$ is not negative, that is if $v \ge \sqrt{2GM/R}$, or $11.2\unit{km/s}$ for the Earth. Each step has a page of its own: [gravitational potential](gravitational-potential.md) and [escape velocity](escape-velocity.md).

## Limits and common mistakes

Newton's law is an approximation to general relativity. It is excellent when speeds are small compared with the speed of light $c$ and when $GM/(rc^2) \ll 1$; at the Earth's surface that number is $7\times10^{-10}$. The first crack appeared in the orbit of Mercury, whose perihelion advances by $43$ arcseconds per century more than Newtonian theory allows.

- **Measuring from the surface.** The $r$ in the law is the distance between centres. At $400\unit{km}$ altitude $r$ grows by only $6\,\%$, and gravity is still $89\,\%$ of its value on the ground: astronauts float because they are falling, not because gravity is absent.
- **"The Earth pulls the apple harder than the apple pulls the Earth."** The two forces are equal. The accelerations differ, because the masses do.
- **Confusing $G$ and $g$.** $G$ is a universal constant; $g$ depends on the planet and on where you stand.
- **Using the point formula everywhere.** It fails close to irregular bodies and inside any body: at the centre of the Earth the pull is zero, not infinite.

## Connections

The page rests on [Newton's laws](../newtonian-dynamics/newtons-laws.md). Dividing out the test mass leads to the [gravitational field](gravitational-field.md). Applying the law to motion gives [circular orbits](circular-orbits.md) and, in general, [orbits](orbits.md) that are ellipses, parabolas or hyperbolas. The *difference* of the pull across a body causes the [tides](tides.md).
