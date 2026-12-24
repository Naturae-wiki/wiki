---
id: particle-physics/overview/relativistic-kinematics
title: Relativistic kinematics
summary: Four-momentum, invariant mass and energy-momentum conservation in particle collisions and decays.
prerequisites: [particle-physics/overview/natural-units]
tags: [particle-physics, four-momentum, invariant-mass, threshold-energy, special-relativity]
aliases: [cinematica relativistica, massa invariante, quadrimpulso]
references:
  - title: Invariant mass
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Invariant_mass
    license: CC-BY-SA-4.0
    note: Checked the definition of invariant mass, its frame independence, and its use for two-particle systems and collider experiments.
  - title: Threshold energy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Threshold_energy
    license: CC-BY-SA-4.0
    note: Checked why a threshold exceeds the rest energy created, and the 5.63 GeV threshold for antiproton production on a proton at rest.
  - title: Bevatron
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bevatron
    license: CC-BY-SA-4.0
    note: Checked that the machine was built to produce antiprotons, with a beam energy of about 6.2 GeV, and the discovery in 1955.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Particle physicists rarely see the particles they are interested in. A Higgs boson or a neutral pion decays before it reaches any detector, and all that is recorded are the energies and directions of what it left behind. **Relativistic kinematics** is the set of rules that turns those records into knowledge. It rests on two facts: total energy and momentum are conserved, and one particular combination of them has the same value for every observer. That combination, the **invariant mass**, identifies an unseen particle from its decay products and tells how much energy a collision has available for making new ones.

## The idea in words

Rotate a stick and its shadows on the floor and on the wall change, but its length does not. Energy and momentum behave like those shadows. An observer moving past a particle assigns to it a different energy and a different momentum, yet a certain combination, energy squared minus momentum squared, comes out the same. For a single particle that number is its mass squared.

The rule applies just as well to a group of particles. Add up their energies, add up their momenta as vectors, form the same combination, and the result is again the same for everybody. If the group came from one parent, energy and momentum conservation say that the result is the parent's mass squared. Nature writes the parent's identity card on the debris.

## Precise statement

Throughout this page $\hbar=c=1$, so energies, momenta and masses are all in $\mathrm{eV}$ or its multiples; see [natural units](natural-units.md). A particle of mass $m$ moving with velocity $\vec v$ (in units of $c$) has

$$
E=\gamma m,\qquad\vec p=\gamma m\vec v,\qquad\gamma=\frac1{\sqrt{1-v^2}},
$$

so that $\vec v=\vec p/E$ and $\gamma=E/m$. The four numbers $p^\mu=(E,\vec p\,)$ form the **four-momentum**. The product of two four-momenta is

$$
p_1\cdot p_2=E_1E_2-\vec p_1\cdot\vec p_2 ,
$$

and for one particle

$$
p^2\equiv p\cdot p=E^2-|\vec p\,|^2=m^2 .
$$

A massless particle, such as the photon, has $E=|\vec p\,|$ and $v=1$. The kinetic energy is $T=E-m$.

For several particles the **invariant mass** $M$ is defined by

$$
M^2=\Big(\sum_iE_i\Big)^2-\Big|\sum_i\vec p_i\Big|^2 .
$$

In a collision this quantity is called $s$. Its square root $\sqrt s$ is the total energy in the **centre-of-mass frame**, the frame in which the total momentum is zero. In any reaction or decay of an isolated system the total four-momentum is the same before and after.

## Why the combination is invariant

Consider a second observer moving with velocity $\beta$ along $x$. The [postulates of special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md) lead to the Lorentz transformation, under which energy and momentum mix as time and position do:

$$
E'=\gamma_\beta(E-\beta p_x),\quad p_x'=\gamma_\beta(p_x-\beta E),\quad p_y'=p_y,\quad p_z'=p_z,
$$

with $\gamma_\beta=1/\sqrt{1-\beta^2}$. Then

$$
E'^2-p_x'^2=\gamma_\beta^2\left[E^2-2\beta Ep_x+\beta^2p_x^2-p_x^2+2\beta Ep_x-\beta^2E^2\right]=\gamma_\beta^2(1-\beta^2)(E^2-p_x^2)=E^2-p_x^2 .
$$

The mixed terms cancel and the other components are unchanged, so $E^2-|\vec p\,|^2$ is invariant. The transformation is linear, so the *sum* of several four-momenta transforms in the same way, and the invariant mass of a group is invariant too. The same holds for $p_1\cdot p_2$, because $2\,p_1\cdot p_2=(p_1+p_2)^2-m_1^2-m_2^2$ is a combination of invariants.

## Three standard results

**Two-body decay.** A particle of mass $M$ at rest decays into masses $m_1$ and $m_2$. Write $p_2=P-p_1$ with $P=(M,\vec 0)$ and square it: $m_2^2=M^2+m_1^2-2ME_1$. Hence

$$
E_1=\frac{M^2+m_1^2-m_2^2}{2M},\qquad
p^*=\frac{\sqrt{\left[M^2-(m_1+m_2)^2\right]\left[M^2-(m_1-m_2)^2\right]}}{2M},
$$

where $p^*$ is the common magnitude of the two opposite momenta, from $p^{*2}=E_1^2-m_1^2$. Each product has one definite energy.

**Energy available in a collision.** For a beam of energy $E$ and mass $m_1$ on a target of mass $m_2$ at rest, the total four-momentum is $(E+m_2,\vec p\,)$, so

