---
id: nuclear-physics/nuclear-reactions/nuclear-fission
title: Nuclear fission
summary: Splitting of a heavy nucleus into two fragments with release of energy and neutrons.
prerequisites:
  - nuclear-physics/nuclear-models/liquid-drop-model
  - nuclear-physics/nuclear-reactions/nuclear-reaction-kinematics
tags: [nuclear-physics, fission, liquid-drop, fissility, nuclear-energy]
aliases: [fissione nucleare]
references:
  - title: Nuclear fission
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_fission
    license: CC-BY-SA-4.0
    note: Checked the history (1938-1940), the energy balance for uranium-235, the mean of 2.5 neutrons, the barrier of about 6 MeV near A = 240 and the unequal fragment masses.
  - title: Delayed neutron
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Delayed_neutron
    license: CC-BY-SA-4.0
    note: Checked the delayed fraction 0.0065 for uranium-235, the half-lives of the precursor groups and the emission time of prompt neutrons.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A heavy nucleus can divide into two nuclei of medium size. The process is called **fission**, and it releases about $200\unit{MeV}$, tens of millions of times the energy of a chemical reaction between two atoms. It also releases a few neutrons, which can cause further fissions. Two questions organize the subject. Why does splitting release energy? And if it does, why do uranium nuclei not split at once? The liquid drop model answers both: the electric repulsion of the protons drives the nucleus apart, while the surface tension of nuclear matter holds it together and creates a barrier.

## The idea in words

Think of a charged drop of liquid. Surface tension prefers a sphere, the shape with the smallest area. The electric charges prefer to be far apart. Stretch the drop slightly: the surface energy grows and the electric energy falls. In uranium the surface wins at first, so a small deformation springs back. If the drop is stretched far enough, a neck forms, the two halves repel each other and the drop breaks. The energy needed to reach the point of no return is the **fission barrier**. Beyond it the motion runs downhill, and the energy recovered is much larger than the energy invested.

Otto Hahn and Fritz Strassmann found the chemical evidence, lighter elements in irradiated uranium, in December 1938. Lise Meitner and Otto Frisch explained it with the drop picture in January 1939, and Niels Bohr and John Wheeler worked out the theory in the same year.

## Precise statement

In **induced fission** a nucleus absorbs a particle, usually a neutron, and the excited compound system splits. For example,

$$
n+{}^{235}\mathrm U\to{}^{236}\mathrm U^*\to{}^{141}\mathrm{Ba}+{}^{92}\mathrm{Kr}+3n .
$$

This is one of very many possible divisions. **Spontaneous fission** occurs without any projectile, by quantum tunnelling through the barrier. It was discovered in uranium in 1940.

In the [liquid drop model](../nuclear-models/liquid-drop-model.md), a spherical nucleus with $Z$ protons and mass number $A$ has the surface and Coulomb energies

$$
E_s^0=a_sA^{2/3},\qquad E_C^0=a_c\frac{Z^2}{A^{1/3}},\qquad a_s=18.3\unit{MeV},\quad a_c=0.714\unit{MeV}.
$$

For heavy nuclei the difference between $Z^2$ and the more accurate $Z(Z-1)$ is about one per cent and is ignored here. The ratio that decides stability against deformation is the **fissility**, a pure number:

$$
x=\frac{E_C^0}{2E_s^0}=\frac{a_c}{2a_s}\,\frac{Z^2}{A}\approx\frac{Z^2/A}{51.3}.
$$

If $x<1$ the sphere is stable against small deformations and there is a barrier. If $x\ge1$ there is none, and the nucleus would fall apart immediately.

## Deriving the fissility condition

Deform the sphere of radius $R$ into an ellipsoid of revolution with semi-axes

$$
a=R(1+\varepsilon),\qquad b=\frac{R}{\sqrt{1+\varepsilon}} ,
$$

where $\varepsilon$ is a small number. The volume $\tfrac43\pi ab^2$ does not change, as required for an incompressible liquid. The volume, asymmetry and pairing terms of the [mass formula](../nuclear-properties/semi-empirical-mass-formula.md) then stay the same as well. Only two energies vary. Expanding the exact expressions for the area and the electrostatic energy of an ellipsoid to second order gives

$$
E_s=E_s^0\left(1+\tfrac25\varepsilon^2+\dots\right),\qquad E_C=E_C^0\left(1-\tfrac15\varepsilon^2+\dots\right).
$$

There is no linear term, because the sphere is an extremum of both: it has the smallest area and the largest Coulomb energy for a given volume. The total change is

$$
\Delta E=\frac{\varepsilon^2}{5}\left(2E_s^0-E_C^0\right)=\frac25\,\varepsilon^2E_s^0\,(1-x).
$$

It is positive for $x<1$, which proves the statement. The limit $x=1$ corresponds to

$$
\frac{Z^2}{A}=\frac{2a_s}{a_c}=\frac{2\times18.3}{0.714}=51.3 .
$$

For $^{236}\mathrm U$, $Z^2/A=92^2/236=35.9$ and $x=0.70$. For $^{208}\mathrm{Pb}$ it is $0.63$, and for $^{56}\mathrm{Fe}$ only $0.24$. No known nucleus reaches $1$, but the approach to it is one reason why very heavy nuclei are short-lived.

The left panel of the figure follows larger deformations, along one family of shapes that leads to two equal drops. For $x=1$ the energy falls from the start. For smaller $x$ it first rises to a maximum and then drops as the halves separate.

![Left: calculated surface plus Coulomb energy along shapes from a sphere through a neck to two drops; it falls at once for fissility 1 and passes over a barrier for 0.7 and 0.6. Right: excitation energy after slow-neutron capture, 6.55 MeV for uranium-235 and 4.81 MeV for uranium-238, against a barrier of about 6 MeV](../../../figures/nuclear-physics/nuclear-reactions/fission-deformation-energy.svg)

