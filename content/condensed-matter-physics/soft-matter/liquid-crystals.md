---
id: condensed-matter-physics/soft-matter/liquid-crystals
title: "Liquid crystals"
summary: "Phases with orientational order but partial or no positional order, such as nematic and smectic states."
prerequisites: []
tags: [condensed-matter-physics, soft-matter, liquid-crystals, nematic, smectic, order-parameter]
aliases: [cristalli liquidi, fase nematica, mesofasi]
references:
  - title: "Liquid crystal"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Liquid_crystal"
    license: "CC-BY-SA-4.0"
    note: "Reinitzer's 1888 observation and temperatures, Lehmann; nematic, smectic A and C, cholesteric phases; order parameter range; lyotropic examples."
  - title: "4-Cyano-4'-pentylbiphenyl"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/4-Cyano-4%27-pentylbiphenyl"
    license: "CC-BY-SA-4.0"
    note: "5CB: nematic range 22.5 to 35.0 °C, refractive indices 1.71 and 1.53, first synthesis at Hull in 1972."
  - title: "Fréedericksz transition"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fr%C3%A9edericksz_transition"
    license: "CC-BY-SA-4.0"
    note: "Threshold reorientation in an applied field; first observation by Fréedericksz and Repiewa in 1927."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A crystal is ordered in two ways at once: its molecules sit on a lattice, and if they are not spherical they also point in definite directions. A liquid has neither kind of order. **Liquid crystals** are the phases in between, in which the second kind of order survives while the first is lost, wholly or in part. Long, rod-like molecules can flow past one another like those of a liquid and still keep their long axes, on average, parallel to a common direction. The material pours, yet it is optically and mechanically anisotropic, like a crystal. That combination, fluidity together with a direction that can be steered by walls and by weak electric fields, is what makes these phases useful in displays and interesting to physicists.

## The phases

The ordinary *phases of matter* (see [phases of matter](../../thermodynamics/thermodynamic-phase-transitions/phases-of-matter.md)) are classified by positional order. Liquid crystals add a second label: orientational order.

- **Isotropic liquid.** No positional and no orientational order. Every direction is equivalent.
- **Nematic.** The molecules point, on average, along a unit vector $\vec n$ called the **director**, but their centres are distributed at random as in a liquid. The states $\vec n$ and $-\vec n$ are physically identical, because a rod has no head or tail.
- **Smectic A.** The molecules are aligned and also stacked in layers. Inside each layer they move freely, like a two-dimensional liquid, and the director is along the layer normal. In **smectic C** the director is tilted away from the normal.
- **Cholesteric (chiral nematic).** Chiral molecules make the director rotate steadily about an axis perpendicular to it. The distance over which it turns by a full $360^\circ$ is the **pitch**; in some materials it is comparable to the wavelength of visible light, which gives them bright reflected colours.

Phases that appear on changing temperature are called **thermotropic**. **Lyotropic** phases form when molecules are dissolved in a solvent and their concentration changes; soap and detergent solutions, some clays and suspensions of the rod-shaped tobacco mosaic virus are examples, and the lipid bilayers of the page *Membranes* are close relatives.

