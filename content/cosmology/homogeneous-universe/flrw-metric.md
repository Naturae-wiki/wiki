---
id: cosmology/homogeneous-universe/flrw-metric
title: FLRW metric
summary: The spacetime metric of a homogeneous and isotropic expanding universe, with a scale factor and spatial curvature.
prerequisites: [cosmology/homogeneous-universe/cosmological-principle]
tags: [cosmology, general-relativity, scale-factor, spatial-curvature, comoving-coordinates]
aliases: [metrica FLRW, metrica di Friedmann-Lemaître-Robertson-Walker, metrica di Robertson-Walker]
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
references:
  - title: Friedmann–Lemaître–Robertson–Walker metric
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Friedmann–Lemaître–Robertson–Walker_metric
    license: CC-BY-SA-4.0
    note: "Reduced-circumference and hyperspherical forms, the two unit conventions for k and a, coverage of the 3-sphere, history and names (Friedmann 1922, Lemaître 1927, Robertson and Walker 1935)."
  - title: Comoving and proper distances
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Comoving_and_proper_distances
    license: CC-BY-SA-4.0
    note: "Comoving distance equal to proper distance today, conversion by the scale factor, recession velocities above c."
  - title: Shape of the universe
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Shape_of_the_universe
    license: CC-BY-SA-4.0
    note: "The three geometries and the Planck 2018 value of the curvature parameter, 0.0007 ± 0.0019."
---

The [cosmological principle](cosmological-principle.md) says that on large scales the universe looks the same from every place and in every direction. The **Friedmann-Lemaître-Robertson-Walker (FLRW) metric** is what this assumption becomes in general relativity, where gravity is the geometry of spacetime: it is the most general spacetime geometry that is homogeneous and isotropic in space. The picture to keep in mind is a grid of galaxies drawn on a sheet of rubber. Each galaxy keeps its grid coordinates for ever, while the sheet is stretched uniformly, so that all distances grow by the same factor. The symmetry leaves only two things free: one function of time, the **scale factor** $a(t)$, which says how much the sheet has been stretched, and one number, the **curvature** $k$, which says whether the sheet is flat or curved.

## Statement

A **metric** is the rule that gives the separation between two nearby events from their coordinate differences. In special relativity, with spherical coordinates, the interval between events separated by $(\dd t, \dd r, \dd\theta, \dd\varphi)$ is $\dd s^2 = -c^2\dd t^2 + \dd r^2 + r^2\dd\Omega^2$, where $\dd\Omega^2 = \dd\theta^2 + \sin^2\theta\,\dd\varphi^2$ and $c$ is the speed of light. For events on the path of one clock, $\dd s^2 = -c^2\dd\tau^2$ gives the time $\dd\tau$ the clock ticks; for simultaneous events, $\dd s$ is the distance a ruler measures; for a light ray, $\dd s^2 = 0$.

The FLRW metric is

$$
\dd s^2 = -c^2\,\dd t^2 + a(t)^2\left[\frac{\dd r^2}{1 - k r^2} + r^2\left(\dd\theta^2 + \sin^2\theta\,\dd\varphi^2\right)\right].
$$

- $t$ is **cosmic time**: the time shown by the clocks of comoving observers, those at rest with respect to the average matter around them.
- $(r, \theta, \varphi)$ are **comoving coordinates**. A comoving observer keeps the same values at all times.
- $a(t)$ is the scale factor. This page takes it dimensionless and equal to $1$ today, $a(t_0) = 1$, so that $r$ is a length and comoving distances are today's distances.
- $k$ is the curvature constant, with units of $1/\text{length}^2$. $k = 0$ is a **flat** space, $k = +1/R_0^2$ a **closed** one, $k = -1/R_0^2$ an **open** one, where $R_0$ is the radius of curvature today. At time $t$ the radius of curvature is $a(t)R_0$.

Many texts use the opposite convention: $k \in \{-1, 0, +1\}$ and dimensionless $r$, with the scale factor carrying the units of length. The physics is the same.

## Where it comes from

**The time part.** Homogeneity allows space to be sliced into moments at which every comoving observer sees the same density, and all of them can set their clocks to the same reading on each slice. Measured this way, a comoving clock has $\dd s^2 = -c^2\dd t^2$, so the coefficient of $\dd t^2$ is exactly $-c^2$. A mixed term such as $\dd t\,\dd r$ would single out a direction in space at each point, which isotropy forbids. So $\dd s^2 = -c^2\dd t^2 + \dd\ell^2$, where $\dd\ell$ is the distance within a slice.

**The space part.** Each slice must be a three-dimensional space that is the same at every point and in every direction: a space of constant curvature. The familiar two-dimensional example is the surface of a sphere, which is homogeneous and isotropic for creatures living in it although it is curved. The three-dimensional analogue is the set of points at distance $R$ from the origin of a four-dimensional Euclidean space,

