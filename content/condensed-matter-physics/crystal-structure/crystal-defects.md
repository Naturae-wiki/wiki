---
id: condensed-matter-physics/crystal-structure/crystal-defects
title: Crystal defects
summary: Departures from perfect periodicity such as vacancies, interstitials, dislocations and grain boundaries, and their effect on material properties.
prerequisites: [condensed-matter-physics/crystal-structure/crystal-lattices]
tags: [condensed-matter, defects, vacancies, dislocations, plasticity]
aliases: [difetti cristallini, difetti reticolari]
references:
  - title: Dislocation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Dislocation
    license: CC-BY-SA-4.0
    note: Checked the edge and screw geometry, glide and climb, the 1907 and 1934 history, the 1956 observation, and the theoretical and measured shear strengths.
  - title: Measurement of Equilibrium Concentrations of Vacancies in Copper
    author: NIST Materials Data Repository
    url: https://materialsdata.nist.gov/handle/11256/39
    license: CC0-1.0
    note: Source of the vacancy formation energy 1.17 eV, the assumed entropy 1.5 k and the two measured vacancy fractions of copper.
  - title: Grain boundary strengthening
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Grain_boundary_strengthening
    license: CC-BY-SA-4.0
    note: Checked the Hall-Petch relation, its two constants for copper, its range of validity and the failure below about 10 nm.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A perfect [crystal](crystal-lattices.md) repeats the same arrangement of atoms without end. No real crystal does. Some sites are empty, some atoms sit where they should not, whole rows end in the middle of the solid, and most pieces of metal consist of many small crystals pressed together. These departures from periodicity are **crystal defects**. They are rare when counted per atom, and still they control many of the properties people care about: how easily a metal bends, how fast atoms diffuse through a solid, and how a semiconductor conducts.

## The idea in words

Defects are sorted by the number of dimensions in which they extend.

- **Point defects** involve one site or a few. A **vacancy** is a site without its atom. An **interstitial** is an extra atom squeezed between the regular sites. A **substitutional impurity** is a foreign atom on a regular site.
- **Line defects**, or **dislocations**, are lines along which the arrangement of the atoms is disturbed. An **edge dislocation** is the edge of a half-plane of atoms that ends inside the crystal, as in the figure. Around a **screw dislocation** the atomic planes form a single spiral ramp.
- **Planar defects** are surfaces of mismatch: **grain boundaries** between crystals of different orientation, stacking faults, where the sequence of planes is wrong, and the external surface itself.

A useful picture for a dislocation is a ruck in a carpet. Dragging a whole carpet across the floor takes a large force. Pushing a small ruck from one side to the other takes little, and at the end the carpet has moved by one step. A metal deforms in the same manner, one line at a time.

![Left: atoms around an edge dislocation, whose line runs perpendicular to the page at the inverted T. The dashed Burgers circuit fails to close by the vector b. Right: equilibrium fraction of vacant sites in copper against 1000 K divided by T, with two measured values](../../../figures/condensed-matter-physics/crystal-structure/edge-dislocation-and-vacancies.svg)

## Vacancies exist in equilibrium

Creating a vacancy costs energy, because the bonds to the missing atom are lost. Yet at any temperature above absolute zero a crystal in equilibrium contains vacancies, because they can be placed in a huge number of ways and this raises the [entropy](../../thermodynamics/second-law/entropy.md).

Consider $N$ sites, of which $n$ are vacant. Let $\varepsilon_\text{v}$ be the energy needed to take one atom from the interior and put it on the surface, and let $s_\text{v}$ be the change of vibrational entropy that this causes in the neighbouring atoms. The vacancies can be arranged in $W=\frac{N!}{n!\,(N-n)!}$ ways, which contributes an entropy $k_\text{B}\ln W$, with $k_\text{B}$ the Boltzmann constant. The change of the [Helmholtz free energy](../../thermodynamics/thermodynamic-potentials/helmholtz-free-energy.md) is

