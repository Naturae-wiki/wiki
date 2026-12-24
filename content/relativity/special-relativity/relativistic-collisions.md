---
id: relativity/special-relativity/relativistic-collisions
title: Relativistic collisions
summary: Conservation of four-momentum in elastic and inelastic collisions at high speed.
prerequisites: [relativity/special-relativity/mass-energy-equivalence]
tags: [relativity, special-relativity, collisions, four-momentum, invariant-mass, compton-scattering]
aliases: [urti relativistici, collisioni relativistiche]
references:
  - title: "Collision geometry of relativistic spinning particles"
    author: "Simone Calogero"
    url: "https://arxiv.org/abs/2607.05254"
    license: "CC-BY-4.0"
    note: "Section 2: elastic collision with four-momentum conservation, invariant mass, equal and unchanged momenta in the CM frame, free direction. Elastic only."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two lumps of clay collide and stick. Newton says that momentum is conserved, mass is conserved, and part of the kinetic energy is "lost". Relativity tells the story with fewer exceptions: momentum and total energy are both conserved, always, and the kinetic energy that disappears reappears as extra mass of the lump. All the rules for collisions reduce to one statement about one four-vector. The rest is choosing a clever way to use it.

## Statement

Consider an isolated set of particles which interact only for a short time. Before and after, they are far apart and free. Each has a four-momentum

$$
P_i = \left(\frac{E_i}{c}, \vec p_i\right),\qquad P_i\cdot P_i = \frac{E_i^2}{c^2} - |\vec p_i|^2 = m_i^2c^2 ,
$$

with energies in joules, momenta in $\mathrm{kg\,m/s}$, invariant masses $m_i$ in kilograms, and signature $(+,-,-,-)$. Then, in every inertial frame,

$$
\sum_\text{before}P_i = \sum_\text{after}P_j .
$$

These are four equations: conservation of total energy and of the three components of momentum. They hold for every collision. The number of particles and their masses may change.

- **Elastic** collision: the same particles come out, with the same masses. Since $\sum E$ and $\sum mc^2$ are both unchanged, the total kinetic energy is conserved too.
- **Inelastic** collision: masses change. Since $\sum E = \sum mc^2 + \sum K$ is conserved, the change of kinetic energy is the opposite of the change of rest energy,

$$
\Delta K = -c^2\,\Delta\Big(\sum m\Big).
$$

## Invariant mass and the centre-of-momentum frame

Let $P = (E/c, \vec p)$ be the *total* four-momentum. Its squared norm defines the **invariant mass** $M$ of the system:

$$
M^2c^4 = E^2 - (pc)^2 .
$$

It has two virtues. It is the same in all frames, and, because $P$ is conserved, it is the same before and after. A number computed before the collision in the laboratory can be equated to a number computed after it in any other frame. This trick solves most problems.

The natural other frame is the **centre-of-momentum frame** (CM frame), in which $\vec p = 0$. It exists unless all the particles are massless and move in the same direction. In a boost along $\vec p$ the new momentum is $\gamma\,(p - VE/c^2)$, which vanishes for

$$
\vec V = \frac{c^2\vec p}{E},\qquad \gamma_V = \frac{1}{\sqrt{1 - V^2/c^2}} = \frac{E}{Mc^2} .
$$

In the CM frame the total energy is $Mc^2$, the smallest value it has in any frame. All of it is, in principle, available for making new particles.

**Elastic collisions of two bodies** are simple there. The momenta are opposite, before and after. Conservation of energy then fixes their common magnitude, because the total energy grows steadily with that magnitude and has only one value of it for the given masses. So each body keeps its speed, and the collision only *turns* the line of motion through some angle $\theta^*$. The laws of conservation do not say which angle; that depends on the forces and on how centrally the bodies meet.

## Sticking together

