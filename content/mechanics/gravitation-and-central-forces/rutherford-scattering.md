---
id: mechanics/gravitation-and-central-forces/rutherford-scattering
title: Classical scattering and Rutherford scattering
summary: "Deflection of particles by a central force, characterized by the differential cross section, with Rutherford's result for the repulsive Coulomb force."
prerequisites: [mechanics/gravitation-and-central-forces/orbits]
tags: [scattering, cross-section, coulomb]
aliases: [scattering di Rutherford, diffusione di Rutherford]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

In a scattering experiment a beam of particles is fired at a target and the number deflected through each angle is counted. From the distribution of deflections one infers the force. Rutherford's analysis of alpha particles on gold showed that the atom has a small, massive nucleus.

## Cross section

Consider a uniform beam of particles with intensity (flux) $I$, the number crossing unit area per unit time. A particle moving along a line at perpendicular distance $b$ from the center of force, the **impact parameter**, is deflected by an angle $\theta(b)$. The number of particles scattered per unit time into the solid angle $\dd\Omega$ around $\theta$ is $I\,\dd\sigma$, which defines the **differential cross section** $\dd\sigma/\dd\Omega$, with dimensions of area per steradian. If $\theta$ decreases monotonically with $b$, the particles with impact parameters between $b$ and $b + \dd b$ pass through the ring of area $2\pi b\,|\dd b|$ and are scattered into $\dd\Omega = 2\pi\sin\theta\,\dd\theta$, so

$$
\frac{\dd\sigma}{\dd\Omega} = \frac{b}{\sin\theta}\left|\frac{\dd b}{\dd\theta}\right|
$$

## Rutherford scattering

For a projectile of charge $q_1$ and energy $E = \tfrac12 mv^2$ far away, repelled by a fixed charge $q_2$, with $U = k/r$ and $k = q_1 q_2/(4\pi\varepsilon_0) > 0$, the orbit is a hyperbola. The [orbit equation](orbits.md) for a repulsive force, with $e = \sqrt{1 + (2Eb/k)^2}$ (using $L = mvb$), gives the deflection angle through $\tan(\theta/2) = k/(2Eb)$, that is

$$
b = \frac{k}{2E}\cot\frac{\theta}{2}
$$

Differentiating and inserting in the cross section formula,

$$
\frac{\dd\sigma}{\dd\Omega} = \left(\frac{k}{4E}\right)^2\frac{1}{\sin^4(\theta/2)}
$$

This is the **Rutherford formula**. Dimensional check: $k/E$ is a length, so the result is an area per steradian. The cross section is large at small angles and falls off as $\theta^{-4}$; as $\theta\to 0$ it diverges, reflecting the long range of the Coulomb force: the total cross section is infinite. A model with positive charge spread uniformly through the atom would give almost no large-angle scattering, and the observation of rare backward scattering ($\theta > 90^\circ$) pointed to a compact nucleus.

## Example: alpha particles on gold

An alpha particle ($Z_1 = 2$) of $E = 5\unit{MeV}$ strikes a gold nucleus ($Z_2 = 79$), using $e^2/(4\pi\varepsilon_0) = 1.44\unit{MeV\,fm}$. Then $k = 2\cdot 79\cdot 1.44 = 227.5\unit{MeV\,fm}$ and, neglecting the recoil of the nucleus,

- distance of closest approach in a head-on collision, where all kinetic energy becomes potential: $d = k/E = 45.5\unit{fm}$;
- impact parameter for a deflection of $90^\circ$: $b = (k/2E)\cot 45^\circ = 22.75\unit{fm}$;
- cross section at $90^\circ$: $(k/4E)^2/\sin^4 45^\circ = 11.375^2\cdot 4 \approx 518\unit{fm^2/sr}$.

Since $1\unit{fm} = 10^{-15}\unit{m}$, the closest approach is far larger than the nuclear radius of gold ($\approx 7\unit{fm}$), so the Rutherford formula holds at this energy.

The formula for the cross section is also valid in quantum mechanics for the Coulomb potential. For an attractive force, the result is the same, since only $k^2$ enters.
