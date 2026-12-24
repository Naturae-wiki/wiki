---
id: astrophysics/high-energy-astrophysics/astrophysical-neutrinos
title: Astrophysical neutrinos
summary: Neutrinos produced in the Sun, supernovae and distant sources, serving as probes of dense and energetic environments.
prerequisites: []
tags: [astrophysics, neutrinos, sun, supernovae, multi-messenger-astronomy]
aliases: [neutrini astrofisici, neutrini cosmici, astronomia neutrinica]
references:
  - title: Neutrino
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Neutrino
    license: CC-BY-SA-4.0
    note: Checked the solar flux of 6.5e10 per cm2 per s, the Homestake deficit, the SNO result, KATRIN's 0.45 eV limit, IceCube's 1 km3, TXS 0506+056 (2017) and the Galactic plane (2023).
  - title: SN 1987A
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/SN_1987A
    license: CC-BY-SA-4.0
    note: Checked the event counts of the three detectors, the duration below 13 s, the lead of two to three hours over the light, the distance of 51.4 kpc and the mass limit of 16 eV.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Light from the Sun tells us about its surface; the energy it carries left the centre tens of thousands of years ago and has been absorbed and re-emitted countless times since. Neutrinos made in the same centre reach us in eight minutes, untouched. They are particles with no electric charge and almost no mass, and they feel only the weak interaction and gravity, so ordinary matter hardly stops them. That is their value to astronomy and also their difficulty: a messenger that crosses a star without being noticed crosses a detector in the same way. This page follows neutrinos from three kinds of source, over an energy range from below $1\unit{MeV}$ to above $10^{15}\unit{eV}$.

## What makes a neutrino a good messenger

How far a particle travels before interacting is its mean free path $\lambda = 1/n\sigma$, where $n$ is the number of targets per unit volume ($\mathrm{m^{-3}}$) and $\sigma$ the [cross-section](../../particle-physics/overview/cross-sections.md) ($\mathrm{m^2}$). For neutrinos of about $1\unit{MeV}$, $\sigma$ is of order $10^{-48}\unit{m^2}$. At the centre of the Sun, with density $1.5\times10^5\unit{kg/m^3}$, there are $n = 9\times10^{31}$ nucleons per cubic metre, so $\lambda\sim10^{16}\unit m$. That is over a light-year of matter at that density, against a solar radius of $7\times10^8\unit m$.

Being neutral, neutrinos are not deflected by magnetic fields either, so they point back to their source, unlike the charged cosmic rays. And because light absorption does not affect them, they show places that no telescope can see.

Neutrinos come in three **flavours**, electron, muon and tau ($\nu_e$, $\nu_\mu$, $\nu_\tau$), named after the charged particle they produce when they interact. Each flavour is a mixture of three states with small, different masses. In flight these states fall out of step, so a neutrino born with one flavour can be detected as another: this is *neutrino oscillation*, and it affects every astrophysical signal.

## The Sun: counting neutrinos from the light

Fusion in the Sun turns four protons into a helium nucleus. Two protons must become neutrons, so conservation of charge and of lepton number requires two positrons and two electron neutrinos:

$$
4p + 2e^- \to {}^4\mathrm{He} + 2\nu_e + 26.7\unit{MeV}.
$$

The electrons on the left annihilate the positrons. On average the two neutrinos carry off about $0.6\unit{MeV}$, leaving $Q\approx26.1\unit{MeV} = 4.18\times10^{-12}\unit J$ of heat. The Sun is steady, so its luminosity $L = 3.83\times10^{26}\unit W$ fixes the number of reactions per second, $L/Q$, and each gives two neutrinos. At a distance $d = 1.496\times10^{11}\unit m$ the flux is

$$
\Phi = \frac{2L}{4\pi d^2Q} = 6.5\times10^{14}\unit{m^{-2}\,s^{-1}},
$$

or 65 billion through every square centimetre each second, by night too, since the Earth is transparent. Hardly any solar model was needed (only for the small energy the neutrinos carry off), just the energy balance.

The first experiment to look, at Homestake, found only about a third of the electron neutrinos that models predicted. For decades either the Sun or the neutrino was at fault. The Sudbury Neutrino Observatory, which could count all flavours as well as electron neutrinos alone, settled it: the total is right, but most of the energetic neutrinos arrive as $\nu_\mu$ or $\nu_\tau$. The Sun was understood correctly, and neutrinos have mass.

## Supernovae: a star's energy in ten seconds

When the core of a massive star collapses to a neutron star of mass $M$ and radius $R$, the gravitational energy released is about that of a uniform sphere,

$$
E\approx\frac{3GM^2}{5R}.
$$

For $M = 1.4M_\odot$ and $R = 12\unit{km}$ this is $2.6\times10^{46}\unit J$. Light cannot carry it out through the star; about 99 percent leaves as neutrinos.

It does not leave at once. The core has a density near $4\times10^{17}\unit{kg/m^3}$, and the cross-section grows as the square of the energy, about $9.5\times10^{-48}\,(E/\mathrm{MeV})^2\unit{m^2}$ on nucleons. At $30\unit{MeV}$ the mean free path is then about half a metre: here even neutrinos are trapped. They must diffuse. A random walk of steps $\lambda$ covers a distance $R$ after about $3R^2/\lambda^2$ steps, which takes

$$
t\sim\frac{3R^2}{\lambda c} = \frac{3\,(1.2\times10^4\unit m)^2}{0.5\unit m\times3\times10^8\unit{m/s}}\approx3\unit s.
$$

This rough estimate explains why the burst lasts for seconds rather than for the milliseconds of the collapse.

