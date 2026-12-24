---
id: condensed-matter-physics/semiconductors/two-dimensional-electron-gas
title: Two-dimensional electron gas
summary: Electrons free to move in a plane but confined in the perpendicular direction, as at semiconductor interfaces.
prerequisites:
  - condensed-matter-physics/semiconductors/quantum-wells
tags: [condensed-matter, semiconductors, two-dimensional-electron-gas, modulation-doping, mobility]
aliases: [gas di elettroni bidimensionale, 2DEG]
references:
  - title: Two-dimensional electron gas
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Two-dimensional_electron_gas
    license: CC-BY-SA-4.0
    note: Checked the definition, the triangular well at a heterojunction, silicon transistors, electrons on liquid helium, and the 1980 discovery of the quantum Hall effect.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A crystal can hold a layer of mobile electrons only about ten nanometres thick and millimetres wide. If all of them occupy the lowest [subband](quantum-wells.md), their motion across the layer is frozen, and they form a metal with two dimensions: a **two-dimensional electron gas**, often shortened to 2DEG. It can be made remarkably clean, and its density can be changed with a voltage. For these reasons it is the starting material for a large part of the physics of small conductors.

## The idea in words

To have mobile electrons in a semiconductor we need donors. But an ionized donor is a charge that deflects the electrons. In a uniformly doped crystal the two are mixed, and more electrons mean more obstacles.

A heterojunction can separate them. Put the donors only in the material with the larger gap, for example AlGaAs. Their electrons find lower states across the interface, in the pure GaAs, and move there. The donors stay behind. This is **modulation doping**, first demonstrated in 1978 by Raymond Dingle, Horst Störmer and colleagues. The positive charge left behind attracts the electrons and holds them against the interface, which the band offset prevents them from crossing. The electric force on one side and the offset on the other form a narrow well, roughly triangular.

In a silicon transistor the same thing happens with other means. A gate voltage pulls the electrons against a layer of oxide.

![Left: calculated conduction-band edge near a GaAs/AlGaAs interface with donors only in the AlGaAs, beyond a spacer of 37 nm. The electrons, shaded, fill the lowest level up to the Fermi energy, dashed; the second level, dotted, is empty. Right: the density of electrons falls as the spacer becomes thicker](../../../figures/condensed-matter-physics/semiconductors/modulation-doping.svg)

## Precise statement

Let $n$ be the number of electrons per unit *area*, in $\mathrm{m^{-2}}$, all in the lowest subband with bottom $E_1$ and mass $m$. At zero temperature they fill a disk in the plane of wave vectors, with radius $k_F$:

$$
k_F = \sqrt{2\pi n},\qquad E_F-E_1 = \frac{\hbar^2k_F^2}{2m} = \frac{\pi\hbar^2n}{m} .
$$

The Fermi energy $E_F$ is linear in the density because the density of states, $m/\pi\hbar^2$, is constant.

A layer has a **sheet conductivity** $\sigma$, the current per unit width divided by the field:

$$
\sigma = ne\mu_e = \frac{e^2}h\,k_F\ell,\qquad \mu_e = \frac{e\tau}m,\qquad \ell = \frac{\hbar k_F}m\,\tau .
$$

Here $\mu_e$ is the **mobility**, in $\mathrm{m^2/(V\,s)}$, $\tau$ the mean time between the collisions that reverse or deflect the motion, and $\ell$ the **mean free path**. The unit of $\sigma$ is $\mathrm{\Omega^{-1}}$. A square of the layer has the resistance $1/\sigma$ whatever its size.

## Derivation

**The disk.** The page on quantum wells counted $k^2/2\pi$ states per unit area within radius $k$, both spins included. Setting this equal to $n$ gives $k_F$.

**The conductivity.** In a field $\mathcal E$ the electrons acquire the drift speed $e\tau\mathcal E/m$ between collisions, so the current per unit width is $ne\cdot e\tau\mathcal E/m$. Replace $\tau$ by $m\ell/\hbar k_F$ and $n$ by $k_F^2/2\pi$:

