---
id: nuclear-physics/nuclear-properties/nuclear-binding-energy
title: Nuclear binding energy
summary: Energy needed to separate a nucleus into its nucleons, with the binding energy per nucleon curve peaking near iron.
prerequisites: [nuclear-physics/nuclear-properties/nuclear-mass]
tags: [nuclear-physics, binding-energy, separation-energy, saturation, mass-defect]
aliases: [energia di legame nucleare, energia di legame per nucleone]
references:
  - title: Nuclear binding energy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_binding_energy
    license: CC-BY-SA-4.0
    note: Checked the ranking of nickel-62, iron-58 and iron-56, the lowest mass per nucleon of iron-56, the deuteron value, and the qualitative reasons for the rise and fall of the curve.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A nucleus holds together because its protons and neutrons have less energy bound than free. The **binding energy** measures how much less: it is the work needed to take the nucleus completely apart. Divided by the number of nucleons, it becomes the single most informative curve in nuclear physics. The curve rises steeply for light nuclei, is nearly flat over most of the chart, has a broad maximum near iron and nickel, and falls slowly towards uranium. From its shape one can read that the nuclear force has a short range, that electric repulsion limits the size of nuclei, and that energy can be released both by joining light nuclei and by splitting heavy ones.

## The idea in words

Picture pulling the nucleons out of a nucleus one after another until all of them are free and at rest, far from each other. Every step costs energy, because the nuclear force pulls back. The total cost is the binding energy $B$. Run the film backwards and the same energy comes out, mostly as gamma rays, when the nucleus is assembled.

A larger $B$ therefore means a *lower* total energy, not a larger store of fuel. Binding energy is a debt, not a deposit. A reaction releases energy when its products are more tightly bound than the nuclei it started from, because the system has moved further down.

## Precise statement

For a nucleus with $Z$ protons, $N$ neutrons and mass number $A=Z+N$, the [mass defect](nuclear-mass.md) gives

$$
B(Z,N)=\left[Z\,M(^1\mathrm H)+N\,m_n-M(Z,N)\right]c^2 ,
$$

where $M(Z,N)$ is the mass of the neutral atom in its ground state, $M(^1\mathrm H)=1.007825\unit{u}$ that of the hydrogen atom, $m_n=1.008665\unit{u}$ that of the neutron, and $c$ the speed of light. With masses in atomic mass units, $1\unit{u}\,c^2=931.494\unit{MeV}$. The binding energies of the electrons, less than $1\unit{MeV}$ in total even for uranium, are neglected. A bound nucleus has $B>0$.

The **binding energy per nucleon** is the average $B/A$. The **separation energy** is the cost of removing one particular nucleon. For a neutron,

$$
S_n(Z,N)=B(Z,N)-B(Z,N-1)=\left[M(Z,N-1)+m_n-M(Z,N)\right]c^2 ,
$$

and similarly for a proton. The average and the cost of the last nucleon can be very different, just as the average ionization energy of the electrons in an atom differs from that of the outermost one.

![Binding energy per nucleon against mass number, computed from measured atomic masses. Left: a steep rise with a peak at helium-4, a broad maximum near iron, and a slow fall to uranium. Right: the maximum enlarged, where nickel-62, iron-58 and iron-56, marked by squares, are the three highest nuclides](../../../figures/nuclear-physics/nuclear-properties/binding-energy-per-nucleon.svg)

## Why energy release is a difference of binding energies

Take any reaction in which the numbers of protons and of neutrons do not change. Solve the definition for the mass, $M c^2=\left[Z M(^1\mathrm H)+N m_n\right]c^2-B$, and write it for every nucleus. The energy released, $Q$, is the total rest energy before minus the total after. The bracket, summed over the nuclei, is the same on both sides because the same nucleons are present, so it cancels and

$$
Q=\sum_\text{after}B-\sum_\text{before}B .
$$

Free nucleons count with $B=0$. If the reaction changes a neutron into a proton, as in beta decay, the cancellation fails and one must go back to the masses.

## Why the curve has this shape

**A constant value: saturation.** Suppose every nucleon attracted every other one equally. There are $A(A-1)/2$ pairs, so $B$ would grow as $A^2$ and $B/A$ would grow in proportion to $A$. The data show nothing of the kind: from $A\approx20$ to $A\approx240$, $B/A$ stays between about $7.5$ and $8.8\unit{MeV}$. Each nucleon must interact only with a limited number of neighbours. This property is called *saturation*, and it agrees with the constant density found on the page on [nuclear size](nuclear-size.md). It gives a contribution $a_vA$ to $B$, with $a_v$ a constant energy.

**The rise: surface.** Nucleons at the surface have fewer neighbours and are less bound. The surface area is $4\pi R^2$ and the radius is $R=r_0A^{1/3}$ with $r_0\approx1.2\unit{fm}$, so the loss is $a_sA^{2/3}$, or $a_sA^{-1/3}$ per nucleon. It is most serious in small nuclei, where nearly every nucleon is at the surface.

**The fall: electric repulsion.** The Coulomb force is not short-ranged, so every pair of protons contributes. A uniformly charged sphere of charge $Ze$ has electrostatic energy

$$
E_C=\frac35\,\frac{Z^2e^2}{4\pi\varepsilon_0R},
$$

