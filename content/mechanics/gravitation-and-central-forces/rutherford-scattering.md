---
id: mechanics/gravitation-and-central-forces/rutherford-scattering
title: Classical scattering and Rutherford scattering
summary: "Deflection of particles by a central force, characterized by the differential cross section, with Rutherford's result for the repulsive Coulomb force."
prerequisites: [mechanics/gravitation-and-central-forces/orbits]
tags: [scattering, cross-section, coulomb]
aliases: [scattering di Rutherford, diffusione di Rutherford]
references:
  - title: "Rutherford scattering experiments"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rutherford_scattering_experiments"
    license: "CC-BY-SA-4.0"
    note: "Dates and results of the Geiger and Marsden experiments, 1 in 8,000 reflected, dependences verified in 1913, deviations for light nuclei."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
How do you find out what is inside something too small to see? Throw things at it and watch how they bounce. In a **scattering experiment** a beam of particles strikes a target, and one counts how many leave in each direction. The pattern reveals the force. Between 1909 and 1913 Hans Geiger and Ernest Marsden, in Ernest Rutherford's laboratory in Manchester, did this with alpha particles and thin metal foils. Most went almost straight through, but a very few bounced back. Rutherford showed in 1911 that this happens if the positive charge of an atom is packed in a tiny, heavy **nucleus**, and calculated how many should go where.

## Impact parameter and cross section

A particle arrives along a straight line which, if continued, would miss the centre of force by a distance $b$, the **impact parameter**, in metres. After the encounter it moves off at an angle $\theta$ to its original direction. Small $b$ means a close encounter and, for a repulsive force, a large $\theta$.

Nobody can aim at a nucleus with a chosen $b$. A beam covers all values uniformly, so the useful question is statistical. Let the beam carry $I$ particles per square metre per second. The number scattered per second into a small solid angle $\dd\Omega$ is proportional to $I$, and the proportionality factor is an area:

$$
\dot N = I\,\frac{\dd\sigma}{\dd\Omega}\,\dd\Omega .
$$

Here $\dd\sigma/\dd\Omega$ is the **differential cross section**, in $\mathrm{m^2}$ per steradian. It is the area of the beam from which particles are sent into each unit of solid angle.

Suppose each $\theta$ comes from one $b$. Particles with impact parameters between $b$ and $b + \dd b$ cross a ring of area $2\pi b\,|\dd b|$. They emerge between $\theta$ and $\theta + \dd\theta$, that is into $\dd\Omega = 2\pi\sin\theta\,|\dd\theta|$. Dividing,

$$
\frac{\dd\sigma}{\dd\Omega} = \frac{b}{\sin\theta}\left|\frac{\dd b}{\dd\theta}\right| .
$$

This holds for any central force. The force enters through the function $b(\theta)$.

## Deflection by a Coulomb force

A projectile of charge $q_1$ and mass $m$ approaches a fixed charge $q_2$ of the same sign, with speed $v$ far away and energy $E = \tfrac12mv^2$. The force is a repulsion $k/r^2$ with $k = q_1q_2/(4\pi\varepsilon_0)$, in $\mathrm{J\,m}$. The path is a hyperbola, as described in [orbits](orbits.md), but the angle can be found without it.

By energy conservation, the particle leaves with the same speed $v$. Its momentum has only turned by $\theta$, so the change is the base of an isosceles triangle: $|\Delta\vec p| = 2mv\sin(\theta/2)$. It points along the symmetry axis of the path. Let $\varphi$ be the angle of the particle's position measured from this axis. The component of the force along it is $(k/r^2)\cos\varphi$, and

$$
|\Delta\vec p| = \int\frac{k}{r^2}\cos\varphi\,\dd t .
$$

Angular momentum is conserved, $mr^2\dot\varphi = mvb$, so $\dd t/r^2 = \dd\varphi/(vb)$ and the unknown distance disappears. The angle $\varphi$ runs from $-(\pi - \theta)/2$ to $+(\pi - \theta)/2$:

$$
|\Delta\vec p| = \frac{k}{vb}\int_{-(\pi-\theta)/2}^{(\pi-\theta)/2}\cos\varphi\,\dd\varphi = \frac{2k}{vb}\cos\frac\theta2 .
$$

Equating the two expressions, with $mv^2 = 2E$,

$$
\tan\frac\theta2 = \frac{k}{2Eb}, \qquad b = \frac{k}{2E}\cot\frac\theta2 .
$$

**Limits.** For $b \to \infty$, $\theta \to 0$: a distant particle is not deflected. For $b \to 0$, $\theta \to 180^\circ$: a head-on particle comes straight back.

## The Rutherford formula

Differentiate: $|\dd b/\dd\theta| = \dfrac{k}{4E\sin^2(\theta/2)}$. Insert this in the cross section, and use $\sin\theta = 2\sin(\theta/2)\cos(\theta/2)$:

$$
\frac{\dd\sigma}{\dd\Omega} = \frac{k}{2E}\,\frac{\cos(\theta/2)}{\sin(\theta/2)}\cdot\frac{1}{2\sin(\theta/2)\cos(\theta/2)}\cdot\frac{k}{4E\sin^2(\theta/2)} = \left(\frac{k}{4E}\right)^2\frac{1}{\sin^4(\theta/2)} .
$$

