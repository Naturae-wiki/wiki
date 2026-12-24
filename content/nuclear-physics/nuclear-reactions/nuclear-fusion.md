---
id: nuclear-physics/nuclear-reactions/nuclear-fusion
title: Nuclear fusion
summary: Joining of light nuclei overcoming the Coulomb barrier, releasing energy and powering stars.
prerequisites:
  - nuclear-physics/nuclear-reactions/nuclear-reaction-kinematics
  - nuclear-physics/nuclear-properties/nuclear-binding-energy
tags: [nuclear-physics, fusion, coulomb-barrier, gamow-peak, stellar-energy]
aliases: [fusione nucleare, picco di Gamow]
references:
  - title: Nuclear fusion
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_fusion
    license: CC-BY-SA-4.0
    note: Checked the history, the D-T energies, the maximum of reactivity over temperature squared (1.24e-24 at 13.6 keV), the solar core power density and the NIF and JET results.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When two light nuclei join, the product is usually more tightly bound than the parts, and the difference in energy is released. This is **fusion**. It keeps the Sun and most other stars shining, and it is being studied as a source of energy on Earth. The energetics are simple. The difficulty is that nuclei are positively charged and repel each other, while the attractive nuclear force acts only at distances of a few femtometres. Fusion at the temperatures of stars is possible only because nuclei can tunnel through the repulsive barrier, and even so it is limited to a narrow range of energies.

## The idea in words

Picture a ball rolling up a hill with a deep well at the top. The hill is the electric repulsion, the well is the nuclear attraction. A ball that does not reach the top rolls back. In classical mechanics that would be the end of the story. In quantum mechanics a particle has a small probability of passing through the hill. This is called *tunnelling*, and its probability rises very steeply with energy.

In a hot gas the energies of the nuclei are spread out. Slow nuclei are numerous but almost never tunnel. Fast ones tunnel easily but are extremely rare. Most of the fusion is done by nuclei in between, with a few times the average energy.

## Precise statement

**Energy.** For nuclei that fuse without changing the numbers of protons and neutrons, the energy released is the gain in [binding energy](../nuclear-properties/nuclear-binding-energy.md). Important reactions, with $Q$ values from atomic masses, are

| Reaction | $Q$ (MeV) |
|---|---|
| $\mathrm{D}+\mathrm{T}\to{}^4\mathrm{He}+n$ | $17.59$ |
| $\mathrm{D}+\mathrm{D}\to\mathrm{T}+p$ | $4.03$ |
| $\mathrm{D}+\mathrm{D}\to{}^3\mathrm{He}+n$ | $3.27$ |
| $\mathrm{D}+{}^3\mathrm{He}\to{}^4\mathrm{He}+p$ | $18.35$ |
| $4\,{}^1\mathrm H\to{}^4\mathrm{He}$ (net result in the Sun) | $26.73$ |

Here D is deuterium, $^2\mathrm H$, and T is tritium, $^3\mathrm H$.

**Barrier.** For charges $Z_1e$ and $Z_2e$ with radii $1.2A^{1/3}\unit{fm}$, the electrostatic energy at contact is

$$
V_C=\frac{Z_1Z_2\,e^2}{4\pi\varepsilon_0(R_1+R_2)},\qquad \frac{e^2}{4\pi\varepsilon_0}=1.440\unit{MeV\,fm}.
$$

For D and T, $R_1+R_2=3.24\unit{fm}$ and $V_C=0.44\unit{MeV}$. The nuclear attraction reaches somewhat farther than this, which lowers the true barrier.

**Cross section.** At energies $E$ in the centre-of-mass frame well below the barrier, the fusion [cross section](../../particle-physics/overview/cross-sections.md) is written

$$
\sigma(E)=\frac{S(E)}{E}\,e^{-\sqrt{E_G/E}},\qquad E_G=2\mu c^2(\pi\alpha Z_1Z_2)^2 .
$$

$E_G$ is the **Gamow energy**, $\mu$ the reduced mass, $\alpha\approx1/137$ the fine-structure constant, and $S(E)$ the **astrophysical factor**, in units such as $\mathrm{keV\,b}$. The factor $1/E$ comes from the square of the de Broglie wavelength, which is proportional to it, the exponential is the tunnelling probability, and $S$ contains the nuclear physics. Away from resonances it varies slowly.