obtained by bringing in shells: a sphere of radius $r$ holds the charge $q=Ze\,r^3/R^3$, adding a shell costs $q\,\dd q/(4\pi\varepsilon_0r)$, and $\int_0^R 3r^4\,\dd r/R^6=3/(5R)$. With $e^2/(4\pi\varepsilon_0)=1.440\unit{MeV\,fm}$ this is $a_cZ^2A^{-1/3}$ with $a_c=0.6\times1.440/1.2=0.72\unit{MeV}$. Here $\varepsilon_0$ is the vacuum permittivity and $e$ the elementary charge.

**The maximum.** Set $Z\approx A/2$, a fair approximation for lighter nuclei. Then

$$
\frac BA\approx a_v-a_sA^{-1/3}-\frac{a_c}{4}A^{2/3}.
$$

The derivative with respect to $A$ is $\tfrac13a_sA^{-4/3}-\tfrac16a_cA^{-1/3}$. Multiplying by $A^{4/3}$ shows that it vanishes at

$$
A^*=\frac{2a_s}{a_c}.
$$

A least-squares fit to the masses of the naturally occurring nuclides with $A\ge20$, including the further terms introduced by the *semi-empirical mass formula*, gives $a_s\approx18\unit{MeV}$. Then $A^*\approx2\times18/0.72=50$. Two forces, one with a short and one with a long range, are enough to put the maximum close to iron.

## Worked examples

**Oxygen-16.** The atomic mass is $15.994915\unit{u}$. The mass defect is $8(1.007825)+8(1.008665)-15.994915=0.137005\unit{u}$, so $B=127.62\unit{MeV}$ and $B/A=7.98\unit{MeV}$.

**The last neutron.** From the masses of oxygen-15 ($15.003066\unit{u}$), oxygen-16 and oxygen-17 ($16.999132\unit{u}$), one finds $S_n(^{16}\mathrm O)=15.66\unit{MeV}$ but $S_n(^{17}\mathrm O)=4.14\unit{MeV}$. The average binding hardly differs between the two isotopes, yet the ninth neutron is held far more loosely than the eighth. Eight is a closed shell, a structure that the smooth terms above do not contain.

**Fission.** When uranium-235 absorbs a slow neutron and splits into barium-141, krypton-92 and three neutrons, the binding energies are $1783.87\unit{MeV}$ before and $1173.98+783.17=1957.14\unit{MeV}$ after. The energy released is $173.3\unit{MeV}$, about $0.73\unit{MeV}$ for each of the 236 nucleons. Radioactive decay of the fragments adds more later.

**Fusion.** Two deuterons have $B=2\times2.2246\unit{MeV}$ and helium-4 has $28.296\unit{MeV}$. Combining them would release $23.85\unit{MeV}$, or $5.96\unit{MeV}$ per nucleon, about eight times the fission figure. The curve is far steeper on the left than on the right.

## Checks

- **Dimensions.** $a_vA$, $a_sA^{2/3}$ and $a_cZ^2A^{-1/3}$ are all energies, since $A$ and $Z$ are pure numbers. The combination $e^2/(4\pi\varepsilon_0R)$ is $\mathrm{MeV\,fm/fm}=\mathrm{MeV}$.
- **Limiting case.** For a single nucleon the exact definition gives $B=0$. The smooth estimate, with the $a_v\approx15.8\unit{MeV}$ of the same fit, gives a negative value at $A=1$, a reminder that it describes nuclei large enough to have an interior.
- **Without electric charge.** If $a_c\to0$, then $A^*\to\infty$: $B/A$ would keep rising towards $a_v$, and there would be no fission energy.

## Common mistakes

- **Treating binding energy as energy stored in the nucleus.** Tightly bound nuclei are the ones with least to give. Uranium is a fuel because it is *less* bound per nucleon than its fragments.
- **Naming iron-56 as the most tightly bound nucleus.** Nickel-62 has the largest $B/A$, $8.7946\unit{MeV}$, against $8.7904\unit{MeV}$ for iron-56. Iron-56 has the smallest *mass per nucleon*, $930.412\,\mathrm{MeV}/c^2$ against $930.418\,\mathrm{MeV}/c^2$, because it contains a larger share of protons, which are lighter than neutrons.
- **Using $B/A$ as the cost of removing one nucleon.** That is the separation energy, and for oxygen-17 it is about half the average.
- **Concluding that every nucleus should turn into iron.** The curve says what is energetically allowed. Coulomb barriers and slow weak processes decide whether it happens in practice.
- **Comparing $B$ instead of $B/A$.** The total grows with size: uranium-238 has the larger $B$ but is less bound per nucleon than iron.

## Connections

This page builds on [nuclear mass](nuclear-mass.md), which explains how masses are measured, and uses the radius rule of [nuclear size](nuclear-size.md). The *semi-empirical mass formula* turns the volume, surface and Coulomb arguments into a quantitative fit and adds terms for neutron-proton asymmetry and for pairing. The *deuteron* page studies the most weakly bound stable nucleus, and the jumps in separation energy lead to *magic numbers*. The two ends of the curve are the subject of *nuclear fusion* and *nuclear fission*, and the energy differences also decide which heavy nuclei can undergo *alpha decay*.