A body of mass $m$ and velocity $u$ hits an equal body at rest, and they stick. With $\gamma = 1/\sqrt{1-u^2/c^2}$, the totals are $E = (\gamma+1)\,mc^2$ and $p = \gamma mu$. Using $\gamma^2u^2/c^2 = \gamma^2 - 1$,

$$
M^2 = m^2\left[(\gamma+1)^2 - (\gamma^2-1)\right] = 2(\gamma+1)\,m^2,\qquad
V = \frac{\gamma}{\gamma+1}\,u .
$$

For slow bodies $\gamma \to 1$, so $M \to 2m$ and $V \to u/2$, as in the Newtonian [inelastic collision](../../mechanics/newtonian-dynamics/inelastic-collisions.md).

**Numbers.** Let $u = 0.8\,c$, so $\gamma = 5/3$. Then $M = \sqrt{16/3}\,m = 2.309\,m$ and $V = 0.5\,c$. Before, $K = (\gamma-1)mc^2 = 0.667\,mc^2$. After, $\gamma_V = 1.1547$ and $K = 0.1547\times2.309\,mc^2 = 0.357\,mc^2$. The missing kinetic energy, $0.309\,mc^2$, is exactly the added mass, $(2.309 - 2)\,m$, times $c^2$. In the lump it exists as heat and other internal energy. If the lump cools by radiating, its mass falls again.

![Left: energy against momentum for a body at 0.8 c that hits an equal one at rest and sticks. The two four-momenta add tip to tail, and the sum lies on the hyperbola of mass 2.31 m, above the dashed one of mass 2 m. Right: angle between two equal bodies after a symmetric elastic collision with one of them initially at rest. It is 90 degrees at low energy, 78.5 degrees when the kinetic energy equals the rest energy, and smaller and smaller beyond](../../../figures/relativity/special-relativity/four-momentum-collision.svg)

## Elastic collision of equal masses

In the Newtonian [elastic collision](../../mechanics/newtonian-dynamics/elastic-collisions.md) of a ball with an equal ball at rest, the two leave at right angles. How does this change?

The CM frame moves with $\gamma_V = E/Mc^2 = (\gamma+1)/\sqrt{2(\gamma+1)} = \sqrt{(\gamma+1)/2}$. In it each body has speed $V$, because the target, at rest in the laboratory, moves there at $-V$. Let the projectile be turned through $\theta^*$. With $E^*$ the energy of each body in the CM frame, its momentum is $p^* = E^*V/c^2$. Going back to the laboratory,

$$
p_y = p^*\sin\theta^*,\qquad p_x = \gamma_V\left(p^*\cos\theta^* + \frac{VE^*}{c^2}\right) = \gamma_Vp^*\,(\cos\theta^* + 1),
$$

$$
\tan\theta_1 = \frac{\sin\theta^*}{\gamma_V\,(1 + \cos\theta^*)} = \frac{1}{\gamma_V}\tan\frac{\theta^*}{2} .
$$

For the target replace $\theta^*$ by $\pi - \theta^*$, on the other side: $\tan\theta_2 = \frac{1}{\gamma_V}\cot\frac{\theta^*}{2}$. The unknown angle cancels in the product:

$$
\tan\theta_1\,\tan\theta_2 = \frac{1}{\gamma_V^2} = \frac{2}{\gamma+1} .
$$

At low speed the product is $1$, which means $\theta_1 + \theta_2 = 90^\circ$. At higher speed it is less than $1$, and the angle between the bodies is *smaller* than $90^\circ$ (unless the collision is head-on). In the symmetric case $\theta_1 = \theta_2 = \arctan\sqrt{2/(\gamma+1)}$. For $\gamma = 2$ the total is $78.5^\circ$, and for $\gamma = 11$ it is $44.4^\circ$. Tracks of fast protons striking protons at rest show this narrowing.

## Light on an electron