**SN 1987A.** On 23 February 1987 three detectors recorded about two dozen events within 13 seconds, two to three hours before the light of the explosion was seen. The light had to wait for the shock wave to reach the star's surface. Can we predict the number? Take $3\times10^{46}\unit J$ shared equally among six species (three flavours and their antiparticles), so $5\times10^{45}\unit J$ in electron antineutrinos, with a thermal spectrum of $k_BT = 3.2\unit{MeV}$ and mean energy $10.1\unit{MeV} = 1.62\times10^{-12}\unit J$. That is $3.1\times10^{57}$ particles, spread over a sphere of radius $d = 51.4\unit{kpc} = 1.59\times10^{21}\unit m$:

$$
\frac{3.1\times10^{57}}{4\pi d^2} = 9.8\times10^{13}\unit{m^{-2}}.
$$

The Japanese detector Kamiokande II watched $2140$ tonnes of water, containing $1.43\times10^{32}$ free protons, for the reaction $\bar\nu_e+p\to n+e^+$. Averaged over the spectrum its cross-section is $1.0\times10^{-45}\unit{m^2}$. The product of the three numbers is 14 events; it saw 11 or 12, depending on the analysis. A handful of flashes confirmed that a collapsing core releases the binding energy of a neutron star.

![Left: energies of the antineutrinos emitted by a supernova core with kT = 3.2 MeV (dashed) and of those that react in water (solid). Because the cross-section grows as energy squared, the detector sees mostly the energetic tail. Right: delay behind light after the journey from SN 1987A, for three neutrino masses. For 16 eV the slower neutrinos would lag by several seconds, comparable with the length of the burst (dotted)](../../../figures/astrophysics/high-energy-astrophysics/supernova-neutrino-burst.svg)

## Weighing neutrinos with a clock

A particle of mass $m$ and energy $E\gg mc^2$ has speed $v = c\sqrt{1-(mc^2/E)^2}\approx c\,[1-\tfrac12(mc^2/E)^2]$. Over a distance $d$ it falls behind light by

$$
\Delta t = \frac dv-\frac dc\approx\frac{d}{2c}\left(\frac{mc^2}{E}\right)^2 .
$$

For SN 1987A, $d/c = 5.29\times10^{12}\unit s$ (168 000 years). If $mc^2 = 16\unit{eV}$, a neutrino of $10\unit{MeV}$ is late by $6.8\unit s$, and one of $30\unit{MeV}$ by only $0.75\unit s$. The whole burst lasted less than 13 seconds, so the mass cannot be much larger; careful analysis gave a limit of $16\unit{eV}$. Laboratory experiments now do better: KATRIN's limit of $0.45\unit{eV}$ corresponds to a lag of $5\unit{ms}$ at $10\unit{MeV}$.

**Checks.** $\Delta t\to0$ as $m\to0$, and it scales with distance, which is why a supernova beats any laboratory flight path. The ratio $mc^2/E$ is dimensionless and $d/c$ is a time.

## High-energy neutrinos from cosmic accelerators

Protons accelerated in jets or shocks collide with gas or light and make pions. A charged pion decays in two steps,

$$
\pi^+\to\mu^++\nu_\mu,\qquad \mu^+\to e^++\nu_e+\bar\nu_\mu ,
$$

giving three neutrinos with about a quarter of the pion's energy each. The pion takes roughly a fifth of the proton's energy, so each neutrino has about $E_p/20$. A neutrino of $10^{15}\unit{eV}$ reveals a proton of $2\times10^{16}\unit{eV}$. Neutral pions decay to gamma rays, but electrons also make gamma rays without protons, so gamma rays alone are often ambiguous. High-energy neutrinos are the clearest sign that protons or heavier nuclei were accelerated.

**Flavours at the Earth.** The source emits $\nu_e:\nu_\mu:\nu_\tau = 1:2:0$, counting antineutrinos too. Over cosmic distances oscillations average out, leaving fixed probabilities $P_{\alpha\beta} = P_{\beta\alpha}$. Measured mixing treats $\nu_\mu$ and $\nu_\tau$ almost alike, so $P_{e\mu}\approx P_{e\tau}$, and since probabilities add to 1, $P_{e\mu} = (1-P_{ee})/2$. The electron flux is then $P_{ee}+2P_{\mu e} = 1$. The other two share the remaining $2$ equally by the same symmetry. The arriving mixture is close to $1:1:1$.

Fluxes at these energies are so small that a detector must be enormous. IceCube watches a cubic kilometre of Antarctic ice for the bluish Cherenkov light of charged particles made by neutrinos. In September 2017 it caught an energetic neutrino from the direction of the flaring *blazar* TXS 0506+056, and in 2023 it reported neutrinos from the plane of our own Galaxy.

## Common mistakes and limits

- **"Neutrinos never interact."** The probability is small, not zero, and grows with energy. In a collapsing core they are trapped, and at the highest energies the Earth itself becomes opaque.
- **"They outran light in 1987."** They left earlier. The light was delayed inside the star.
- **"The missing solar neutrinos were absorbed."** They changed flavour, and detectors sensitive to one flavour missed them.
- **Reading the detected spectrum as the emitted one.** The cross-section favours high energies, as the figure shows.
- **Taking the supernova estimate as precise.** The equal sharing among species and the single temperature are approximations, and a dozen events carry a statistical error of about 30 percent.

## Connections

The place of neutrinos among the elementary particles is described in [particles and interactions](../../particle-physics/overview/particles-and-interactions.md), and the counting of events rests on the [cross-section](../../particle-physics/overview/cross-sections.md). The solar centre used here comes from [stellar structure](../stars/stellar-structure.md). Related subjects are *nuclear fusion in stars*, *supernovae*, *neutrino oscillations*, and the relic neutrinos that left the hot early Universe at *neutrino decoupling*. With light and *gravitational waves*, neutrinos make up *multi-messenger astronomy*.