$$
x^2 + y^2 + z^2 + w^2 = R^2 .
$$

Use $r^2 = x^2 + y^2 + z^2$ and angles $\theta, \varphi$ for the first three coordinates. Differentiating the constraint $r^2 + w^2 = R^2$ gives $r\,\dd r + w\,\dd w = 0$, hence

$$
\dd w^2 = \frac{r^2\,\dd r^2}{w^2} = \frac{r^2\,\dd r^2}{R^2 - r^2},
$$

and the distance between neighbouring points of the surface is

$$
\dd\ell^2 = \dd r^2 + r^2\dd\Omega^2 + \dd w^2
= \dd r^2\left(1 + \frac{r^2}{R^2 - r^2}\right) + r^2\dd\Omega^2
= \frac{\dd r^2}{1 - r^2/R^2} + r^2\dd\Omega^2 .
$$

This is the bracket of the FLRW metric with $k = 1/R^2$. Letting $R \to \infty$ gives flat space, $k = 0$. The third possibility, a space of constant negative curvature, is obtained by the same steps with $R^2 \to -R^2$, giving $k = -1/R^2$. These three, up to differences in global topology, are the only homogeneous and isotropic spaces, as H. P. Robertson and A. G. Walker proved in 1935.

**The scale factor.** The geometry of the slices can change with time only in a way that keeps every point and direction equivalent, that is, by a uniform rescaling of all lengths: $\dd\ell \to a(t)\,\dd\ell$. Symmetry does not say what $a(t)$ is. That is fixed by gravity, through the *Friedmann equations*, which follow when this metric is inserted in Einstein's equations (see [curvature](../../geometry/differential-geometry/curvature.md)).

## Radial distance and the three geometries

The coordinate $r$ is defined so that a sphere around the origin has area $4\pi a^2 r^2$ and its great circles have circumference $2\pi a r$. It is not the distance to the origin unless $k = 0$. The distance today along a radial line is

$$
\chi = \int_0^r \frac{\dd r'}{\sqrt{1 - k r'^2}} \quad\Longrightarrow\quad
r = S_k(\chi) =
\begin{cases}
R_0\sin(\chi/R_0) & k > 0,\\
\chi & k = 0,\\
R_0\sinh(\chi/R_0) & k < 0.
\end{cases}
$$

For $k > 0$, for example, $r = R_0\sin(\chi/R_0)$ gives $\dd r = \cos(\chi/R_0)\,\dd\chi$ and $1 - kr^2 = \cos^2(\chi/R_0)$, so $\dd r^2/(1 - kr^2) = \dd\chi^2$. In terms of $\chi$ the metric reads

$$
\dd s^2 = -c^2\,\dd t^2 + a(t)^2\left[\dd\chi^2 + S_k(\chi)^2\,\dd\Omega^2\right].
$$

The left panel of the figure compares the three functions $S_k$. In a closed space circles are shorter than $2\pi$ times their radius, and beyond $\chi = \pi R_0/2$ they shrink again, down to a point at $\chi = \pi R_0$, the farthest point there is: the space is finite but has no edge. (The coordinate $r$ covers only the half up to $\chi = \pi R_0/2$, where $1 - kr^2 = 0$; $\chi$ covers it all.) In an open space circles are longer than in flat space.

![Left: circumference divided by $2\pi$ for a circle of radial proper distance $\chi$, in closed (dashed), flat (solid) and open (dash-dotted) space, in units of the curvature radius $R$; markers at $\chi = R$. Right: the same comoving grid of galaxies at scale factor 0.5 and 1: coordinates stay fixed while every proper distance doubles.](../../../figures/cosmology/homogeneous-universe/flrw-geometries.svg)

## Proper distance, Hubble's law and light

**Proper distance.** At a fixed cosmic time ($\dd t = 0$) the distance from the origin to a galaxy at comoving radial coordinate $\chi$ is

$$
d(t) = a(t)\,\chi .
$$

Since $\chi$ is constant for a comoving galaxy, $\dot d = \dot a\,\chi = (\dot a/a)\,d$:

$$
\dot d = H(t)\,d, \qquad H(t) = \frac{\dot a}{a}.
$$

This is Hubble's law, obtained on the prerequisite page in the Newtonian approximation; here it is exact, at any distance, for proper distance and cosmic time. The right panel of the figure shows the meaning of $d = a\chi$.

**Light.** A radial light ray has $\dd s^2 = 0$, so $c\,\dd t = a(t)\,\dd\chi$: in a time $\dd t$ light covers the proper distance $c\,\dd t$, which is a comoving distance $c\,\dd t/a$. Light emitted at $t_e$ and received today has crossed

$$
\chi = c\int_{t_e}^{t_0}\frac{\dd t}{a(t)} .
$$