The phenomenon was first noticed in 1888 by Friedrich Reinitzer, who found that cholesteryl benzoate melts at $145.5\,^\circ\mathrm{C}$ into a cloudy liquid that turns clear only at $178.5\,^\circ\mathrm{C}$. Otto Lehmann, to whom he wrote, examined the cloudy fluid under the microscope and reported what looked like crystallites floating in it. A modern example is the compound 5CB (4-cyano-4'-pentylbiphenyl), first made at the University of Hull in 1972, which is nematic between $22.5\,^\circ\mathrm{C}$ and $35.0\,^\circ\mathrm{C}$.

![Left: sketches of rod-like molecules in the isotropic liquid, with random directions; in the nematic phase, aligned along the director but at random positions; and in the smectic A phase, aligned and stacked in layers. Right: the order parameter S against temperature in Maier–Saupe theory, falling as the temperature rises and jumping from 0.43 to zero at the nematic–isotropic transition.](../../../figures/condensed-matter-physics/soft-matter/liquid-crystal-order.svg)

The figure shows the three main kinds of order on the left. On the right is the order parameter introduced below, as predicted by the mean-field theory of the next sections; the sudden drop at $T_\text{NI}$ is the signature of a first-order transition.

## The order parameter

How aligned is a nematic? Let $\theta$ be the angle between the long axis of one molecule and the director. The **nematic order parameter** is the average

$$
S = \langle P_2(\cos\theta)\rangle = \left\langle \tfrac{3}{2}\cos^2\theta - \tfrac{1}{2}\right\rangle ,
$$

where $P_2$ is the second Legendre polynomial and the average runs over all molecules. $S$ is a pure number. It is built from $\cos^2\theta$ rather than $\cos\theta$ because $\theta$ and $180^\circ-\theta$ describe the same rod; the average of $\cos\theta$ would vanish for any nematic.

Three values fix its meaning. Perfect alignment, $\theta=0$ for every molecule, gives $S=1$. In an isotropic liquid the directions are spread uniformly over the sphere, $\langle\cos^2\theta\rangle=1/3$, and $S=0$. Molecules all lying perpendicular to $\vec n$ would give $S=-1/2$. Real nematics have $S$ roughly between $0.3$ and $0.8$, decreasing as the temperature rises.

## Why the molecules align: mean-field theory

The Maier–Saupe theory treats each molecule as feeling the average effect of all the others. Anisotropic attractions favour parallel neighbours, so a molecule at angle $\theta$ has the potential energy

$$
V(\theta) = -u\,S\,P_2(\cos\theta),
$$

where $u>0$ (an energy, in joules) measures the strength of the interaction. The more ordered the surroundings, the deeper the well. In equilibrium at temperature $T$ each molecule's orientation follows the Boltzmann weight $e^{-V/k_BT}$, with $k_B$ Boltzmann's constant. Writing $x=\cos\theta$, uniformly distributed between 0 and 1 in the absence of a field, the order produced by this weight must equal the order that was assumed:

$$
S = \frac{\int_0^1 P_2(x)\,e^{uSP_2(x)/k_BT}\,\dd x}{\int_0^1 e^{uSP_2(x)/k_BT}\,\dd x}.
$$

$S=0$ always solves this self-consistency equation. Below a certain temperature a second, positive solution appears. To choose between them one compares free energies; the mean-field free energy per molecule, measured from the isotropic state, is

$$
f(S) = \tfrac{1}{2}uS^2 - k_BT\ln\int_0^1 e^{uSP_2(x)/k_BT}\,\dd x ,
$$

whose stationary points are exactly the solutions above (the first term corrects for counting each pair interaction twice). Solving numerically, the ordered solution becomes the stable one at

$$
k_BT_\text{NI} = 0.2202\,u, \qquad S(T_\text{NI}) = 0.429 .
$$

At $T_\text{NI}$ the order parameter drops discontinuously from $0.43$ to zero, and a latent heat is absorbed on heating: the nematic–isotropic transition is first order in the [Ehrenfest classification](../../thermodynamics/thermodynamic-phase-transitions/ehrenfest-classification.md). The reason is a symmetry argument. Expanding $f$ in powers of $S$ produces a term in $S^3$, which is allowed because $S$ and $-S$ are different states (rods aligned versus rods lying in a plane). A cubic term always makes the minimum jump rather than grow continuously from zero.

## Worked example: 5CB at room temperature

Take 5CB, with $T_\text{NI}=35.0\,^\circ\mathrm{C}=308.15\unit{K}$.

- **Interaction strength.** From $k_BT_\text{NI}=0.2202\,u$, $u=1.381\times10^{-23}\times308.15/0.2202=1.93\times10^{-20}\unit{J}$, about $0.12\unit{eV}$: a few times the thermal energy, as it must be for a transition near room temperature.
- **Order at $25\,^\circ\mathrm{C}$.** Here $k_BT/u=0.2202\times298.15/308.15=0.2131$, and solving the self-consistency equation gives $S=0.52$. At $30\,^\circ\mathrm{C}$ it gives $S=0.48$. Mean-field theory is only approximate for real materials, so these numbers show the trend rather than measured values.
- **Optical anisotropy.** Light polarised along $\vec n$ sees the refractive index $1.71$; light polarised across it sees $1.53$. A layer $5\unit{\mu m}$ thick therefore delays one polarisation relative to the other by $0.18\times5\unit{\mu m}=0.90\unit{\mu m}$, which for green light of wavelength $550\unit{nm}$ is $1.64$ wavelengths. Rotating the director changes this delay, and so changes the polarisation of the light leaving the layer.

## Elasticity and switching with a field

In a nematic the director may vary slowly from place to place, and bending it costs energy. The **Frank free energy** per unit volume is

$$
f_\text{el} = \tfrac{1}{2}K_1(\nabla\cdot\vec n)^2 + \tfrac{1}{2}K_2(\vec n\cdot\nabla\times\vec n)^2 + \tfrac{1}{2}K_3|\vec n\times(\nabla\times\vec n)|^2 ,
$$

with three elastic constants for **splay**, **twist** and **bend**, all in newtons. Their size can be estimated: an energy of order $k_BT_\text{NI}\approx4\times10^{-21}\unit{J}$ spread over a molecular length of about $1\unit{nm}$ gives $K\sim4\times10^{-12}\unit{N}$, a few piconewtons. Such small constants are why weak fields can reorient a nematic.

An electric field $\vec E$ adds the energy density $-\tfrac{1}{2}\varepsilon_0\Delta\varepsilon\,(\vec E\cdot\vec n)^2$, where $\varepsilon_0$ is the vacuum permittivity and $\Delta\varepsilon$ the difference between the relative permittivities along and across $\vec n$. For $\Delta\varepsilon>0$ the field tries to turn $\vec n$ parallel to itself.

**The Fréedericksz threshold.** Place the nematic between plates a distance $d$ apart that anchor $\vec n$ parallel to them, and apply $E$ perpendicular to the plates. Let $\theta(z)$ be the tilt of $\vec n$ out of the plane, with $\theta=0$ at both plates. For small tilt only the splay term matters, and the energy per unit plate area is

$$
F = \int_0^d \left[\tfrac{1}{2}K_1\Big(\frac{\dd\theta}{\dd z}\Big)^2 - \tfrac{1}{2}\varepsilon_0\Delta\varepsilon E^2\theta^2\right]\dd z .
$$

Try the gentlest deformation compatible with the walls, $\theta=\theta_m\sin(\pi z/d)$. Using $\int_0^d\cos^2(\pi z/d)\,\dd z=\int_0^d\sin^2(\pi z/d)\,\dd z=d/2$,

$$
F = \frac{\theta_m^2 d}{4}\left(\frac{K_1\pi^2}{d^2}-\varepsilon_0\Delta\varepsilon E^2\right).
$$

While the bracket is positive, any tilt raises the energy and the director stays flat. It becomes negative, and the tilt grows, above

$$
E_c = \frac{\pi}{d}\sqrt{\frac{K_1}{\varepsilon_0\Delta\varepsilon}}, \qquad V_c = E_c d = \pi\sqrt{\frac{K_1}{\varepsilon_0\Delta\varepsilon}} .
$$

This threshold reorientation was first observed by Fréedericksz and Repiewa in 1927. With illustrative values $K_1=6\times10^{-12}\unit{N}$ and $\Delta\varepsilon=10$, $V_c=\pi\sqrt{6\times10^{-12}/(8.85\times10^{-12}\times10)}=0.82\unit{V}$. Less than a volt reorganises the whole layer; such low switching voltages are one reason liquid crystal displays need so little power.

## Checks

- **Dimensions.** $K_1$ is in newtons and $\varepsilon_0$ in $\mathrm{F/m}$, so $K_1/\varepsilon_0$ is in $\mathrm{N\,m/F}=\mathrm{J/F}=\mathrm{V^2}$: $V_c$ is a voltage.
- **Thickness.** The threshold voltage does not depend on $d$: a thicker cell is easier to bend in the middle, but the same voltage spread over it gives a weaker field, and the two effects cancel.
- **Limits of $S$.** The self-consistency equation gives $S\to1$ as $T\to0$, where only the bottom of the well is occupied, and only $S=0$ at high temperature, as expected.

## Common mistakes

- **"Liquid crystals are solid crystals that flow."** Nematics have no lattice at all; their order is purely orientational.
- **Treating $\vec n$ as an arrow.** $\vec n$ and $-\vec n$ are the same state. This is why the order parameter is quadratic in $\cos\theta$ and why the transition is first order.
- **Confusing $S$ with the fraction of aligned molecules.** $S=0.5$ does not mean half the molecules are aligned; it describes a spread of angles about $\vec n$.
- **Expecting a continuous transition.** In bulk the nematic–isotropic transition is weakly first order; the smectic A–nematic transition can be continuous.

## Connections

The page uses the ideas of [free energy](../../thermodynamics/thermodynamic-potentials/helmholtz-free-energy.md) minimisation and the [Ehrenfest classification](../../thermodynamics/thermodynamic-phase-transitions/ehrenfest-classification.md) of phase transitions. Its Boltzmann-weighted average is the same calculation that gives the [equipartition of energy](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md). In soft matter, the elastic description of a director field reappears in the bending energy of fluid sheets on the page *Membranes*, which was in fact inspired by the analogy with nematics, while suspensions of rod-like particles, unlike the spheres treated under *Colloids*, form lyotropic nematics of their own.