$$
\Delta F(n) = n\,(\varepsilon_\text{v}-Ts_\text{v}) - k_\text{B}T\ln W .
$$

For large numbers, Stirling's formula $\ln x!\approx x\ln x-x$ gives $\ln W\approx N\ln N-n\ln n-(N-n)\ln(N-n)$, and hence $\frac{\dd \ln W}{\dd n} = -\ln n+\ln(N-n)$. In equilibrium $\Delta F$ is minimal, so its derivative vanishes:

$$
\varepsilon_\text{v}-Ts_\text{v} - k_\text{B}T\ln\frac{N-n}{n} = 0
\quad\Rightarrow\quad
\frac{n}{N-n} = e^{s_\text{v}/k_\text{B}}\,e^{-\varepsilon_\text{v}/k_\text{B}T}.
$$

Since $n\ll N$, the left side is the vacant fraction $n/N$. The derivation assumes that vacancies are few enough not to interact. At constant pressure $\varepsilon_\text{v}$ is replaced by the formation enthalpy, which is nearly the same number in a solid at ordinary pressure.

**Example: copper.** Measurements near the melting point ($1358\unit{K}$) gave $\varepsilon_\text{v}=1.17\pm0.11\unit{eV}$, with an assumed $s_\text{v}=1.5\,k_\text{B}$. At $1348\unit{K}$, where $k_\text{B}T=0.1162\unit{eV}$,

$$
\frac nN = e^{1.5}\,e^{-1.17/0.1162} = 4.48\times4.23\times10^{-5} = 1.9\times10^{-4},
$$

the measured value: about one site in five thousand is empty. At $1000\unit{K}$ the formula gives $5.7\times10^{-6}$, and at $300\unit{K}$ only $10^{-19}$. The uncertainty of $0.11\unit{eV}$ matters more as $T$ falls: at $300\unit{K}$ it changes the result by a factor of about 70 either way, so the last figure is only a rough indication. It is also hard to reach in practice: vacancies are removed mainly by migrating to surfaces, grain boundaries and dislocations, which takes longer as the metal cools, so a quickly cooled sample keeps many more than the equilibrium number.

## Dislocations and the Burgers vector

To characterize a dislocation, walk around it from atom to atom along a closed loop that would close in a perfect crystal: in the figure, 6 steps right, 5 down, 6 left and 5 up. Around the defect the walk does not close. The vector $\vec b$ that joins its end to its start is the **Burgers vector**. It does not depend on the loop chosen, provided the loop encloses the same line and passes through good crystal, and it is a lattice vector. (The overall sign is a convention.) In an edge dislocation $\vec b$ is perpendicular to the line, and in a screw dislocation it is parallel to it. A general dislocation line is curved and has mixed character, but the same $\vec b$ all along. For this reason a dislocation cannot simply end inside a perfect region: it must close on itself, meet other dislocations or reach a surface.

### Why crystals are weaker than they should be

How large a shear stress $\tau$ (force per area, in $\unit{Pa}$) is needed to slide one whole atomic plane over the next? Let $d$ be the distance between the planes and $b$ the repeat distance along the slip direction. After a displacement $x$, the stress must be periodic with period $b$; the simplest choice is

$$
\tau(x) = \tau_\text{max}\sin\frac{2\pi x}{b}.
$$

For small $x$ the shear strain is $x/d$, and Hooke's law gives $\tau=Gx/d$, with $G$ the shear modulus. Comparing with $\tau\approx\tau_\text{max}\,2\pi x/b$,

$$
\tau_\text{max} = \frac{G}{2\pi}\frac bd .
$$

For copper, a face-centred cubic metal with lattice constant $a=0.3615\unit{nm}$ and $G\approx48\unit{GPa}$, the close-packed planes are $d=a/\sqrt3=0.209\unit{nm}$ apart and $b=a/\sqrt2=0.256\unit{nm}$. The result is $\tau_\text{max}\approx9\unit{GPa}$. More realistic force laws lower this by a few times, but measured strengths of pure single crystals lie between about $0.5$ and $10\unit{MPa}$, a thousand times less or lower still.

