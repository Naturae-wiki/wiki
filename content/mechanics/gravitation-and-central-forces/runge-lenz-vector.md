---
id: mechanics/gravitation-and-central-forces/runge-lenz-vector
title: Runge-Lenz vector
summary: "A conserved vector of the Kepler problem, directed along the major axis towards the perihelion, whose conservation implies that bound orbits do not precess."
prerequisites: [mechanics/gravitation-and-central-forces/orbits]
tags: [kepler-problem, conserved-quantity, symmetry]
aliases: [vettore di Runge-Lenz, vettore di Laplace-Runge-Lenz]
references:
  - title: "Laplace–Runge–Lenz vector"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Laplace%E2%80%93Runge%E2%80%93Lenz_vector"
    license: "CC-BY-SA-4.0"
    note: "History, relation between A, E and L, circular hodograph, five independent constants, four-dimensional rotation symmetry."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
A planet alone with its star traces the same ellipse for ever. Nothing marks that direction in space: the force looks the same from all sides, and still the long axis does not turn. When a quantity refuses to change, there should be a conserved quantity behind it. Energy fixes the size of the ellipse, and angular momentum fixes its plane. The direction of the axis is held by a third one, special to the inverse-square force: the **Runge–Lenz vector**, an arrow that points from the centre of attraction to the point of closest approach and stays put while the planet runs round.

## Definition

A body of mass $m$, in kilograms, at position $\vec r$ with momentum $\vec p = m\vec v$, is attracted by a fixed centre at the origin with

$$
\vec F = -\frac{k}{r^2}\,\vers r, \qquad k > 0 .
$$

For gravity $k = GMm$, in $\mathrm{N\,m^2}$. Its angular momentum $\vec L = \vec r\times\vec p$ is conserved, as for any [central force](central-forces.md). The Runge–Lenz vector is

$$
\vec A = \vec p\times\vec L - mk\,\vers r .
$$

**Dimensions.** $pL$ has $[M][L][T]^{-1}\cdot[M][L]^2[T]^{-1} = [M]^2[L]^3[T]^{-2}$, and $mk$ has $[M]\cdot[M][L]^3[T]^{-2}$, the same. Dividing by $mk$ gives the pure number $\vec e = \vec A/(mk)$, the *eccentricity vector*.

Both $\vec p\times\vec L$ and $\vers r$ are perpendicular to $\vec L$, so $\vec A$ lies in the plane of the orbit.

## Proof that it is conserved

Differentiate the two terms in turn. Since $\dot{\vec L} = 0$ and $\dot{\vec p} = \vec F$,

$$
\frac{\dd}{\dd t}(\vec p\times\vec L) = -\frac{k}{r^2}\,\vers r\times\vec L = -\frac{mk}{r}\,\vers r\times(\vers r\times\vec v) ,
$$

using $\vec L = m\,r\,\vers r\times\vec v$. Expand the double product with $\vec a\times(\vec b\times\vec c) = \vec b\,(\vec a\cdot\vec c) - \vec c\,(\vec a\cdot\vec b)$. Since $\vers r\cdot\vec v = \dot r$ and $\vers r\cdot\vers r = 1$, it equals $\dot r\,\vers r - \vec v$, so

$$
\frac{\dd}{\dd t}(\vec p\times\vec L) = \frac{mk}{r}\left(\vec v - \dot r\,\vers r\right) .
$$

For the second term, differentiate $\vec r = r\,\vers r$: $\vec v = \dot r\,\vers r + r\,\dd\vers r/\dd t$. Hence

$$
\frac{\dd}{\dd t}(mk\,\vers r) = \frac{mk}{r}\left(\vec v - \dot r\,\vers r\right) .
$$

The two are identical, and $\dot{\vec A} = 0$. The inverse square was used in one place: a force $f(r)\,\vers r$ would give $-mr\,f(r)$ in place of $mk/r$ in the first result, and the two cancel only if $f = -k/r^2$.

## What it says about the orbit

Take the scalar product of $\vec A$ with $\vec r$. The triple product gives $\vec r\cdot(\vec p\times\vec L) = \vec L\cdot(\vec r\times\vec p) = L^2$. With $\theta$ the angle between $\vec r$ and $\vec A$,

$$
A\,r\cos\theta = L^2 - mkr \quad\Longrightarrow\quad r = \frac{L^2/(mk)}{1 + \dfrac{A}{mk}\cos\theta} .
$$

This is the conic of the [orbits](orbits.md) page, obtained without solving any differential equation. Comparing the two,

$$
A = mk\,e, \qquad p_\text{orbit} = \frac{L^2}{mk},
$$

where $p_\text{orbit}$ is the semi-latus rectum. The distance is smallest at $\theta = 0$, so **$\vec A$ points towards the closest approach, and its length measures the eccentricity**. For a circle $\vec A = 0$: there is no special direction to point to.

Squaring the definition links the length to the energy $E = p^2/(2m) - k/r$. Since $\vec p \perp \vec L$, $|\vec p\times\vec L| = pL$, and $\vers r\cdot(\vec p\times\vec L) = L^2/r$, so

$$
A^2 = p^2L^2 - \frac{2mkL^2}{r} + m^2k^2 = m^2k^2 + 2mEL^2 .
$$