$$
s=(E+m_2)^2-|\vec p\,|^2=m_1^2+m_2^2+2Em_2 .
$$

For two identical beams of energy $E$ meeting head-on the total momentum is zero and $\sqrt s=2E$. Once $E$ is much larger than the masses, the first grows only as the square root of the beam energy, while the second always grows in proportion to it, as the right panel of the figure shows.

**Threshold.** A reaction with products of masses $m_3,m_4,\dots$ is possible only if $\sqrt s\ge\sum m_f$, because in the centre-of-mass frame each product has at least its rest energy. With a target at rest the minimum kinetic energy of the projectile, $T=E-m_1$, is

$$
T_\text{th}=\frac{\left(\sum m_f\right)^2-(m_1+m_2)^2}{2m_2}.
$$

![Left: energy against momentum for the photon, pion, kaon and proton; each curve starts at the mass and approaches the photon line E = p at high momentum. Right: centre-of-mass energy of proton-proton collisions against beam energy, for two equal beams and for a proton target at rest, with the 6.8 TeV beams of the LHC marked](../../../figures/particle-physics/overview/mass-shell-and-collision-energy.svg)

## Worked examples

**Pion decay at rest,** $\pi^+\to\mu^+\nu_\mu$. With $m_\pi=139.57\unit{MeV}$, $m_\mu=105.66\unit{MeV}$ and a neutrino mass that can be neglected, $E_\mu=(139.57^2+105.66^2)/(2\times139.57)=109.78\unit{MeV}$, and $p^*=(139.57^2-105.66^2)/(2\times139.57)=29.79\unit{MeV}$. The muon's kinetic energy is $4.12\unit{MeV}$ and its speed is $p^*/E_\mu=0.271$. A single fixed energy for the muon shows that only one unseen particle was emitted with it.

**Recognizing a neutral pion.** Two photons of energies $E_1=3.00\unit{GeV}$ and $E_2=2.00\unit{GeV}$ are detected at an angle $\theta=3.16°$ to each other. For massless particles the definition reduces to

$$
M^2=2E_1E_2(1-\cos\theta),
$$

so $M=\sqrt{12\times1.52\times10^{-3}}\unit{GeV}=0.135\unit{GeV}$, the mass of the $\pi^0$, $134.98\unit{MeV}$. In an experiment one computes $M$ for every photon pair. Unrelated pairs give a smooth background, and pairs from pions pile up in a peak.

**Making antiprotons.** The reaction $pp\to ppp\bar p$ has four particles of mass $m_p=0.9383\unit{GeV}$ in the final state. For a proton at rest as target,

$$
T_\text{th}=\frac{(4m_p)^2-(2m_p)^2}{2m_p}=6m_p=5.63\unit{GeV},
$$

three times the rest energy created. The Bevatron at Berkeley, with protons of about $6.2\unit{GeV}$, was designed for this, and the antiproton was discovered there in 1955.

**Why colliders.** The two $6.8\unit{TeV}$ beams of the LHC give $\sqrt s=13.6\unit{TeV}$. The same beam on protons at rest would give $\sqrt{2\times6800\times0.938+2\times0.938^2}\unit{GeV}=113\unit{GeV}$. To reach $13.6\unit{TeV}$ that way would need a beam of $s/(2m_p)\approx9.9\times10^{4}\unit{TeV}$.

## Checks

- **Slow particles.** For $|\vec p\,|\ll m$, $E=\sqrt{m^2+p^2}\approx m+p^2/(2m)$: the rest energy plus the Newtonian [kinetic energy](../../mechanics/work-and-energy/kinetic-energy.md).
- **Units.** Restoring $c$ gives $E^2=p^2c^2+m^2c^4$, in which each term is an energy squared.
- **Two-body limits.** If $M=m_1+m_2$, then $p^*=0$ and the products are at rest. If $m_1=m_2=0$, then $E_1=p^*=M/2$, as for $\pi^0\to\gamma\gamma$, where each photon has $67.5\unit{MeV}$ in the pion's rest frame.
- **Collinear photons.** For $\theta=0$ the invariant mass vanishes: two photons moving together can be brought to arbitrarily low energy by a change of frame, so they have no rest frame.

## Common mistakes

- **Adding masses.** The invariant mass of a system is not the sum of the masses. Two massless photons can have $M=135\unit{MeV}$. In general $M\ge\sum m_i$, and for massive particles equality holds only if they are at rest relative to each other.
- **Adding magnitudes of momenta.** The momenta add as vectors. Opposite momenta cancel, which is what makes colliders efficient.
- **Letting the mass grow with speed.** In this subject $m$ always means the invariant mass. The energy grows with speed, the mass does not.
- **Confusing conserved and invariant.** The total energy is conserved in a given frame but differs between frames. The mass of one particle is invariant but the sum of the masses is not conserved. The total invariant mass $\sqrt s$ is both.
- **Forgetting invisible particles.** Neutrinos escape detection, and leaving them out gives a mass below that of the parent.
- **Demanding a sharp mass for short-lived particles.** An unstable particle has a spread of masses set by its decay width, so even a perfect detector sees a peak of finite width.

## Connections

The page uses the unit system of [natural units](natural-units.md) and the principles set out in the [postulates of special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md). Kinematics decides what is possible; how often it happens is measured by [cross sections](cross-sections.md) for collisions and by the rates discussed under *particle decays*. For two particles going into two, the invariants are organized into the *Mandelstam variables*, which carry the calculations of *phenomenological QED*. The low-energy version of the threshold formula appears in *nuclear reaction kinematics*.
