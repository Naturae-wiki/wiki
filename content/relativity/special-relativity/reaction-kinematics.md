---
id: relativity/special-relativity/reaction-kinematics
title: Kinematics of reactions and decays
summary: Threshold energies, invariant mass and energy-momentum balance in particle reactions and decays.
prerequisites: [relativity/special-relativity/relativistic-collisions]
tags: [relativity, special-relativity, threshold-energy, invariant-mass, particle-decays, q-value]
aliases: [cinematica delle reazioni e dei decadimenti, energia di soglia, massa invariante]
references:
  - title: "Raubold-Lynch construction of the phase space in hypertriton three-body mesonic decay"
    author: "Emile Meoto"
    url: "https://arxiv.org/abs/2608.15142"
    license: "CC-BY-4.0"
    note: "Section 1.1: invariant mass of a pair, two-body decay momentum, extra freedom in three-body decays, boost of decay products. Not thresholds."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A particle decays, or two particles meet and different ones come out. Before asking *how often* this happens, which requires a theory of the forces, we can ask what is *possible*. Is there enough energy? How fast can the products be? In which directions can they go? The answers follow from conservation of four-momentum alone, so they are the same for nuclear, electromagnetic and weak processes. They are also what an experiment uses in reverse: from the measured energies and directions of the products one reconstructs the mass of a particle that lived too briefly to be seen.

## The balance of energy and momentum

In a process $1+2+\dots\to a+b+\dots$ each free particle has four-momentum $P_i = (E_i/c, \vec p_i)$, with $P_i\cdot P_i = m_i^2c^2$ in the signature $(+,-,-,-)$. The sum is conserved, as on the page on [relativistic collisions](relativistic-collisions.md). The **invariant mass** $M$ of any group of particles is defined by

$$
M^2c^4 = \Big(\sum E_i\Big)^2-c^2\,\Big|\sum\vec p_i\Big|^2 .
$$

For the whole system it is the same in every inertial frame and the same before and after. The square of the total energy in the centre-of-momentum (CM) frame, $M^2c^4$, is often called $s$.

The **Q-value** is the rest energy that is released:

$$
Q = \Big(\sum_\text{before}m-\sum_\text{after}m\Big)c^2 .
$$

Conservation of energy makes it equal to the gain of total kinetic energy, in any inertial frame. A particle can decay spontaneously only if $Q>0$, since in its rest frame there is no kinetic energy to start with. Energies are in joules, or more practically in $\mathrm{MeV}$, momenta in $\mathrm{MeV}/c$ and masses in $\mathrm{MeV}/c^2$.

## Threshold energy

If $Q<0$ the kinetic energy of the beam must supply the difference. How much is needed? In the CM frame the total momentum of the products is zero, and

$$
Mc^2 = \sum_\text{after}\sqrt{m_j^2c^4+|\vec p_j|^2c^2}\ \ge\ \sum_\text{after}m_jc^2 .
$$

Equality holds when every product is at rest *in the CM frame*. So the reaction is possible only if $M\ge M_\text f$, where $M_\text f = \sum m_j$ is the sum of the final masses.

Let the beam particle have mass $m_1$ and kinetic energy $K$, and let the target of mass $m_2$ be at rest. The total energy is $K+m_1c^2+m_2c^2$, and the momentum satisfies $p^2c^2 = (K+m_1c^2)^2-m_1^2c^4$. Therefore

$$
M^2c^4 = (K+m_1c^2+m_2c^2)^2-(K+m_1c^2)^2+m_1^2c^4 = (m_1+m_2)^2c^4+2m_2c^2K .
$$

Set $M = M_\text f$ and solve for $K$. The **threshold kinetic energy** is

$$
K_\text{th} = \frac{M_\text f^2-(m_1+m_2)^2}{2m_2}\,c^2 = -Q\;\frac{m_1+m_2+M_\text f}{2m_2} ,
$$

where the second form uses $a^2-b^2 = (a-b)(a+b)$ and $Q = (m_1+m_2-M_\text f)c^2$. The factor multiplying $-Q$ is greater than one. The surplus stays in the motion of the products as a whole, which conservation of momentum imposes. When two particles collide head-on with opposite momenta, as in two equal beams, nothing is wasted, and a total kinetic energy $-Q$ is enough.