In 1934 Taylor, Orowan and Polanyi independently explained the gap: the planes do not slide rigidly. A dislocation moves through the crystal, and only the atoms near its line shift at any moment. When the line has crossed the whole crystal, the two halves are displaced by exactly $b$. Dislocations were seen moving in the electron microscope in 1956.

### Obstacles make metals strong

Dislocations are not free to appear by heat alone. The elastic energy per unit length is of order $Gb^2/2$, up to a logarithm of the crystal size. For copper this is $1.6\times10^{-9}\unit{J/m}$, about $2.5\unit{eV}$ for each length $b$ of line. A line thousands of atoms long costs thousands of electronvolts, so dislocations come from growth and deformation and are never in thermal equilibrium, unlike vacancies.

If metals yield because dislocations move, whatever blocks dislocations makes metals harder. An applied stress $\tau$ pushes the line with a force $\tau b$ per unit length. A line of tension about $Gb^2/2$, pinned at two points a distance $L$ apart, can be bent at most into a semicircle of radius $L/2$. Balancing the force on this arc, $\tau bL$, with the pull of the two ends, $2\times Gb^2/2$, gives

$$
\tau \approx \frac{Gb}{L}.
$$

For copper with obstacles every $1\unit{\mu m}$ this is about $12\unit{MPa}$. Closer obstacles mean a stronger metal. They can be impurities, small precipitates or other dislocations; the last case is why bending a wire back and forth hardens it.

Grain boundaries are obstacles too. For many metals the yield stress grows as the average grain diameter $D$ shrinks, according to the empirical **Hall-Petch relation** $\sigma_\text{y}=\sigma_0+k_\text{y}D^{-1/2}$. For copper, $\sigma_0=25\unit{MPa}$ and $k_\text{y}=0.12\unit{MPa\,m^{1/2}}$. Reducing $D$ from $100\unit{\mu m}$ to $1\unit{\mu m}$ raises $\sigma_\text{y}$ from $37$ to $145\unit{MPa}$. The trend fails for grains below roughly $10\unit{nm}$, where grains begin to slide over one another.

## Checks

**Limits.** As $T\to0$ the vacant fraction goes to zero: a crystal in perfect equilibrium would have no vacancies. On a plot of $\ln(n/N)$ against $1/T$ the formula is a straight line of slope $-\varepsilon_\text{v}/k_\text{B}$, as in the figure, and this is how $\varepsilon_\text{v}$ is measured.

**Dimensions.** $Gb/L$ is a pressure, because $b/L$ is a pure number. $Gb^2$ has units $\mathrm{N\,m^{-2}\,m^2=N=J/m}$, an energy per length, which is also a tension.

## Common mistakes

- **Regarding every defect as a flaw of preparation.** Vacancies are required by thermodynamics. Dislocations and grain boundaries are not, and careful growth can nearly eliminate them.
- **Identifying the dislocation with the extra half-plane.** The defect is the *line* where the half-plane ends. Far from it, the crystal is only slightly strained.
- **Thinking that dislocations always weaken a metal.** A few mobile ones make it soft; a dense tangle makes it hard.
- **Forgetting the entropy factor.** Leaving out $e^{s_\text{v}/k_\text{B}}$ would underestimate the vacancies in copper by a factor of 4.5.
- **Confusing glide and climb.** Glide, in the plane that contains the line and $\vec b$, moves no atoms over long distances. Climb, out of that plane, needs vacancies to arrive or leave and is therefore important only at high temperature.

## Connections

Defects are defined against the ideal lattice of [crystal lattices](crystal-lattices.md), and the vacancy calculation is an application of the [Helmholtz free energy](../../thermodynamics/thermodynamic-potentials/helmholtz-free-energy.md). Elsewhere in condensed matter, defects scatter lattice waves and so limit the *lattice thermal conductivity*, scatter electrons and add to the resistance of metals, and, when impurities are introduced on purpose, produce the *doping* on which semiconductor devices rest.