$$
\sigma = \frac{ne^2\tau}m = \frac{k_F^2}{2\pi}\,\frac{e^2\ell}{\hbar k_F} = \frac{e^2}{h}\,k_F\ell .
$$

The number $k_F\ell$ is $2\pi$ times the free path measured in wavelengths. When it is large, the picture of particles moving between collisions is sound.

**How many electrons cross.** Let the donors, with density $N_d$ per unit volume, begin at a distance $d$ from the interface; the undoped part is the **spacer**. We assume that some electrons are also captured by residual acceptors in the GaAs, $n_a$ per unit area. A layer of ionized donors of thickness $w = (n+n_a)/N_d$ supplies both. By Gauss's law the field in the spacer is $e(n+n_a)/\varepsilon$, with $\varepsilon$ the permittivity of AlGaAs, and the electron energy changes by $e^2(n+n_a)d/\varepsilon$ across it. Across the ionized layer the field falls linearly to zero, and the change is $e^2(n+n_a)^2/2\varepsilon N_d$.

Transfer stops when an electron gains nothing by crossing: the Fermi level in the GaAs then coincides with the donor level, an energy $\delta$ below the band edge of the AlGaAs far away. Adding up the steps from the bottom of the well,

$$
\Delta E_c = E_F+\delta+\frac{e^2(n+n_a)^2}{2\varepsilon N_d}+\frac{e^2(n+n_a)\,d}\varepsilon ,
$$

where $\Delta E_c$ is the band offset and $E_F$ is measured from the GaAs band edge at the interface. A thicker spacer gives fewer electrons.

**The level $E_1$.** Near the interface the field in the GaAs is $e(n+n_a)/\varepsilon_\text{GaAs}$. Deeper in, the electrons themselves screen it, and $en_a/\varepsilon_\text{GaAs}$ remains. A first estimate uses the average $F = e(n/2+n_a)/\varepsilon_\text{GaAs}$ and an impenetrable wall at $z = 0$:

$$
-\frac{\hbar^2}{2m}\phi''+eFz\,\phi = E\,\phi,\qquad\phi(0) = 0 .
$$

With the length $\lambda = (\hbar^2/2meF)^{1/3}$ and $s = z/\lambda-E/(eF\lambda)$ this becomes $\phi'' = s\,\phi$, whose decaying solution is the Airy function $\mathrm{Ai}(s)$. It must vanish at $z = 0$. Its zeros are at $-2.338$, $-4.088$ and so on, so $E_1 = 2.338\,eF\lambda$ and $E_2 = 4.088\,eF\lambda$.

## Worked example

Take $n = 3.0\times10^{15}\unit{m^{-2}}$ in GaAs, $m = 0.067\,m_e$, relative permittivities $12.8$ for GaAs and $12.0$ for the AlGaAs, and $n_a = 0.5\times10^{15}\unit{m^{-2}}$.

- **Fermi disk:** $k_F = 1.37\times10^8\unit{m^{-1}}$. The Fermi wavelength is $2\pi/k_F = 46\unit{nm}$, about a hundred times that of a metal. The Fermi speed is $2.4\times10^5\unit{m/s}$.
- **Energies:** $E_F-E_1 = 10.7\unit{meV}$, which corresponds to $124\unit K$. The filled disk is well defined only far below this temperature.
- **Levels:** $F = 2.8\times10^6\unit{V/m}$ and $\lambda = 5.9\unit{nm}$, so $E_1\approx39\unit{meV}$ and $E_2\approx68\unit{meV}$. A numerical solution that includes the charge of the electrons and the finite offset gives $40$ and $57\unit{meV}$. The mean distance from the interface is $8.2\unit{nm}$. The second subband is $6\unit{meV}$ above the Fermi level, and empty at low temperature.
- **Spacer:** with $\Delta E_c = 261\unit{meV}$, shallow donors with $\delta = 6\unit{meV}$, $N_d = 10^{24}\unit{m^{-3}}$ and $E_F = 40+10.7 = 50.7\unit{meV}$, the term with $N_d$ is $9\unit{meV}$. The remaining $195\unit{meV}$ must drop in the spacer at $5.3\unit{meV}$ per nanometre: $d = 37\unit{nm}$.

