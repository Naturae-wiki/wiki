---
id: mechanics/gravitation-and-central-forces/effective-potential
title: Effective potential
summary: "A one-dimensional potential that adds the centrifugal barrier L^2/(2 mu r^2) to the real potential, turning radial motion in a central force into a problem on a line."
prerequisites: [mechanics/gravitation-and-central-forces/two-body-problem, mechanics/work-and-energy/energy-diagrams]
tags: [central-force, effective-potential, orbits]
aliases: [potenziale efficace]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

For motion in a central force the angular momentum is conserved, which lets us eliminate the angular coordinate and study the distance $r$ from the center as if it were a one-dimensional problem.

## Reduction to one dimension

Consider a particle of mass $\mu$ (the [reduced mass](two-body-problem.md) of the relative motion) in the central potential $U(r)$. In polar coordinates $(r,\varphi)$ in the orbital plane, the angular momentum is $L = \mu r^2\dot\varphi$, constant. Substituting $\dot\varphi = L/(\mu r^2)$ in the energy,

$$
E = \tfrac12\mu\,\dot r^2 + \frac{L^2}{2\mu r^2} + U(r) = \tfrac12\mu\,\dot r^2 + U_\text{eff}(r)
$$

with the **effective potential**

$$
U_\text{eff}(r) = U(r) + \frac{L^2}{2\mu r^2}
$$

The extra term is the kinetic energy of the angular motion, written as a function of $r$ alone; it acts as a repulsive **centrifugal barrier** that grows as $1/r^2$, keeping the particle from the center if $L\neq 0$. The radial motion obeys $\mu\ddot r = -\dd U_\text{eff}/\dd r$, and $\dot r^2 = \frac{2}{\mu}\,[E - U_\text{eff}(r)] \ge 0$ restricts $r$ to the region where $E \ge U_\text{eff}$.

## The attractive inverse-square case

For gravity or the attractive Coulomb force, $U = -k/r$ with $k > 0$ (for gravity $k = G m_1 m_2$). Then $U_\text{eff} = -k/r + L^2/(2\mu r^2)$, which is repulsive at small $r$ and attractive at large $r$, with a single minimum at

$$
r_0 = \frac{L^2}{\mu k}, \qquad U_\text{eff}(r_0) = -\frac{\mu k^2}{2L^2}
$$

Dimensional check: $L^2/(\mu k)$ has $([M][L]^2[T]^{-1})^2/([M]\cdot[M][L]^3[T]^{-2}) = [L]$. The behaviour depends on $E$:

- $E = U_\text{eff}(r_0)$: the radius is fixed at $r_0$, a **circular orbit**, with $E = -k/(2r_0)$.
- $U_\text{eff}(r_0) < E < 0$: $r$ oscillates between two turning points $r_\text{min}$ and $r_\text{max}$ (roots of $E = U_\text{eff}$): a bound orbit.
- $E \ge 0$: there is only the inner turning point and the particle comes from infinity and goes back: an unbound orbit.

## Example and small oscillations

A satellite of $m \ll M_\oplus$ in a circular orbit of radius $r_0 = 7000\unit{km}$ around the Earth has $v = \sqrt{GM_\oplus/r_0} = \sqrt{3.986\times10^{14}/7\times10^6} \approx 7.55\unit{km/s}$ and $E = -k/(2r_0)$, per unit mass $-2.85\times10^{7}\unit{J/kg}$. A slight radial kick makes $r$ oscillate about $r_0$ with angular frequency $\omega_r = \sqrt{U_\text{eff}''(r_0)/\mu}$. For $U\propto -1/r$, $U_\text{eff}'' = k/r_0^3$, so $\omega_r = \sqrt{k/(\mu r_0^3)}$, equal to the orbital angular frequency $\dot\varphi$: radial and angular periods coincide, which is why the orbits close.
