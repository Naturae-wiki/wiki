---
id: mechanics/gravitation-and-central-forces/runge-lenz-vector
title: Runge-Lenz vector
summary: "A conserved vector of the Kepler problem, directed along the major axis towards the perihelion, whose conservation implies that bound orbits do not precess."
prerequisites: [mechanics/gravitation-and-central-forces/orbits]
tags: [kepler-problem, conserved-quantity, symmetry]
aliases: [vettore di Runge-Lenz, vettore di Laplace-Runge-Lenz]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

For a general central force, only energy and angular momentum are conserved. The inverse-square force $\vec F = -k\,\vers r/r^2$ has an additional conserved vector, which fixes the orientation of the [orbit](orbits.md) in space.

## Definition

For a particle of mass $m$, position $\vec r$, momentum $\vec p = m\vec v$ and angular momentum $\vec L = \vec r\times\vec p$ in the field of a fixed attracting center, the **Runge-Lenz vector** is

$$
\vec A = \vec p\times\vec L - m k\,\vers r
$$

where $\vers r = \vec r/r$ and $k > 0$ is the strength of $U = -k/r$ (for the relative motion of two bodies, $m \to \mu$). Dimensional check: $pL$ and $mk$ both have dimensions $[M]^2[L]^3[T]^{-2}$.

## Proof of conservation

Differentiate each term. Since $\dot{\vec p} = -k\,\vers r/r^2$ and $\dot{\vec L} = 0$,

$$
\frac{\dd}{\dd t}(\vec p\times\vec L) = -\frac{k}{r^2}\,\vers r\times\vec L = -\frac{k m}{r^2}\,\vers r\times(\vec r\times\vec v) = -\frac{k m}{r}\,\vers r\times(\vers r\times\vec v)
$$

Using $\vec a\times(\vec b\times\vec c) = \vec b(\vec a\cdot\vec c) - \vec c(\vec a\cdot\vec b)$ with $\vers r\cdot\vers r = 1$ and $\vers r\cdot\vec v = \dot r$,

$$
\frac{\dd}{\dd t}(\vec p\times\vec L) = -\frac{km}{r}\left(\vers r\,\dot r - \vec v\right) = \frac{km}{r}\left(\vec v - \dot r\,\vers r\right)
$$

while $\dd\vers r/\dd t = (\vec v - \dot r\,\vers r)/r$, so $\dd(mk\,\vers r)/\dd t$ is the same quantity. Subtracting, $\dot{\vec A} = 0$. The conservation holds only for the $1/r^2$ force, not for other power laws, and so $\vec A$ is a signature of the Kepler problem.

## Consequences

Since $\vec L\perp\vec p\times\vec L$ and $\vec L\perp\vers r$, the vector $\vec A$ lies in the orbital plane. At perihelion $\vec r\perp\vec p$, so $\vec p\times\vec L$ points along $\vers r$ with magnitude $p^2 r_\text{min}$, and $\vec A$ points from the center to the perihelion. Taking the dot product with $\vec r$ and using $\vec r\cdot(\vec p\times\vec L) = L^2$,

$$
\vec A\cdot\vec r = L^2 - mk\,r \;\Rightarrow\; A\,r\cos\varphi = L^2 - mk\,r
$$

where $\varphi$ is the angle between $\vec r$ and $\vec A$. Solving for $r$ reproduces the conic $r = p/(1 + e\cos\varphi)$ with

$$
|\vec A| = m k\,e, \qquad p = \frac{L^2}{mk}
$$

so the magnitude of $\vec A$ gives the eccentricity and its direction gives the axis of the orbit. Because $\vec A$ is constant, the major axis never rotates and the bound orbit closes after one revolution.

**Example.** In the satellite example of [orbits](orbits.md) the eccentricity is $e = 0.124$, so $|\vec A|/(mk) = 0.124$, pointing towards perigee. Over many revolutions the perigee stays in place, except for perturbations from the Earth's flattening or relativity, which add terms to the force that are not $1/r^2$ and make $\vec A$ rotate slowly.

The three components of $\vec A$ and the three of $\vec L$ are conserved quantities, together with $E$; of these, only five are independent, enough to fix the orbit. The conservation of $\vec A$ is the signature of a hidden symmetry, a rotation symmetry in four dimensions, used by Pauli in 1926 to derive the hydrogen spectrum.
