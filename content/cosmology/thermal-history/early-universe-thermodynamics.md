---
id: cosmology/thermal-history/early-universe-thermodynamics
title: Early universe thermodynamics
summary: Temperature evolution and equilibrium of species in the hot expanding universe, with relativistic degrees of freedom.
prerequisites: []
tags: [cosmology, thermal-history, radiation, entropy, degrees-of-freedom]
aliases: [termodinamica dell'universo primordiale, storia termica dell'universo]
references:
  - title: Chronology of the universe
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Chronology_of_the_universe
    license: CC-BY-SA-4.0
    note: Checked temperatures and times of the electroweak and quark-hadron transitions, neutrino decoupling near 1 MeV and 1 s, e+e- annihilation, and the 1.95 K neutrino background.
  - title: Cosmic microwave background
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cosmic_microwave_background
    license: CC-BY-SA-4.0
    note: Checked T = 2.72548 K today, about 411 photons per cubic centimetre, 0.260 eV per cubic centimetre, and T proportional to 1 + z.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Run the expansion of the universe backwards and everything gets denser and hotter. A second after the Big Bang the universe was a uniform plasma at ten billion kelvin; a millionth of a second after, quarks and gluons had not yet formed protons. Because the plasma was so dense, its particles collided far more often than the universe expanded, so it stayed close to **thermal equilibrium**, and ordinary thermodynamics describes it. Early universe thermodynamics is the bookkeeping of that plasma: how its temperature falls as space expands, which particles are present at each temperature, and when a species stops taking part. Its results, the expansion rate at a given temperature and the temperatures of relic backgrounds, are the starting point for *neutrino decoupling*, *Big Bang nucleosynthesis* and *recombination*.

## The idea in words

Picture the universe as a box that is slowly and uniformly stretched, as the [cosmological principle](../homogeneous-universe/cosmological-principle.md) allows. Light in the box is stretched with it: every wavelength grows in proportion to the scale factor $a$, so the temperature of a thermal photon gas falls as $1/a$. Doubling the size of the universe halves its temperature.

At a given temperature $T$, particles much lighter than $k_BT$ are created and destroyed freely in collisions and behave like radiation. Particles much heavier than $k_BT$ cannot be made, and annihilate away; their energy is handed to the lighter species that remain. The total energy of the plasma is therefore set by *how many* light species there are, counted by a single number $g_*$, the effective number of relativistic degrees of freedom. As the universe cools, species drop out one by one, and $g_*$ falls in steps, as the figure shows.

A species stays in equilibrium only while its reactions are faster than the expansion. When the reaction rate $\Gamma$ falls below the expansion rate $H$, it **decouples**: it keeps its distribution but stops exchanging energy with the rest.

## Precise statement

For relativistic species in equilibrium at temperature $T$, the energy density and entropy density are

$$
u = g_*\,\frac{\pi^2}{30}\,\frac{(k_BT)^4}{(\hbar c)^3},\qquad s = g_{*s}\,\frac{2\pi^2}{45}\,k_B\frac{(k_BT)^3}{(\hbar c)^3}
$$

in $\mathrm{J/m^3}$ and $\mathrm{J\,K^{-1}m^{-3}}$, with

$$
g_* = \sum_\text{bosons} g_i\left(\frac{T_i}{T}\right)^4 + \frac78\sum_\text{fermions} g_i\left(\frac{T_i}{T}\right)^4
$$

where $g_i$ counts the internal states (spin, colour, particle and antiparticle) of species $i$, $T_i$ is its temperature, and $g_{*s}$ is the same sum with cubes in place of fourth powers. For photons alone, $g_* = 2$ and $u$ is the blackbody energy density $a_\text{rad}T^4$, with $a_\text{rad} = 7.566\times10^{-16}\unit{J\,m^{-3}K^{-4}}$.

While radiation dominates, the Friedmann equation $H^2 = 8\pi G u/3c^2$ gives the expansion rate and the age:

$$
H = \sqrt{\frac{8\pi G u}{3c^2}},\qquad t = \frac{1}{2H}
$$

and in equilibrium the comoving entropy is conserved: $g_{*s}\,a^3T^3 = \text{constant}$.

## Where it comes from

**Counting degrees of freedom.** Each internal state of a massless boson contributes the blackbody energy density $\tfrac{\pi^2}{30}(k_BT)^4/(\hbar c)^3$, from integrating the Bose–Einstein occupation $1/(e^{E/k_BT} - 1)$ over momenta with $E = pc$. For a fermion the occupation is $1/(e^{E/k_BT} + 1)$; using $1/(e^x+1) = 1/(e^x-1) - 2/(e^{2x}-1)$, the fermion integral equals the boson one times $1 - 2\cdot2^{-4} = 7/8$. That is the origin of the factor $7/8$. A massive species with $mc^2 \gg k_BT$ is suppressed by $e^{-mc^2/k_BT}$ and drops out of the sum.

**Temperature and expansion.** In equilibrium the [entropy](../../thermodynamics/second-law/entropy.md) of a comoving volume does not change, because the expansion is slow compared with the reactions, so it is a reversible [adiabatic process](../../thermodynamics/first-law/adiabatic-process.md). The entropy in a comoving volume $a^3$ is $s\,a^3 \propto g_{*s}\,(aT)^3$, so $g_{*s}a^3T^3$ is constant. When $g_{*s}$ does not change, $T \propto 1/a$. When a species annihilates, $g_{*s}$ falls and $T$ falls *more slowly* than $1/a$ for a while: the annihilation energy heats the survivors.