Dividing by $m^2k^2$ gives $e^2 = 1 + 2EL^2/(mk^2)$, as found in [orbital energy](orbital-energy.md).

## The momentum runs on a circle

Read the definition as $\vec p\times\vec L = \vec A + mk\,\vers r$. The first arrow on the right is fixed. The second has the fixed length $mk$ and turns with the planet. The tip of $\vec p\times\vec L$ therefore moves on a circle of radius $mk$ centred at the tip of $\vec A$, as on the right of the figure. Since $\vec p\times\vec L$ is the momentum turned by $90^\circ$ and multiplied by $L$, the tip of $\vec p$, too, moves on a circle, of radius $mk/L$, whose centre is a distance $A/L$ from the origin. Position follows an ellipse, but momentum follows a perfect circle.

![Left: four points of an orbit with e = 0.5. The momentum (dashed) changes in size and direction; the vector A (solid) is the same at all four. Right: the vector p × L at the same points is the sum of the fixed vector A and a radius of length mk along the direction from the centre of force, so its tip moves on a circle.](../../../figures/mechanics/gravitation-and-central-forces/runge-lenz-construction.svg)

## Worked example: the axis from one observation

At $r = 8000\unit{km}$ from the Earth's centre, a satellite moves at $8.00\unit{km/s}$, directed $20^\circ$ above the horizontal. Where is its perigee? Put the $x$-axis along $\vec r$ and $y$ along the horizontal motion, so that $\vec v = (2736,\ 7518)\unit{m/s}$ and $L/m = 8.00\times10^6\times7518 = 6.014\times10^{10}\unit{m^2/s}$ along $z$.

Dividing the definition by $m^2GM_\oplus$ gives $\vec e = \vec v\times(\vec L/m)/(GM_\oplus) - \vers r$. The product is $(v_y, -v_x)\,L/m$, so with $GM_\oplus = 3.986\times10^{14}\unit{m^3/s^2}$,

$$
\vec e = (1.134,\ -0.413) - (1,\ 0) = (0.134,\ -0.413) .
$$

Its length is $e = 0.434$, and it points $72^\circ$ below the $x$-axis: the perigee lies $72^\circ$ behind the satellite. Its distance, $6327\unit{km}$, is below the ground, so this body will hit the Earth before completing a turn. **Check:** the [orbit equation](orbit-equation.md) page solves the same problem with initial conditions and finds the same numbers. The vector needs one line, which is why software for spaceflight computes orbits this way.

## When the axis turns

Add a small radial force $f_1\,\vers r$ to the inverse square. $\vec L$ is still constant, but now $\dot{\vec A} = f_1\,\vers r\times\vec L$, and the axis can turn. Use $\dd t = (mr^2/L)\,\dd\theta$ and the unit vector $\vers\theta$ in the direction of motion around the centre, for which $\vers r\times\vec L = -L\,\vers\theta$:

$$
\frac{\dd\vec A}{\dd\theta} = -mr^2f_1\,\vers\theta .
$$

For $f_1 = -\beta/r^3$, with $\beta$ small, the right side is $(m\beta/r)\,\vers\theta$. Insert $1/r = (1 + e\cos\theta)/p_\text{orbit}$ and integrate over one turn. The component along $\vec A$ averages to zero. The perpendicular one leaves $\pi e\,m\beta/p_\text{orbit}$, and dividing by $A = mke$ gives the angle

$$
\Delta\varphi = \frac{\pi\beta}{k\,p_\text{orbit}} \quad\text{per turn, in radians.}
$$

General relativity adds instead a term in $1/r^4$. For Mercury it turns the axis by about $0.10''$ per orbit, or $43''$ per century.

## Counting constants, and a hidden symmetry

$E$, $\vec L$ and $\vec A$ are seven numbers, tied by two relations: $\vec A\cdot\vec L = 0$ and the formula for $A^2$. Five are independent. They fix the orbit completely, leaving only *where* on it the body is.

By [Noether's theorem](../lagrangian-mechanics/noethers-theorem.md) angular momentum comes from symmetry under rotations. The extra vector signals a larger symmetry: for bound orbits, $\vec L$ and a rescaled $\vec A$ behave together like the generators of rotations in *four* dimensions. Pauli used the vector in 1926 to find the energy levels of hydrogen. It is also why levels with different angular momentum share the same energy, until small corrections such as the [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md) separate them.

## Common mistakes

- **Taking the product in the wrong order.** $\vec L\times\vec p$ has the opposite sign and gives a vector that is not conserved.
- **Expecting a similar vector for every central force.** For most of them the orbit does not close, and no fixed direction exists. The spring force also has closed orbits, but its extra conserved quantity is a tensor.
- **Crediting Runge or Lenz.** Hermann and Bernoulli had it in 1710, and Laplace again in 1799; the later authors made it known to physicists.

## Connections

The page builds on the [orbits](orbits.md) of the inverse-square force and on the conservation of [angular momentum](../angular-momentum/conservation-of-angular-momentum.md). It answers a question that the [effective potential](effective-potential.md) leaves open. The potential shows that the distance swings back and forth between two values, but not whether the swing keeps step with the turning. For the inverse square it does, once per turn, because $\vec A$ is fixed. The slow turning of $\vec A$ is also a practical tool: from the measured drift of a satellite's perigee one can work out how far the Earth departs from a perfect sphere.