A photon of wavelength $\lambda$ hits an electron at rest and is deflected through an angle $\theta$. This is *Compton scattering*. Let $Q, Q'$ be the four-momenta of the photon before and after, and $P, P'$ those of the electron. Conservation gives $P' = P + Q - Q'$. We do not care about the recoiling electron, so remove it by squaring: $P'^2 = P^2 = m^2c^2$, and $Q^2 = Q'^2 = 0$. Therefore

$$
0 = 2P\cdot(Q - Q') - 2Q\cdot Q' .
$$

With the electron at rest, $P = (mc, 0)$, and photons of energies $\varepsilon$ and $\varepsilon'$, momentum $\varepsilon/c$ and $\varepsilon'/c$,

$$
m\,(\varepsilon - \varepsilon') = \frac{\varepsilon\varepsilon'}{c^2}\,(1 - \cos\theta).
$$

Divide by $m\,\varepsilon\varepsilon'/c$ and use $\varepsilon = hc/\lambda$, with $h$ Planck's constant:

$$
\lambda' - \lambda = \frac{h}{mc}\,(1 - \cos\theta),\qquad \frac{h}{mc} = 2.426\times10^{-12}\unit{m} .
$$

X rays of $71.0\unit{pm}$ deflected by $90^\circ$ come out with $73.4\unit{pm}$. Their photon energy falls from $17.46$ to $16.89\unit{keV}$, and the electron takes the $0.58\unit{keV}$ that are missing. The result assumes a free electron at rest, a good approximation when the energy transferred is large compared with the binding energy of the electron.

## Fixed target or colliding beams?

How much energy is available for new particles? Two protons ($mc^2 = 0.938\unit{GeV}$) that meet head-on with $6800\unit{GeV}$ each have total momentum zero, so $Mc^2 = 13\,600\unit{GeV}$. If one such proton hits another at rest,

$$
Mc^2 = \sqrt{2(mc^2)^2 + 2E\,mc^2} = \sqrt{2\times0.938^2 + 2\times6800\times0.938}\unit{GeV} = 113\unit{GeV}.
$$

The rest of the energy is tied up in the motion of the centre of momentum, which conservation of momentum does not allow to stop. With a fixed target the available energy grows only as $\sqrt E$, with colliding beams as $E$. That is why the machines of highest energy are colliders.

## Checks and limiting cases

- **Dimensions.** In $E^2 - (pc)^2$ both terms are energies squared.
- **Low speed.** Expanding to order $u^2$, conservation of energy becomes conservation of $\sum m$ plus, when masses do not change, conservation of $\sum\tfrac12mu^2$.
- **Head-on, equal masses.** For $\theta^* = 180^\circ$ the projectile stops and the target leaves with the original velocity, as in Newton's theory. Check: $V$ combined with $V$ gives $2V/(1 + V^2/c^2)$, which for $V = 0.5\,c$ is $0.8\,c$.
- **Forward photon.** $\theta = 0$ gives no change of wavelength.

## Common mistakes

- **Adding masses.** $M = \sum m_i$ is false whenever the particles move relative to one another.
- **Conserving kinetic energy in an inelastic collision,** or mass in any relativistic one. Conserve $E$ and $\vec p$.
- **Finding the CM velocity as $\sum m\vec u/\sum m$.** Use $c^2\vec p/E$.
- **Mixing conserved and invariant.** $E$ is conserved, but it differs from frame to frame. The mass of a single particle is invariant, but may not survive the collision. $M$ of the whole system is both.
- **Forgetting that the system must be isolated.** Outside forces must be negligible during the collision.

## Connections

The page puts [mass-energy equivalence](mass-energy-equivalence.md) and the four-momentum of [relativistic dynamics](relativistic-dynamics.md) to work, and it extends the Newtonian [centre-of-mass frame](../../mechanics/newtonian-dynamics/center-of-mass-frame.md). The next step is the *kinematics of reactions and decays*: the least energy needed to make given particles, and how the products share it. How often each angle occurs is the subject of [cross sections](../../particle-physics/overview/cross-sections.md).