**Antiprotons.** In $p+p\to p+p+p+\bar p$ all masses equal $m_p$, with $m_pc^2 = 938.27\unit{MeV}$. Here $M_\text f = 4m_p$, so

$$
K_\text{th} = \frac{16-4}{2}\,m_pc^2 = 6m_pc^2 = 5.63\unit{GeV},
$$

three times the $1.88\unit{GeV}$ of new rest energy. The antiproton was discovered at Berkeley in 1955 with an accelerator built to exceed this energy. In a nucleus the target protons are already moving, and those that move towards the beam lower the threshold.

**A neutral pion.** For $p+p\to p+p+\pi^0$, with $m_\pi c^2 = 134.98\unit{MeV}$, the formula gives $K_\text{th} = 279.7\unit{MeV}$, a little more than twice the rest energy of the pion.

## Decay into two bodies

A particle of mass $M$ at rest decays into masses $m_1$ and $m_2$. Write $P = P_1+P_2$, isolate $P_2 = P-P_1$ and square:

$$
m_2^2c^2 = M^2c^2+m_1^2c^2-2P\cdot P_1 .
$$

At rest $P = (Mc,0)$, so $P\cdot P_1 = ME_1$. Hence

$$
E_1 = \frac{M^2+m_1^2-m_2^2}{2M}\,c^2,\qquad E_2 = \frac{M^2+m_2^2-m_1^2}{2M}\,c^2 .
$$

The momenta are opposite and have the same magnitude $p^*$. From $p^{*2}c^2 = E_1^2-m_1^2c^4$,

$$
p^* = \frac{c}{2M}\sqrt{\left[M^2-(m_1+m_2)^2\right]\left[M^2-(m_1-m_2)^2\right]} .
$$

There is no freedom left except the direction. **Two-body decays at rest give sharp energies.** With three products the energy can be shared in many ways, and each has a continuous spectrum. Its upper end is found by treating the other two as one body, whose invariant mass is at least $m_2+m_3$:

$$
E_{1,\text{max}} = \frac{M^2+m_1^2-(m_2+m_3)^2}{2M}\,c^2 .
$$

For the decay of the neutron, $n\to p+e^-+\bar\nu$, this gives electrons with kinetic energy from zero up to $0.782\unit{MeV}$, if the tiny mass of the neutrino is neglected. The continuous spectrum of beta decay was the clue that a third, unseen particle takes part.

**A charged pion** ($139.57\unit{MeV}$) decays into a muon ($105.66\unit{MeV}$) and a neutrino, here massless. Then

$$
p^*c = \frac{139.57^2-105.66^2}{2\times139.57}\unit{MeV} = 29.8\unit{MeV},\qquad E_\mu = \frac{139.57^2+105.66^2}{2\times139.57}\unit{MeV} = 109.8\unit{MeV}.
$$

The muon has kinetic energy $4.1\unit{MeV}$ and the neutrino takes $29.8\unit{MeV}$. The sum, $33.9\unit{MeV}$, is $Q$. The light product gets most of the energy.

## Decay in flight

Suppose now that the decaying particle moves along $x$ with speed $\beta c$, and $\gamma = 1/\sqrt{1-\beta^2}$. A product leaves at angle $\theta^*$ from $x$ in the rest frame, with energy $E^*$. A [Lorentz transformation](lorentz-transformations.md) of its four-momentum gives

$$
E = \gamma\,(E^*+\beta p^*c\cos\theta^*),\qquad p_x = \gamma\left(p^*\cos\theta^*+\frac{\beta E^*}{c}\right),\qquad p_y = p^*\sin\theta^* .
$$

As $\theta^*$ varies, the momentum describes an ellipse. The sharp energy spreads over the range $\gamma(E^*\pm\beta p^*c)$. If the parent is faster than the product is in the rest frame, $\beta c>v^* = p^*c^2/E^*$, then $p_x$ is always positive. The product goes forward, within a largest angle given by

$$
\sin\theta_\text{max} = \frac{p^*}{\gamma\beta\,mc} .
$$