**Rate.** In a gas with number densities $n_1$ and $n_2$ of two different species the number of reactions per unit volume and time is $n_1n_2\langle\sigma v\rangle$, where $\langle\sigma v\rangle$, the **reactivity**, is the average of cross section times relative speed over the thermal distribution.

## Deriving the tunnelling factor

Quantum mechanics gives the probability of crossing a wide barrier $V(r)$ approximately as the exponential of an integral over the forbidden region (the WKB approximation):

$$
P\approx\exp\left[-\frac2\hbar\int_0^{b}\sqrt{2\mu\,(V(r)-E)}\,\dd r\right],\qquad V(r)=\frac{Z_1Z_2e^2}{4\pi\varepsilon_0r}.
$$

The outer limit $b$ is the classical turning point, where $V(b)=E$. The nuclear radius has been replaced by zero, which is justified when it is much smaller than $b$. Since $V(r)=Eb/r$, the integral is

$$
\sqrt{2\mu E}\int_0^b\sqrt{\frac br-1}\;\dd r=\sqrt{2\mu E}\;b\int_0^{\pi/2}2\sin^2\!\phi\,\dd\phi=\frac{\pi b}2\sqrt{2\mu E},
$$

using the substitution $r=b\cos^2\phi$. Insert $b=Z_1Z_2e^2/(4\pi\varepsilon_0E)$ and $e^2/(4\pi\varepsilon_0)=\alpha\hbar c$:

$$
P\approx\exp\left[-\pi\alpha Z_1Z_2\,c\,\sqrt{\frac{2\mu}{E}}\right]=e^{-\sqrt{E_G/E}} .
$$

For D and T, $E_G=1182\unit{keV}$. At $E=10\unit{keV}$ the exponent is $-10.9$ and $P\approx2\times10^{-5}$. For two protons $E_G=493\unit{keV}$.

## The Gamow peak

The thermal distribution of relative energies is proportional to $\sqrt E\,e^{-E/k_\text{B}T}$, where $k_\text{B}$ is the Boltzmann constant and $T$ the temperature. The relative speed is proportional to $\sqrt E$, and $\sigma$ contains $1/E$. These powers cancel in the average, so

$$
\langle\sigma v\rangle\propto\frac{1}{(k_\text{B}T)^{3/2}}\int_0^\infty S(E)\,\exp\left[-\frac{E}{k_\text{B}T}-\sqrt{\frac{E_G}{E}}\right]\dd E .
$$

The exponent is largest where its derivative vanishes, $-1/k_\text{B}T+\tfrac12\sqrt{E_G}\,E^{-3/2}=0$, which gives

$$
E_0=\left[\frac{E_G\,(k_\text{B}T)^2}{4}\right]^{1/3}.
$$

At this point $\sqrt{E_G/E_0}=2E_0/k_\text{B}T$, and the exponential has the value $e^{-3E_0/k_\text{B}T}$. Approximating the peak by a Gaussian with the same curvature gives the full width at $1/e$ of the maximum, $\Delta=4\sqrt{E_0k_\text{B}T/3}$.

**Protons in the Sun.** The centre of the Sun is at about $15$ million kelvin, so $k_\text{B}T=1.29\unit{keV}$. Then

$$
E_0=\left(\frac{493\times1.29^2}{4}\right)^{1/3}=5.9\unit{keV},\qquad \Delta=6.4\unit{keV}.
$$

The protons that fuse have about four and a half times the thermal energy $k_\text{B}T$, yet only one hundredth of the barrier height, $0.60\unit{MeV}$. At $E_0$ the tunnelling factor is $10^{-4}$; at $k_\text{B}T$ it would be $3\times10^{-9}$.

![Left: fusion cross sections against centre-of-mass energy on logarithmic axes; deuterium-tritium reaches 5 barns near 65 keV, far above deuterium-deuterium and deuterium-helium-3 at low energy. Right: for two protons at 15 million kelvin, the falling Boltzmann factor times the rising tunnelling factor gives a peak at 5.9 keV](../../../figures/nuclear-physics/nuclear-reactions/fusion-cross-sections-and-gamow-peak.svg)

**Sensitivity to temperature.** Including the prefactor and the width, the reactivity varies locally as $T^\nu$ with $\nu=E_0/k_\text{B}T-\tfrac23$. For two protons in the Sun $\nu=3.9$. For a proton and nitrogen-14, with $Z_1Z_2=7$, it is about $20$. This is why heavier nuclei burn only in hotter stars.

## Fusion in stars

