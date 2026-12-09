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
aliases: [teorema del guscio sferico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Newton's **shell theorem** makes the gravity of spherical bodies simple:

1. A uniform spherical shell attracts a body **outside** it as if all its mass were concentrated at its centre.
2. A uniform spherical shell exerts **no** net force on a body **inside** it.

Since a spherically symmetric body (like a planet, to a good approximation) is a set of concentric shells, its gravity outside is that of a point mass at its centre. This justifies treating the Earth and the Sun as point masses.

## Proof by integration

Take a shell of radius $R$ and mass $M$ and a test mass $m$ at distance $s$ from its centre. Divide the shell into rings at polar angle $\theta$ seen from the centre; a ring has mass $\dd M = \frac{M}{2}\sin\theta\,\dd\theta$ and every point of it is at the same distance $\ell$ from $m$, with $\ell^2 = R^2 + s^2 - 2Rs\cos\theta$. The potential energy is

$$
U = -Gm\int\frac{\dd M}{\ell} = -\frac{GMm}{2}\int_0^\pi\frac{\sin\theta\,\dd\theta}{\ell}
$$

From $\ell^2 = R^2 + s^2 - 2Rs\cos\theta$, $2\ell\,\dd\ell = 2Rs\sin\theta\,\dd\theta$, so

$$
U = -\frac{GMm}{2Rs}\int_{\ell_\text{min}}^{\ell_\text{max}}\dd\ell = -\frac{GMm}{2Rs}\,(\ell_\text{max} - \ell_\text{min})
$$

- **Outside** ($s > R$): $\ell$ runs from $s - R$ to $s + R$, so $U = -GMm/s$: the potential of a point mass.
- **Inside** ($s < R$): $\ell$ runs from $R - s$ to $R + s$, so $U = -GMm/R$, independent of $s$. A constant potential means zero force.

![The gravitational field of a uniform shell: zero inside, equal to that of a point mass at the centre outside.](../../../figures/mechanics/gravitation-and-central-forces/shell-theorem.svg)

## Proof with Gauss's law

For a spherically symmetric distribution, the field is radial and has the same magnitude over any concentric sphere. [Gauss's law for gravity](gausss-law-for-gravity.md) applied to a sphere of radius $r$ gives $4\pi r^2 g(r) = 4\pi G M_\text{enc}(r)$, so $g(r) = GM_\text{enc}/r^2$: only the mass inside radius $r$ counts, as if concentrated at the centre.

## Inside a uniform planet

For a uniform sphere of radius $R$, $M_\text{enc} = M\,r^3/R^3$, so inside

$$
g(r) = \frac{GM}{R^3}\,r
$$

The field grows linearly from zero at the centre to its surface value. A body dropped through a frictionless tunnel through the centre would perform simple harmonic motion with period $2\pi\sqrt{R^3/GM} \approx 84\unit{min}$ for the Earth, the same as the period of a low circular orbit.

## Inverse-square law is essential

Both parts of the theorem depend on the force falling as $1/r^2$. For any other power law the shell would not act like a point mass. The absence of an electric field inside a charged conducting shell is the electrostatic version, and it has been used to test the inverse-square law of the Coulomb force to extraordinary precision.
