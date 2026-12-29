---
id: aerospace-engineering/spaceflight/orbital-elements
title: "Orbital elements"
summary: "The six numbers that fix an orbit, how to get them from position and velocity, and time along the orbit from Kepler's equation."
prerequisites: [mechanics/gravitation-and-central-forces/orbit-equation, mechanics/gravitation-and-central-forces/keplers-laws]
tags: [orbital-mechanics, spaceflight, kepler-equation, astrodynamics]
aliases: [elementi orbitali, parametri orbitali, equazione di Keplero]
references:
  - title: Orbital elements
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Orbital_elements
    license: CC-BY-SA-4.0
    note: "Checked: definitions and reference directions of the six elements, singular cases (circular, equatorial), mean anomaly growing linearly in time at the mean motion."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A radar station measures where a satellite is and how fast it moves: three components of position and three of velocity. These six numbers fix the future motion, but they change every second and say little at a glance. The **orbital elements** are another set of six numbers holding the same information. Two give the size and shape of the orbit, three say how it is turned in space, and one says where the satellite is on it. In the ideal two-body problem five of them stay constant, and the sixth can be chosen to grow uniformly with time.

## The six elements

Take a satellite of negligible mass around a spherical body of gravitational parameter $\mu = GM$, in $\mathrm{m^3/s^2}$. The [orbit equation](../../mechanics/gravitation-and-central-forces/orbit-equation.md) gives a conic with the attracting body at a focus. This page treats the ellipse.

To describe orientation we need axes that do not rotate with the Earth. For Earth satellites the origin is the Earth's centre, $z$ points north along the rotation axis, and $x$ points to the vernal equinox, a direction fixed (very nearly) among the stars. The equator is the $xy$ plane. The orbit crosses it going north at the **ascending node**.

| Element | Meaning | Range (ellipse) |
|---|---|---|
| $a$, semi-major axis | half the longest diameter: size | $a > 0$ |
| $e$, eccentricity | shape | $0 \le e < 1$ |
| $i$, inclination | angle between the orbital and equatorial planes | $0$ to $180^\circ$ |
| $\Omega$, right ascension of the ascending node | from $x$ to the node, in the equator | $0$ to $360^\circ$ |
| $\omega$, argument of periapsis | from the node to periapsis, in the orbital plane | $0$ to $360^\circ$ |
| $\theta$, true anomaly | from periapsis to the satellite, in the orbital plane | $0$ to $360^\circ$ |

The angles $\omega$ and $\theta$ are measured in the direction of motion. Periapsis is the point closest to the attracting body (perigee for the Earth), at distance $a(1-e)$; apoapsis is the farthest, at $a(1+e)$. An inclination above $90^\circ$ means that the satellite moves westward, against the Earth's rotation.

![Left: the orientation angles. The shaded disc is the equatorial plane, the orbit is dashed where it lies south of it. Right: an orbit with $e = 0.312$, drawn to scale with its auxiliary circle. The true anomaly $\theta$ is measured at the focus, the eccentric anomaly $E$ at the centre, towards the point of the circle (square) level with the satellite (dot). The shaded area is what the radius has swept since periapsis.](../../../figures/aerospace-engineering/spaceflight/orbital-elements-geometry.svg)

## From position and velocity to elements

Let $\vec r$ and $\vec v$ be known at one instant, with magnitudes $r$ and $v$.

**Size.** The energy per unit mass is conserved and depends only on $a$:

$$
\varepsilon = \frac{v^2}{2} - \frac{\mu}{r} = -\frac{\mu}{2a} \quad\Rightarrow\quad a = -\frac{\mu}{2\varepsilon} .
$$

**Plane.** The specific angular momentum $\vec h = \vec r\times\vec v$ is constant and perpendicular to the orbit. The angle between $\vec h$ and $z$ is the inclination, so $\cos i = h_z/h$. The line of nodes lies in both planes, so it is perpendicular to both normals, and $\vec n = \uK\times\vec h = (-h_y, h_x, 0)$ points to the ascending node. Then $\Omega$ is the angle whose cosine is $n_x/n$ and whose sine is $n_y/n$.

**Shape and periapsis.** Let $\vers{r}$, $\vers{\theta}$ and $\vers{h}$ be the radial, transverse and normal unit vectors, and $\varphi$ the polar angle in the plane, so that $h = r^2\dot\varphi$. Since $\vec h$ is constant,

$$
\frac{\dd}{\dd t}(\vec v\times\vec h) = \vec a\times\vec h = -\frac{\mu}{r^2}\,\vers{r}\times\left(r^2\dot\varphi\,\vers{h}\right) = \mu\dot\varphi\,\vers{\theta} = \mu\frac{\dd\vers{r}}{\dd t},
$$

where $\vers{r}\times\vers{h} = -\vers{\theta}$, and $\vec a$ here is the acceleration. The two ends have the same derivative, so the **eccentricity vector**

$$
\vec e = \frac{\vec v\times\vec h}{\mu} - \frac{\vec r}{r}
$$

does not change. Its scalar product with $\vec r$ is $\vec e\cdot\vec r = h^2/\mu - r$, because $\vec r\cdot(\vec v\times\vec h) = (\vec r\times\vec v)\cdot\vec h = h^2$. If $\theta$ is the angle between $\vec e$ and $\vec r$, this reads $r = (h^2/\mu)/(1 + e\cos\theta)$: exactly the orbit equation. So $\vec e$ has magnitude $e$ and points to periapsis.

**Remaining angles.** These follow from scalar products:

$$
\cos\omega = \frac{\vec n\cdot\vec e}{n\,e}, \qquad \cos\theta = \frac{\vec e\cdot\vec r}{e\,r} .
$$

