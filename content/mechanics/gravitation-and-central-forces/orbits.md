---
id: mechanics/gravitation-and-central-forces/orbits
title: Orbits
summary: "Bound and unbound trajectories in an inverse-square force are conic sections, ellipses, parabolas or hyperbolas, with shape set by the energy and angular momentum."
prerequisites: [mechanics/gravitation-and-central-forces/orbit-equation]
tags: [gravitation, orbits, conic-sections]
aliases: [orbite]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Solving the radial equation of the [effective potential](effective-potential.md) for the inverse-square force gives the orbit $r(\varphi)$ in closed form, and the answer explains [Kepler's laws](keplers-laws.md).

## The orbit equation

For a particle (reduced mass $\mu$) attracted by $U = -k/r$, with angular momentum $L = \mu r^2\dot\varphi$, change variable to $u = 1/r$ and eliminate time using $\dd/\dd t = (L u^2/\mu)\,\dd/\dd\varphi$. The radial equation $\mu\ddot r = L^2/(\mu r^3) - k/r^2$ becomes the linear (Binet) equation

$$
\frac{\dd^2 u}{\dd\varphi^2} + u = \frac{\mu k}{L^2}
$$

whose solution is $u = \mu k/L^2\,[1 + e\cos(\varphi - \varphi_0)]$, where $e\ge 0$ and $\varphi_0$ are integration constants. Taking $\varphi_0 = 0$, the orbit is

$$
r(\varphi) = \frac{p}{1 + e\cos\varphi}, \qquad p = \frac{L^2}{\mu k}, \qquad e = \sqrt{1 + \frac{2EL^2}{\mu k^2}}
$$

with $E$ the energy (the expression of $e$ follows from the energy at the turning point). This is the polar equation of a **conic section** with the center of force at a focus; $p$ is the semi-latus rectum and $e$ the eccentricity.

## Classification

- $E < 0$: $0 \le e < 1$, an **ellipse** (bound orbit). $e = 0$ is a circle, $E = -\mu k^2/(2L^2)$.
- $E = 0$: $e = 1$, a **parabola**, which just reaches infinity with zero speed.
- $E > 0$: $e > 1$, a **hyperbola**, with speed $\sqrt{2E/\mu}$ left at infinity.

For an ellipse, perihelion and aphelion are $r_\text{min} = p/(1+e)$ and $r_\text{max} = p/(1-e)$, so the semi-major axis is $a = (r_\text{min} + r_\text{max})/2 = p/(1-e^2)$, and one finds $E = -k/(2a)$: the energy depends only on $a$. The area of the ellipse is $\pi a^2\sqrt{1-e^2}$ and the area law $\dd A/\dd t = L/(2\mu)$ gives the period $T = 2\pi a^{3/2}\sqrt{\mu/k}$, which is [Kepler's third law](keplers-laws.md) with $k = G M m$, $\mu \approx m$.

## Example

A satellite is at perigee at $r_p = 7000\unit{km}$ from the center of the Earth, moving at $v_p = 8.0\unit{km/s}$, tangentially. Take $GM_\oplus = 3.986\times10^{14}\unit{m^3/s^2}$, so per unit mass $k/\mu = GM_\oplus$. Then $L/\mu = r_p v_p = 5.6\times10^{10}\unit{m^2/s}$, and $p = (L/\mu)^2/(k/\mu) = 7.868\times10^6\unit{m}$. At perigee $r_p = p/(1+e)$, so $e = p/r_p - 1 \approx 0.124$, an ellipse since $v_p$ is above the circular speed $7.55\unit{km/s}$ but below the escape speed $\sqrt2\cdot 7.55 = 10.7\unit{km/s}$. The semi-major axis is $a = p/(1-e^2) \approx 7991\unit{km}$ and the apogee distance $a(1+e) \approx 8982\unit{km}$, i.e. altitude $\approx 2611\unit{km}$ above a radius of $6371\unit{km}$. The period is $2\pi\sqrt{a^3/GM_\oplus} \approx 7109\unit{s} \approx 118.5$ minutes.

Limiting case: as $L \to 0$, $e \to 1$ and $p \to 0$: the ellipse collapses to a line segment through the center (radial fall). The inverse-square force is also special because the ellipse does not precess, a property explained by the [Runge-Lenz vector](runge-lenz-vector.md).