This is the **Rutherford formula**. An energy times a length divided by an energy is a length, so its square is an area, as it should be. It makes three sharp predictions: the number of particles falls as $1/\sin^4(\theta/2)$, as $1/E^2$ (hence $1/v^4$), and grows as the square of the nuclear charge. Geiger and Marsden confirmed these dependences in 1913.

![Left: paths of 5 MeV alpha particles near a gold nucleus, to scale, for five impact parameters; the dashed circle marks the closest distance reached head-on, 45.5 fm, and the nucleus is drawn at about its real size. Right: the differential cross section on a logarithmic scale. Deflections beyond 90° are thousands of times rarer than those of 10°, but not absent.](../../../figures/mechanics/gravitation-and-central-forces/rutherford-trajectories.svg)

## Worked example: alpha particles on gold

An alpha particle ($Z_1 = 2$) of $5.0\unit{MeV}$ meets a gold nucleus ($Z_2 = 79$). With $e^2/(4\pi\varepsilon_0) = 1.44\unit{MeV\,fm}$, where $1\unit{fm} = 10^{-15}\unit{m}$, we have $k = 2\times79\times1.44 = 227.5\unit{MeV\,fm}$. Treat the nucleus as fixed.

- **Closest approach, head-on.** All the kinetic energy has become potential: $k/d = E$, so $d = 227.5/5.0 = 45.5\unit{fm}$.
- **Impact parameter for $90^\circ$.** $b = (k/2E)\cot45^\circ = 22.8\unit{fm}$.
- **Cross section at $90^\circ$.** $(11.38\unit{fm})^2/\sin^445^\circ = 518\unit{fm^2/sr}$, or $5.2$ barn per steradian ($1\ \text{barn} = 100\unit{fm^2}$).

What fraction bounces backwards from a gold foil $0.40\unit{\mu m}$ thick? A particle is turned by more than $90^\circ$ if its line of approach passes within $22.8\unit{fm}$ of a nucleus, so each nucleus offers a disc of area $\pi b^2 = 1626\unit{fm^2} = 1.63\times10^{-27}\unit{m^2}$. Gold has $5.90\times10^{28}$ nuclei per cubic metre, hence $2.36\times10^{22}$ per square metre of foil. The discs cover the fraction $2.36\times10^{22}\times1.63\times10^{-27} = 3.8\times10^{-5}$ of the beam: about one particle in $26\,000$. In the 1909 experiment, with a thicker platinum reflector, about 1 in $8000$ came back.

## Why it had to be a nucleus

Suppose instead that the same charge filled the whole atom, about $1.4\times10^{-10}\unit{m}$ in radius. The strongest repulsion, at the edge, would then be that of a close approach of $1.4\times10^5\unit{fm}$, not $45\unit{fm}$. For small angles $\theta \approx k/(Eb)$, which with $b$ of this size is about $0.02^\circ$. The roughly $1400$ atomic layers of the foil would push in random directions, and the total would be of the order of $\sqrt{1400}\times0.02^\circ$, less than a degree. Bouncing back would be practically impossible. A single violent collision with something small and heavy is needed. The electrons cannot provide it: they are over $7000$ times lighter than an alpha particle.

The formula also shows its own limits. If the projectile *touches* the nucleus, forces other than Coulomb's act and the counts depart from the formula. For gold, with a radius of about $7\unit{fm}$, this does not happen at $5\unit{MeV}$. It needs roughly $25\unit{MeV}$. For light nuclei, which repel less, deviations appear sooner. They gave the first estimates of [nuclear size](../../nuclear-physics/nuclear-properties/nuclear-size.md).

## Common mistakes and limits

- **"The total cross section is the size of the nucleus."** For this force it is infinite: $1/\sin^4(\theta/2)$ diverges at $\theta = 0$, because the Coulomb force reaches out for ever and deflects even distant particles a little. In real atoms the electrons screen the charge beyond a certain distance and remove the divergence.
- **Confusing $b$ with the closest distance.** At $90^\circ$, $b = 22.8\unit{fm}$ but the particle never comes nearer than $54.9\unit{fm}$.
- **Forgetting recoil.** For light targets use the energy and angle in the [centre-of-mass frame](../newtonian-dynamics/center-of-mass-frame.md). For gold this changes $E$ by only $2\,\%$.
- **Reading the sign of the force from the counts.** Only $k^2$ appears, so an attraction gives the same distribution.

A remarkable accident helped Rutherford. Quantum mechanics, unknown in 1911, gives exactly the same formula for a pure Coulomb force at speeds well below that of light. For identical particles, or fast ones, the result changes.

## Connections

The calculation uses conservation of [angular momentum](../angular-momentum/conservation-of-angular-momentum.md) and the [orbital energy](orbital-energy.md) of unbound motion. The idea of a [cross section](../../particle-physics/overview/cross-sections.md) is the common language of nuclear and particle physics, and the many gentle encounters with electrons, neglected here, are what slows the particle down, as described by the [Bethe–Bloch formula](../../nuclear-physics/radiation-matter-interaction/energy-loss-bethe-bloch.md).