A cosine does not distinguish an angle from its opposite. If $e_z < 0$, periapsis is south of the equator and $\omega$ lies between $180^\circ$ and $360^\circ$. If $\vec r\cdot\vec v < 0$, the satellite is approaching periapsis and $\theta$ lies between $180^\circ$ and $360^\circ$.

## Time along the orbit

The true anomaly does not grow uniformly, because the satellite is fastest at periapsis. [Kepler's second law](../../mechanics/gravitation-and-central-forces/keplers-laws.md) gives the clock: the swept area grows uniformly.

Place the origin at the centre of the ellipse, with semi-minor axis $b = a\sqrt{1-e^2}$. The ellipse is a circle of radius $a$ squeezed by $b/a$ across its long axis, so its points are $x = a\cos E$, $y = b\sin E$, where $E$ is the **eccentric anomaly**. On the circle, the area between periapsis, the focus (at $x = ae$) and the point is a sector minus a triangle, $\tfrac12a^2E - \tfrac12(ae)(a\sin E)$. Squeezing multiplies areas by $b/a$, so the swept area is $\tfrac12ab\,(E - e\sin E)$. It must equal the fraction $t/T$ of the whole area $\pi ab$, where $t$ is the time since periapsis and $T$ the period. Hence **Kepler's equation**:

$$
M = E - e\sin E, \qquad M = n_0t, \qquad n_0 = \frac{2\pi}{T} = \sqrt{\frac{\mu}{a^3}} .
$$

The **mean anomaly** $M$ grows uniformly at the mean motion $n_0$ (in $\mathrm{rad/s}$). Angles are in radians here. For this reason catalogues often list $M$ at a stated instant, the epoch, in place of $\theta$.

To connect $E$ and $\theta$, note that the distance to the focus along $x$ is $r\cos\theta = a(\cos E - e)$, and adding squares gives $r = a(1 - e\cos E)$. Therefore

$$
1 - \cos\theta = \frac{(1+e)(1-\cos E)}{1-e\cos E}, \qquad 1 + \cos\theta = \frac{(1-e)(1+\cos E)}{1-e\cos E},
$$

and dividing, with $\tan^2(\theta/2) = (1-\cos\theta)/(1+\cos\theta)$,

$$
\tan\frac\theta2 = \sqrt{\frac{1+e}{1-e}}\,\tan\frac E2 .
$$

From position to time every step is direct. From time to position we must solve Kepler's equation for $E$, which has no solution in elementary functions. Newton's method gives

$$
E_{k+1} = E_k - \frac{E_k - e\sin E_k - M}{1 - e\cos E_k} .
$$

## Worked example

With $\mu = 398\,600\unit{km^3/s^2}$, a satellite has $\vec r = (6000, -3000, 4000)\unit{km}$ and $\vec v = (4, 7, 1)\unit{km/s}$.

1. $r = 7810\unit{km}$ and $v = 8.124\unit{km/s}$, so $\varepsilon = -18.04\unit{km^2/s^2}$ and $a = 11\,050\unit{km}$.
2. $\vec h = (-31\,000, 10\,000, 54\,000)\unit{km^2/s}$, $h = 63\,063\unit{km^2/s}$, so $i = \arccos(54\,000/63\,063) = 31.1^\circ$.
3. $\vec n = (-10\,000, -31\,000, 0)$ is in the third quadrant: $\Omega = 252.1^\circ$.
4. $\vec e = (0.1550, -0.2356, 0.1326)$, so $e = 0.312$. Since $e_z > 0$, $\omega = 55.5^\circ$.
5. $\vec r\cdot\vec v = 7000\unit{km^2/s} > 0$, so the satellite is moving outward and $\theta = 27.1^\circ$.

For the clock, $n_0 = 5.435\times10^{-4}\unit{rad/s}$ and $T = 192.7\unit{min}$. From $\theta$ we get $E = 0.3453$ and $M = 0.2398$, so the satellite passed perigee $M/n_0 = 441\unit{s}$ earlier.

Where is it one hour later? $M = 0.2398 + 3600\,n_0 = 2.1964$. Starting from $E_0 = M$, Newton's method gives $2.4100$, $2.4056$, $2.4056$. Then $E = 137.8^\circ$, $\theta = 148.8^\circ$ and $r = 13\,603\unit{km}$. This is the position in the right panel of the figure.

## Checks, mistakes and connections

- **Independent check.** The eccentricity also follows from $h^2 = \mu a(1-e^2)$: here $e = \sqrt{1 - 9977/11\,050} = 0.312$, in agreement.
- **Dimensions.** $\vec v\times\vec h$ has dimension $[L]^3[T]^{-2}$, the same as $\mu$, so $\vec e$ is a pure number.
- **Circular limit.** For $e = 0$ the three anomalies coincide and the motion is uniform.
- **Undefined angles.** A circular orbit has no periapsis, so $\omega$ and $\theta$ lose their meaning; one uses the angle from the node, $\omega + \theta$ for nearly circular orbits. An equatorial orbit has no node, so $\Omega$ is undefined. Near these cases the angles are very sensitive to small errors, although the orbit itself is perfectly well determined.
- **Degrees in Kepler's equation.** The term $e\sin E$ is in radians. Mixing units gives a wrong time without any warning.
- **Rotating axes.** Position and velocity must refer to non-rotating axes. A velocity measured relative to the ground must first be corrected for the Earth's rotation.

Real orbits are not exact ellipses. The flattening of the Earth, air drag and the Moon make the elements drift, as described in [orbital perturbations](orbital-perturbations.md); the elements computed at one instant are then those of the ellipse that the satellite would follow if the disturbances stopped. Changing the elements on purpose, by firing an engine, is the subject of [orbital manoeuvres](orbital-manoeuvres.md).