**Expansion rate.** The Friedmann equation for a flat universe relates $H = \dot a/a$ to the mass density $u/c^2$. Since $u \propto T^4 \propto a^{-4}$, we have $\dot a/a \propto a^{-2}$, which integrates to $a \propto t^{1/2}$ and hence $H = 1/2t$.

![Effective number of relativistic degrees of freedom in the Standard Model against temperature, falling from 106.75 above the top-quark mass to 10.75 at 1 MeV and to 3.36 (energy) and 3.91 (entropy) today. The quark-hadron transition is drawn as a sharp step at 150 MeV, standing in for a smooth crossover](../../../figures/cosmology/thermal-history/relativistic-degrees-of-freedom.svg)

## Worked example: counting and timing

**Counting at high temperature.** Above about $200\unit{GeV}$ every Standard Model particle is relativistic. The bosons are the photon (2 states), 8 gluons with 2 polarisations (16), the $W^\pm$ and $Z$ with 3 polarisations each (9) and the Higgs (1): 28 in all. The fermions are 6 quarks with 3 colours, 2 spins, particle and antiparticle (72), 3 charged leptons (12) and 3 neutrinos with one helicity each plus antineutrinos (6): 90. So $g_* = 28 + \tfrac78\times90 = 106.75$.

**Counting at 1 MeV.** Only photons (2), electrons and positrons (4) and neutrinos (6) are left: $g_* = 2 + \tfrac78\times10 = 10.75$.

**The age at 1 MeV.** At $k_BT = 1\unit{MeV}$, which is $T = 1.16\times10^{10}\unit K$,

$$
u = 10.75\times\frac{\pi^2}{30}\times\frac{(1.602\times10^{-13}\unit J)^4}{(3.16\times10^{-26}\unit{J\,m})^3} = 7.4\times10^{25}\unit{J/m^3}
$$

a mass density $u/c^2 = 8.2\times10^8\unit{kg/m^3}$. Then $H = \sqrt{8\pi G u/3c^2} = 0.68\unit{s^{-1}}$ and $t = 1/2H = 0.74\unit s$: the universe was a little under a second old, in line with the usual statement that neutrinos decouple at about $1\unit{MeV}$ and $1\unit s$. The same calculation at $100\unit{GeV}$ with $g_* = 106.75$ gives $t = 2\times10^{-11}\unit s$, the time of the electroweak transition.

**Relic neutrinos.** Neutrinos decouple just before electrons and positrons annihilate. The annihilation transfers the entropy of the $e^\pm$ to the photons only: $g_{*s}$ of the photon–electron plasma falls from $2 + \tfrac78\times4 = 11/2$ to $2$. Entropy conservation then raises $aT_\gamma$ by $(11/4)^{1/3} = 1.401$, while $aT_\nu$ stays fixed. Today

$$
T_\nu = \left(\frac{4}{11}\right)^{1/3}T_\gamma = 0.714\times2.725\unit K = 1.95\unit K
$$

and the present values are $g_{*s} = 2 + \tfrac78\times6\times\tfrac4{11} = 3.91$ and $g_* = 2 + \tfrac78\times6\times(4/11)^{4/3} = 3.36$.

## Checks

- **Dimensions.** $(k_BT)^4/(\hbar c)^3$ has units $\mathrm{J^4/(J\,m)^3} = \mathrm{J/m^3}$, an energy density; $\sqrt{Gu/c^2}$ has units $\sqrt{\mathrm{m^3kg^{-1}s^{-2}\cdot kg\,m^{-3}}} = \mathrm{s^{-1}}$.
- **Today's photons.** With $g_* = 2$ and $T = 2.725\unit K$ the energy density is $0.26\unit{eV/cm^3}$, and the number density, $2\zeta(3)(k_BT/\hbar c)^3/\pi^2$, is $411\unit{cm^{-3}}$, both matching the measured cosmic microwave background.
- **Limit.** If no species ever annihilated, $g_{*s}$ would be constant and $T \propto 1/a$ exactly; the steps in $g_*$ are the only source of deviation.

## Common mistakes

- **Counting $g_*$ as the number of particle types.** It counts internal states, with fermions weighted by $7/8$ and decoupled species weighted by $(T_i/T)^4$.
- **Using $g_*$ where $g_{*s}$ belongs.** Energy density uses $g_*$, entropy and temperature–scale-factor relations use $g_{*s}$; they differ once neutrinos are colder than photons.
- **Assuming $T \propto 1/a$ through an annihilation.** During $e^\pm$ annihilation the photons are reheated, which is why the neutrino background is colder.
- **Thinking decoupling means the particles disappear.** A decoupled species keeps its number and its thermal spectrum, which simply redshifts. The neutrino background is still present today.
- **Treating the quark–hadron change as a sharp transition.** Lattice calculations find a smooth crossover around $150\unit{MeV}$; the step in the figure is a simplification.

## Connections

The page applies [entropy](../../thermodynamics/second-law/entropy.md) conservation, the [chemical potential](../../thermodynamics/open-and-chemical-systems/chemical-potential.md) (set to zero for freely created particles) and [chemical equilibrium](../../thermodynamics/open-and-chemical-systems/chemical-equilibrium.md) to the homogeneous universe of the [cosmological principle](../homogeneous-universe/cosmological-principle.md). The *Friedmann equations* supply the expansion rate. *Neutrino decoupling* uses the comparison of $\Gamma$ with $H$ at $1\unit{MeV}$; *Big Bang nucleosynthesis* uses the time–temperature relation worked out here; and *recombination*, at about $3000\unit K$, is the moment the photons themselves decouple and become the cosmic microwave background.