## Energy released

**From the drop.** Split $^{236}\mathrm U$ into two equal nuclei with $Z=46$ and $A=118$. The surface energy increases by $18.3\,(2\times118^{2/3}-236^{2/3})=182\unit{MeV}$. The Coulomb energy, with $Z(Z-1)$, decreases by $365\unit{MeV}$. The volume and asymmetry terms do not change, because $Z/A$ is the same. The balance, with a small pairing correction, is a release of $184\unit{MeV}$. Fission energy is electric energy, set free by the short-range nuclear force giving way.

**From measured masses.** For the reaction with barium and krypton above, the atomic masses give $Q=173.3\unit{MeV}$. The fragments are not the end of the story. Heavy nuclei need more neutrons per proton than medium ones, so the fragments are too rich in neutrons and undergo a series of beta decays, which release further energy.

**Average balance.** For uranium-235 the mean total is about $203\unit{MeV}$. The fragments carry about $169\unit{MeV}$ as kinetic energy, the prompt neutrons $4.8\unit{MeV}$ and the prompt gamma rays about $7\unit{MeV}$. The remaining $22\unit{MeV}$ or so appears later, in the beta decays. Part of that is carried away by antineutrinos and cannot be used.

**A check on the fragments.** If $169\unit{MeV}$ came entirely from the repulsion of two charges $56e$ and $36e$ starting at rest, their centres would be at the distance

$$
d=\frac{Z_1Z_2e^2}{4\pi\varepsilon_0\,T}=\frac{56\times36\times1.440\unit{MeV\,fm}}{169\unit{MeV}}=17.2\unit{fm}.
$$

Two touching spheres with radii $1.2A^{1/3}\unit{fm}$ would be only $11.7\unit{fm}$ apart. The fragments are therefore strongly elongated when the neck breaks, as the drop picture suggests.

**Per kilogram.** One kilogram of uranium-235 contains $2.56\times10^{24}$ nuclei. At $203\unit{MeV}$ each, complete fission releases $8.3\times10^{13}\unit{J}$. This is why a power station needs so little fuel by mass.

## Why uranium-235 and not uranium-238

Capture of a slow neutron leaves the new nucleus with an excitation equal to the neutron separation energy. From the masses,

$$
E^*({}^{236}\mathrm U)=6.55\unit{MeV},\qquad E^*({}^{239}\mathrm U)=4.81\unit{MeV}.
$$

The barriers near $A=240$ are about $6\unit{MeV}$. Uranium-235 plus a neutron of negligible kinetic energy is above the barrier. Uranium-238 is short by more than $1\unit{MeV}$, which the neutron must supply as kinetic energy. The difference comes mostly from pairing: the added neutron completes a pair in $^{236}\mathrm U$ but remains unpaired in $^{239}\mathrm U$.

A nucleus such as $^{235}\mathrm U$ that slow neutrons can split is called **fissile**. Its fission [cross section](../../particle-physics/overview/cross-sections.md) is large at low energy, several hundred barns for thermal neutrons, and falls to the order of one barn at $1\unit{MeV}$. The reason is the wavelength of the slow neutron, which makes the reach of the nucleus far larger than its radius. Reactors that slow their neutrons down exploit this.

## Neutrons and the chain reaction

A fission of uranium-235 by a slow neutron emits on average about $2.5$ neutrons, with a mean energy near $2\unit{MeV}$. If exactly one of them, on average, causes another fission, the reaction continues at a constant rate. Reactors are operated in this condition. The rest of the neutrons are absorbed without fission or escape.

Nearly all neutrons are *prompt*, emitted within about $10^{-14}\unit{s}$. About $0.65\%$ are *delayed*: they come from fragments that first undergo a beta decay, with half-lives between a fraction of a second and about a minute. This small group slows the response of a reactor enough to make its control practical.

## Checks

- **Dimensions.** $x$ is a ratio of energies. In the formula for $d$, $\mathrm{MeV\,fm/MeV}=\mathrm{fm}$.
- **No charge.** If $a_c\to0$, then $x\to0$: the drop is stable, and splitting costs surface energy.
- **Size of the barrier.** Along the shapes of the figure the maximum for $x=0.70$ is $0.025\,E_s^0$, or about $17\unit{MeV}$, since $E_s^0=699\unit{MeV}$. The observed barrier is about $6\unit{MeV}$. The barrier is a small difference between two large energies, so modest changes in the coefficients alter it greatly.

## Common mistakes and limits

- **Assuming equal fragments.** Slow-neutron fission of uranium usually gives unequal masses, about $90$ to $100$ and $130$ to $140$. The pure drop model favours symmetry; shell effects in the fragments explain the asymmetry.
- **Saying that the neutron supplies the energy by its impact.** A slow neutron brings almost no kinetic energy. Its binding provides the excitation.
- **Confusing the energy release with the barrier.** One is about $200\unit{MeV}$, the other about $6\unit{MeV}$.
- **Expecting precise barriers from the drop.** Shell corrections change both the height and the shape of real barriers.

## Connections

The energies rest on the [semi-empirical mass formula](../nuclear-properties/semi-empirical-mass-formula.md) and the [binding energy curve](../nuclear-properties/nuclear-binding-energy.md); $Q$ values follow [reaction kinematics](nuclear-reaction-kinematics.md). The excited $^{236}\mathrm U$ is an example of *compound nucleus reactions*. *Nuclear reactors* show how the chain reaction is sustained and controlled. *Nuclear fusion* releases energy from the other end of the binding energy curve, and spontaneous fission shares its tunnelling mechanism with *alpha decay*.