Two wave crests emitted a short time apart travel the same $\chi$, and this is the starting point of the *cosmological redshift* page.

## Worked examples

**Stretching.** Two galaxies $100\unit{Mpc}$ apart today have $\chi = 100\unit{Mpc}$. When the scale factor was $a = 0.5$ they were $0.5\times100 = 50\unit{Mpc}$ apart. With $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$ they now separate at $\dot d = 70\times100 = 7000\unit{km/s}$. At $d = c/H_0 = 299\,792/70 = 4283\unit{Mpc}$ the rate reaches $c$, and beyond it exceeds $c$.

**How curved could space be?** Suppose space were closed with $R_0 = 10^5\unit{Mpc}$. A circle of proper radius $\chi = 4283\unit{Mpc}$ has $\chi/R_0 = 0.0428$ and circumference $2\pi R_0\sin(\chi/R_0)$, smaller than $2\pi\chi$ by the fraction $1 - \sin(0.0428)/0.0428 = 3.1\times10^{-4}$: about $8\unit{Mpc}$ missing out of $26\,900\unit{Mpc}$. The farthest point would be at $\pi R_0 = 3.1\times10^{5}\unit{Mpc}$. This is roughly the strongest curvature still allowed by observations. They constrain the curvature parameter $\Omega_K = -kc^2/H_0^2$, defined with the Friedmann equations, to $0.0007 \pm 0.0019$, and $|\Omega_K| = 0.002$ corresponds to $R_0 = (c/H_0)/\sqrt{0.002} = 22\,c/H_0 \approx 96\,000\unit{Mpc}$. The data are consistent with $k = 0$.

**Light in an expanding flat space.** Take $k = 0$ and $a(t) = (t/t_0)^{2/3}$, the solution of the Friedmann equations for a universe containing only matter. Light emitted when $a = 0.5$, that is at $t_e = 0.5^{3/2}\,t_0 = 0.354\,t_0$, has crossed

$$
\chi = c\int_{t_e}^{t_0}\left(\frac{t_0}{t}\right)^{2/3}\dd t = 3ct_0\left[1 - \left(\frac{t_e}{t_0}\right)^{1/3}\right] = 3ct_0\,(1 - \sqrt{0.5}) = 0.879\,ct_0 .
$$

The source is now at $0.879\,ct_0$, was at $0.5\times0.879 = 0.439\,ct_0$ when the light left, and the light travelled for $0.646\,t_0$. All three numbers answer the question "how far away is it?", and they differ.

## Checks

- **Dimensions.** With $a$ dimensionless, $r$ a length and $[k] = [L]^{-2}$, $kr^2$ is a pure number and every term of $\dd s^2$ is a length squared.
- **No expansion, no curvature.** For $a = 1$ and $k = 0$ the metric reduces to that of special relativity in spherical coordinates.
- **Small distances.** For $\chi \ll R_0$, $S_k(\chi) \approx \chi\,(1 \mp \chi^2/6R_0^2)$ (minus for closed, plus for open): any of the three spaces looks flat on scales small compared with $R_0$, as a sphere does.
- **Large radius.** For $R_0 \to \infty$ both curved cases tend to the flat one.

## Common mistakes

- **Looking for a centre or an edge.** The origin $r = 0$ can be put on any galaxy; the metric looks the same from each. Space does not expand "into" anything: the metric describes distances within space only.
- **Reading $r$ as a distance.** When $k \ne 0$ the proper distance is $a\chi$, not $ar$.
- **Mixing conventions.** Whether $k$ is $\pm1$ or $\pm1/R_0^2$, and whether $a(t_0)$ is $1$ or a length, changes formulas by factors of $R_0$.
- **Thinking $\dot d > c$ violates relativity.** $\dot d$ is the growth rate of a distance defined across a whole slice, not a velocity measured by one observer of something passing by. Locally, nothing overtakes light.
- **Expecting everything to expand.** The metric describes the smoothed universe. Atoms, planetary systems and galaxies are held together by their own forces and do not grow with $a$.

## Names and connections

A. Friedmann found expanding solutions of this form in 1922 and 1924, and G. Lemaître independently in 1927; Robertson and Walker showed in the 1930s that the form follows from symmetry alone, without Einstein's equations. The metric is accordingly also called Robertson-Walker or FRW.

This page turns the [cosmological principle](cosmological-principle.md) into geometry. Everything else in the homogeneous universe is built on it: the *Friedmann equations* determine $a(t)$ and relate $k$ to the density of the universe, and the *cosmological redshift* follows from the light-ray equation $c\,\dd t = a\,\dd\chi$. The mathematical background, metrics on curved spaces, is in [manifolds](../../geometry/differential-geometry/manifolds.md) and [curvature](../../geometry/differential-geometry/curvature.md).
