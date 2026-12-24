---
id: mechanics/gravitation-and-central-forces/shell-theorem
title: "Shell theorem"
summary: "A spherical shell attracts outside masses as a point mass and exerts no force inside."
prerequisites: [mechanics/gravitation-and-central-forces/gravitational-field]
tags: [gravity, symmetry]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, section \"The shell theorem\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Proof of the shell theorem\"."
  - title: "Shell theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Shell_theorem"
    license: "CC-BY-SA-4.0"
    note: "Newton's cone argument for the inside, and the other force laws for which part of the theorem holds."
aliases: [teorema del guscio sferico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Newton's law of gravitation is written for points. The Earth is not a point: some of its mass is under our feet and some is on the far side, $12\,700\unit{km}$ away, and every piece pulls in its own direction. Yet the total comes out as if the whole mass sat at the centre. The **shell theorem**, proved by Newton, says why. The picture to keep in mind is an onion: a round body is a set of thin concentric shells, and each shell obeys two simple rules, one for bodies outside it and one for bodies inside.

## Statement

Take a thin spherical shell of radius $R$, in metres, with mass $M$, in kilograms, spread uniformly over it. A body of mass $m$ is at distance $s$ from its centre.

1. **Outside** ($s > R$), the shell attracts the body with the force $GMm/s^2$ towards the centre, as if all of $M$ were concentrated there.
2. **Inside** ($s < R$), the shell exerts **no** net force, at any point and not only at the centre.

For a ball whose density depends only on the distance from the centre, apply the rules shell by shell. At radius $r$, the shells above exert nothing and the shells below act from the centre, so the [gravitational field](gravitational-field.md) has the strength

$$
g(r) = \frac{G\,M_\text{enc}(r)}{r^2},
$$

where $M_\text{enc}(r)$ is the mass within the radius $r$. By Newton's third law the ball is also *pulled* as if it were a point, so two round bodies that do not overlap attract each other like two point masses.

## Proof by rings

Adding forces means adding vectors. It is easier to add potential energies, which are numbers, and to obtain the force at the end from the slope.

Cut the shell into rings, as on the left of the figure. The ring between the angles $\theta$ and $\theta + \dd\theta$ has radius $R\sin\theta$ and width $R\,\dd\theta$, so its share of the area $4\pi R^2$ gives the mass

$$
\dd M = M\,\frac{2\pi R\sin\theta\cdot R\,\dd\theta}{4\pi R^2} = \frac M2\sin\theta\,\dd\theta .
$$

Every point of the ring is at the same distance $\ell$ from $m$. The law of cosines gives $\ell^2 = R^2 + s^2 - 2Rs\cos\theta$. The potential energy is therefore

$$
U = -Gm\int\frac{\dd M}{\ell} = -\frac{GMm}{2}\int_0^\pi\frac{\sin\theta\,\dd\theta}{\ell} .
$$

Now use $\ell$ as the variable. Differentiating the law of cosines with $R$ and $s$ fixed, $2\ell\,\dd\ell = 2Rs\sin\theta\,\dd\theta$, so $\sin\theta\,\dd\theta/\ell = \dd\ell/(Rs)$. The $\ell$ in the denominator has cancelled, and what remains is the integral of a constant:

$$
U = -\frac{GMm}{2Rs}\int_{\ell_\text{min}}^{\ell_\text{max}}\dd\ell = -\frac{GMm}{2Rs}\,(\ell_\text{max} - \ell_\text{min}) .
$$

Only the limits distinguish the two cases.

- **Outside:** $\ell$ runs from $s - R$ to $s + R$, a range of $2R$, so $U = -GMm/s$. This is the potential energy of a point mass, and the force $-\dd U/\dd s$ is $-GMm/s^2$.
- **Inside:** $\ell$ runs from $R - s$ to $R + s$, a range of $2s$, so $U = -GMm/R$. It does not depend on $s$, and a constant potential energy means no force.

![Left: the shell is cut into rings. All points of a ring are at the same distance ℓ from the outside mass m, so a ring contributes in one step. Right: a narrow double cone through an inside point P cuts two patches from the shell. The farther patch is larger, in proportion to the square of its distance, and the two pulls cancel.](../../../figures/mechanics/gravitation-and-central-forces/shell-theorem-proofs.svg)

## Why nothing pulls inside

Newton's own argument for the second rule needs no integral. From a point $P$ inside the shell, draw a narrow cone in one direction and its mirror image in the opposite one, as on the right of the figure. They cut two patches at distances $\ell_1$ and $\ell_2$. A line meets a sphere at the same angle at both ends, so both patches are tilted equally and their areas, hence their masses, are in the ratio $\ell_1^2/\ell_2^2$. The pull per unit mass falls as $1/\ell^2$. The two factors compensate exactly: the pulls are equal and opposite. The whole shell can be covered by such pairs.

This shows where the inverse square matters. Near the wall, the close side pulls harder per kilogram, but the far side has more kilograms.

## Shell and solid ball compared

![The gravitational field of a uniform shell: zero inside, equal to that of a point mass at the centre outside. The dashed line is a uniform solid ball of the same mass and radius.](../../../figures/mechanics/gravitation-and-central-forces/shell-theorem.svg)

For the shell, $g$ jumps from zero to $GM/R^2$ on crossing the surface. A real shell has some thickness, and the field climbs steeply through it.

For a uniform solid ball, $M_\text{enc} = Mr^3/R^3$, and inside it

$$
g(r) = \frac{GM}{R^3}\,r ,
$$

which grows in proportion to $r$. **Example:** if the Earth were uniform, a stone dropped into a frictionless tunnel through the centre would feel a pull proportional to its distance from the centre, like a mass on a spring. It would perform [harmonic motion](../oscillations/harmonic-oscillator.md) with period $2\pi\sqrt{R^3/(GM)}$. With $GM_\oplus = 3.986\times10^{14}\unit{m^3/s^2}$ and $R = 6.371\times10^6\unit{m}$ this is $5061\unit{s}$, or $84\unit{min}$, the same as for a satellite skimming the surface.

## Worked example: a hollow asteroid

A spherical asteroid of radius $10\unit{km}$ and density $\rho = 2700\unit{kg/m^3}$ contains a spherical cave of radius $4\unit{km}$, whose centre lies at $d = 5\unit{km}$ from the asteroid's centre. What is gravity like in the cave?

The cave is not concentric, so the rules do not apply directly. Superposition helps: solid ball = asteroid with cave + ball of rock that would fill the cave. At a point inside the cave, let $\vec r$ be the position from the asteroid's centre and $\vec d$ that of the cave's centre. Each uniform ball gives $-\tfrac43\pi G\rho$ times the distance vector from its own centre, so

$$
\vec g = -\tfrac43\pi G\rho\,\vec r + \tfrac43\pi G\rho\,(\vec r - \vec d) = -\tfrac43\pi G\rho\,\vec d .
$$

The position $\vec r$ has dropped out: gravity is the same everywhere in the cave. Its value is $\tfrac43\pi\times6.674\times10^{-11}\times2700\times5000 = 3.8\times10^{-3}\unit{m/s^2}$, directed along the line from the cave's centre towards the asteroid's. **Check:** a concentric cave has $d = 0$ and no gravity, as rule 2 demands.

## Common mistakes and limits

- **"Inside a shell, gravity is shielded."** The *shell's own* pull cancels. The pull of other bodies passes through unchanged.
- **Applying it to bodies that are not round.** A cube or a flattened planet does not act as a point at its centre, except approximately from far away. The bulge of the Earth measurably disturbs satellites.
- **Forgetting that density may vary, but only with radius.** A dense core is allowed; a dense hemisphere is not.
- **Expecting it for any force law.** The absence of force inside singles out the inverse square. The first rule alone also holds for a force proportional to the distance. A shell with a force of the Yukawa type, weakened by an exponential, also acts from its centre, but with an effective mass different from its own.

## Connections

The theorem builds on the law of [universal gravitation](universal-gravitation.md) and superposition. [Gauss's law for gravity](gausss-law-for-gravity.md) gives both rules in two lines, using symmetry in place of integration. Without this theorem, treating the Sun and planets as points in [Kepler's laws](keplers-laws.md) would be a guess. In geophysics, it leads from surface gravity to the [internal structure of the Earth](../../geophysics/solid-earth/earths-internal-structure.md). Electric forces also follow an inverse square, so a uniformly charged shell has no field inside. Looking for a leftover field there is a very sensitive test of the exponent $2$.