To derive this, look for the values of $\theta$ at which the line $p_y = p_x\tan\theta$ touches the ellipse. Substituting, $\sin\theta^*-\gamma\tan\theta\cos\theta^* = \gamma\beta\tan\theta\,E^*/(p^*c)$. The left side is at most $\sqrt{1+\gamma^2\tan^2\theta}$. At the limit the two are equal. Squaring, and using $E^{*2} = p^{*2}c^2+m^2c^4$ and $\gamma^2(1-\beta^2) = 1$, one finds $1+\tan^2\theta = \gamma^2\beta^2\tan^2\theta\,m^2c^2/p^{*2}$, which is the formula above.

![Left: possible momenta of the muon (solid ellipse) and of the neutrino (dashed ellipse) from a pion moving to the right at half the speed of light. The arrows show one decay, with opposite transverse momenta. The dotted line is the largest muon angle, 29 degrees; the neutrino can go anywhere. Right: least beam energy needed to create particles of a given total rest energy in proton-proton collisions, for a target at rest (solid) and in total for two equal colliding beams (dashed)](../../../figures/relativity/special-relativity/decay-ellipse-and-threshold.svg)

## Finding a particle from its products

If all products of a decay are measured, their invariant mass is the mass of the parent, whatever its speed. For two products with angle $\theta$ between them,

$$
M^2c^4 = m_1^2c^4+m_2^2c^4+2\left(E_1E_2-p_1p_2c^2\cos\theta\right).
$$

**Example.** Two tracks start from one point, a proton of $2.00\unit{GeV}/c$ and a negative pion of $0.400\unit{GeV}/c$, at $17.4^\circ$. The energies are $2.2092$ and $0.4237\unit{GeV}$. The formula gives $Mc^2 = 1.116\unit{GeV}$, the rest energy of the $\Lambda$ particle. One pair proves little, since unrelated tracks also have *some* invariant mass. In many events, true decays pile up in a narrow peak above a smooth background.

**Two photons.** With $m_1 = m_2 = 0$ and $1-\cos\theta = 2\sin^2(\theta/2)$ one gets $Mc^2 = 2\sqrt{E_1E_2}\,\sin(\theta/2)$. For a given total energy $E$ the angle is smallest when $E_1 = E_2 = E/2$, so $\sin(\theta_\text{min}/2) = Mc^2/E$. A $5\unit{GeV}$ neutral pion gives photons at least $3.1^\circ$ apart.

## Checks and limiting cases

- **Dimensions.** The threshold is a ratio (mass)$^2$/mass times $c^2$, an energy.
- **Nuclear reactions.** If $|Q|$ is small compared with the rest energies, $M_\text f\approx m_1+m_2$ and $K_\text{th}\approx-Q\,(1+m_1/m_2)$, the usual Newtonian formula.
- **Heavy target.** For $m_2\to\infty$, $K_\text{th}\to-Q$: a very heavy body absorbs momentum at almost no cost in energy.
- **Decay limit.** For $M = m_1+m_2$, $p^* = 0$. For equal masses $E_1 = E_2 = Mc^2/2$.
- **One photon.** An isolated photon cannot turn into $e^+e^-$: its invariant mass is $0$, less than $2m_e$, at any energy. Another body, such as a nucleus nearby, must take part.

## Common mistakes

- **Taking $-Q$ as the threshold** for a target at rest. The recoil is missing.
- **Believing that at threshold the products are at rest in the laboratory.** They are at rest in the CM frame, and all move together in the laboratory.
- **Adding the masses of the products** to find the parent. The invariant mass includes their relative motion.
- **Concluding that what is allowed happens.** Charge and other conserved quantities must balance too, and near threshold the probability is usually small.

## Connections

The page extends [relativistic collisions](relativistic-collisions.md) and uses the rest energies of [mass-energy equivalence](mass-energy-equivalence.md). Rates belong to [cross sections](../../particle-physics/overview/cross-sections.md), and calculations are shorter in [natural units](../../particle-physics/overview/natural-units.md). *Nuclear reaction kinematics* applies the Q-value and the threshold to nuclei, and *beta decay* the end of the three-body spectrum.