**Transport.** With $\mu_e = 100\unit{m^2/(V\,s)}$, or $10^6\unit{cm^2/(V\,s)}$, the collision time is $38\unit{ps}$ and $\ell = 9.0\unit{\mu m}$. Then $k_F\ell = 1240$, and a square has a resistance of $21\unit\Omega$. The cleanest GaAs layers reported in 2020 reached $4400\unit{m^2/(V\,s)}$ at $n = 2.0\times10^{15}\unit{m^{-2}}$. The free path is then $0.32\unit{mm}$, larger than many whole devices.

## Why the spacer works

A donor at distance $d$ still acts on the electrons, but weakly. A component of its potential that varies in the plane as $e^{\mathrm i\vec q\cdot\vec\rho}$ must satisfy Laplace's equation in the space between, so it decays as $e^{-qd}$. An electron deflected by a large angle changes its wave vector by an amount comparable to $k_F$. For $q = k_F$ and $d = 37\unit{nm}$ the factor is $e^{-5.1} = 0.006$. Distant donors cause mostly small deflections, which cost little of the forward motion. The remaining obstacles are residual impurities near the electrons, the roughness of the interface and, as the temperature rises, vibrations of the lattice.

## Checks

**Dimensions.** $\hbar^2n/m$ has units $\mathrm{J^2\,s^2\,m^{-2}/kg} = \mathrm J$. $e^2/h$ has units $\mathrm{C^2/(J\,s)} = \mathrm{A/V}$.

**Low density.** For $n\to0$, $E_F\to E_1$, the bottom of the subband.

**No spacer, light doping.** For $d = 0$ and small $N_d$ the density grows as $\sqrt{N_d}$, like the charge of the depletion layer of a [p-n junction](pn-junction.md).

**Hall measurement.** A field $B$ perpendicular to the layer gives the Hall resistance $V_H/I = B/ne$, without any thickness. For our density it is $2.1\unit{k\Omega}$ at $1\unit T$. This is the usual way of measuring $n$.

## Common mistakes and limits

- **Thinking that the layer has no thickness.** The wave function extends over some ten nanometres. "Two-dimensional" means that only one state of the motion along $z$ is occupied.
- **Mixing units of density.** Here $n$ is per area. Tables often use $\mathrm{cm^{-2}}$: $10^{11}\unit{cm^{-2}} = 10^{15}\unit{m^{-2}}$.
- **Raising the density without limit.** Beyond $E_F = E_2$ the second subband fills, and electrons can scatter between the two.
- **Copying the formulas to other materials.** In silicon (100) layers two equivalent valleys are occupied, so $k_F = \sqrt{\pi n}$. In graphene the energy is not quadratic in $k$.
- **Neglecting interactions.** The circle that contains one electron on average has the radius $1/\sqrt{\pi n} = 10.3\unit{nm}$, and the Bohr radius in GaAs, $4\pi\varepsilon\hbar^2/me^2$, is $10.1\unit{nm}$. Kinetic and Coulomb energies are comparable, and at lower density the Coulomb energy dominates.

## Connections

The gas combines the subbands of [quantum wells](quantum-wells.md) with the offsets of [heterostructures](heterostructures.md), and is the planar version of the [free Fermi gas](../electrons-in-solids/free-fermi-gas.md). In a strong perpendicular field its energies collapse into *Landau levels*, and the Hall resistance becomes quantized: the *integer quantum Hall effect*, discovered by Klaus von Klitzing in 1980 in a silicon transistor. Metal gates on the surface can empty the gas beneath them and leave narrow channels, as in *Landauer transport*, or small islands, as in *quantum dots*. Electrons floating on liquid helium form a gas of the same type with far lower density.