In the Sun, four protons become one helium nucleus through a chain of reactions, releasing $26.73\unit{MeV}$, or $0.71\%$ of the rest energy of the hydrogen. The solar luminosity, $3.83\times10^{26}\unit{W}$, therefore requires about $6\times10^{11}\unit{kg}$ of hydrogen per second.

The first step, $p+p\to\mathrm D+e^++\nu_e$, turns a proton into a neutron. It needs the weak interaction, and this makes its $S$ factor smaller than those of the other reactions by many powers of ten. The Sun burns slowly for this reason as well as because of the barrier. Its core produces only about $276\unit{W/m^3}$. It shines because it is large, not because its fuel burns fiercely.

Arthur Eddington suggested around 1920 that hydrogen turning into helium could power the stars. George Gamow treated nuclear tunnelling in 1928, Robert Atkinson and Fritz Houtermans applied it to stars in 1929, and Hans Bethe set out the main reaction cycles in 1938 and 1939.

## Fusion on Earth

The D-T reaction is the easiest, because a resonance of the helium-5 system raises its cross section to $5\unit{b}$ near $65\unit{keV}$. The neutron leaves with about $14.1\unit{MeV}$ and the alpha particle with $3.5\unit{MeV}$.

A plasma can heat itself if the alpha particles, which are charged and can be trapped, replace the energy it loses. Take equal densities $n/2$ of D and T, and $n$ of electrons, all at temperature $T$. The heating per unit volume is $\tfrac14n^2\langle\sigma v\rangle E_\alpha$, with $E_\alpha=3.5\unit{MeV}$. The thermal energy per unit volume is $\tfrac32k_\text{B}T$ for each of $2n$ particles, that is $3nk_\text{B}T$, and it is lost in the **confinement time** $\tau_E$. Heating exceeds loss if

$$
n\,k_\text{B}T\,\tau_E>\frac{12\,(k_\text{B}T)^2}{\langle\sigma v\rangle E_\alpha}.
$$

The right side is smallest near $k_\text{B}T=13.6\unit{keV}$, about $160$ million kelvin, where $\langle\sigma v\rangle/(k_\text{B}T)^2=1.24\times10^{-24}\unit{m^3\,s^{-1}\,keV^{-2}}$. The product must then exceed about $2.8\times10^{21}\unit{keV\,s\,m^{-3}}$. Magnetic confinement seeks this with thin plasmas held for seconds, inertial confinement with very dense fuel held for a tiny fraction of a second. In December 2022 the National Ignition Facility obtained $3.15\unit{MJ}$ of fusion energy from $2.05\unit{MJ}$ of laser light delivered to the target; the electricity used by the lasers was far greater. In 2023 the JET tokamak produced $69\unit{MJ}$ in one pulse.

## Checks

- **Dimensions.** $E_G$ is a rest energy times a pure number. $E_0$ is the cube root of an energy cubed.
- **Neutral particles.** If $Z_1Z_2=0$, then $E_G=0$ and the exponential is $1$: neutrons meet no Coulomb barrier.
- **Numerical test.** Evaluating the integral at two nearby temperatures with constant $S$, near the solar value, gives a slope of $3.9$, in agreement with the formula for $\nu$.

## Common mistakes and limits

- **Requiring $k_\text{B}T\approx V_C$.** For D-T that would mean $5\times10^9\unit{K}$. Tunnelling and the fast tail of the distribution reduce it more than tenfold.
- **Taking $E_0$ for the mean energy** of the nuclei. It is the energy at which most reactions happen.
- **Assuming that all fusion releases energy.** Beyond the iron region the binding energy per nucleon falls, and fusing heavy nuclei generally costs energy.
- **Forgetting the limits of the formula.** $S(E)$ is not constant near a resonance, as in D-T. In dense stellar matter electrons partly screen the charges and raise the rates slightly.

## Connections

The $Q$ values and the sharing of energy follow [nuclear reaction kinematics](nuclear-reaction-kinematics.md). The same tunnelling factor, read backwards, governs *alpha decay*. The structure of a star, described under [stellar structure](../../astrophysics/stars/stellar-structure.md), adjusts itself to the fusion rate. Later pages follow the reactions in detail: *nucleosynthesis* and *pp chain and CNO cycle*. Terrestrial fusion relies on the [plasma state](../../plasma-physics/basic-concepts/plasma-state.md), and *nuclear fission* releases energy at the other end of the binding energy curve.
