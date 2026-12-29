---
id: stellar-astronomy/evolved-stars/supernova-remnants
title: Supernova remnants
summary: The expanding shells left by supernovae, their free-expansion, Sedov-Taylor and radiative phases, the hot X-ray gas and radio synchrotron emission they produce, and their role as accelerators of cosmic rays.
prerequisites: [stellar-astronomy/evolved-stars/core-collapse-supernovae, astrophysics/radiative-processes/astrophysical-synchrotron-emission]
tags: [stellar-astronomy, supernovae, shocks, interstellar-medium, cosmic-rays]
aliases: [resto di supernova, resti di supernova]
references:
  - title: "Supernova Observations (Astronomy 2e, The Death of Stars)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59934/index.cnxml
    license: CC-BY-4.0
    note: Checked ejecta speeds near 10,000 km/s, the historical supernovae of 1006, 1054, 1572 and 1604 and their remnants, and the galactic rate of one per 25 to 100 years.
  - title: "Cosmic Rays (Astronomy 2e, Between the Stars)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59912/index.cnxml
    license: CC-BY-4.0
    note: Checked that supernova shocks are the leading candidate source of galactic cosmic rays, with particles gaining energy by crossing the shock repeatedly.
  - title: "Magneto-hydrodynamic simulations of young supernova remnants and their energy-conversion phase"
    author: Petruk, Kuzyo, Orlando, Pohl, Brose
    url: https://arxiv.org/abs/2105.02938
    license: CC-BY-4.0
    note: Checked the double-shock structure with forward and reverse shocks and a contact discontinuity, and the sequence of free expansion, Sedov-Taylor and radiative stages.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

When a star explodes, several solar masses or less of gas leave at thousands of kilometres per second and run into the thin gas between the stars. The debris and the gas it sweeps up form a **supernova remnant**: a shell, often nearly round, bounded by a shock wave that keeps expanding for tens of thousands of years. Remnants are where the energy and the new elements of a supernova are handed over to the galaxy. They heat interstellar gas to tens of millions of kelvin, stir it, enrich it with heavy elements and, at their shocks, accelerate a small fraction of particles to nearly the speed of light. The useful picture is a piston and a snowplough: at first the ejecta push ahead freely, then the swept-up gas takes over, and finally the shell cools and coasts.

## What a remnant is made of

A young remnant has two shocks. The *forward shock* runs into the surrounding gas and heats it. As the swept-up gas piles up and pushes back, a *reverse shock* travels inward, in the frame of the ejecta, and heats the ejecta themselves. Between them lies a contact surface separating stellar material from interstellar material. Remnants are sorted by what fills them. *Shell-type* remnants, such as Tycho's and the remnant of SN 1006, are brightest at their rims. *Plerions*, of which the Crab Nebula from the supernova of 1054 is the prototype, are filled by a nebula of relativistic particles and magnetic field blown by a central [pulsar](../../astrophysics/compact-objects/pulsars.md). *Composite* remnants show both. In the standard picture a type Ia explosion leaves no compact object, so its remnant is shell-type; a core-collapse remnant may contain a neutron star.

Historical records let astronomers date some remnants exactly. Supernovae were recorded in 1006, 1054, 1181, 1572 (Tycho's) and 1604 (Kepler's), and remnants are found at the positions of those of 1006, 1054, 1572 and 1604. A supernova occurs in the Milky Way roughly once every 25 to 100 years, so many remnants of all ages are visible at any time.

## The three phases of expansion

**Free expansion.** At first the ejecta mass $M_\text{ej}$ far exceeds the mass swept up, so the ejecta coast at their initial speed $v_\text{ej}$ and the shock radius grows as $R = v_\text{ej}\,t$. This lasts until the swept-up mass equals the ejecta mass, at the radius

$$
R_1 = \left(\frac{3 M_\text{ej}}{4\pi\rho_0}\right)^{1/3},
$$

where $\rho_0$ is the density of the surrounding gas, in $\mathrm{kg/m^3}$.

**Sedov-Taylor phase.** Once much more mass has been swept up than was ejected, the initial mass and speed are forgotten. What matters is the explosion energy $E$, in joules, which stays nearly constant because the hot gas radiates little; the ambient density $\rho_0$; and the time $t$. The only length that can be built from them is found by dimensional analysis. $E/\rho_0$ has units of $\mathrm{m^5\,s^{-2}}$, so

$$
R(t) = \xi \left(\frac{E\,t^2}{\rho_0}\right)^{1/5},
$$

with $\xi$ a dimensionless number of order one fixed by the full similarity solution. The shock speed is $v_s = \dd R/\dd t = \tfrac{2}{5}R/t$, so the remnant decelerates as $v_s \propto t^{-3/5}$.

Behind a strong shock in a monatomic gas the [Rankine-Hugoniot relations](../../fluid-dynamics/compressible-flow/rankine-hugoniot-relations.md) give a density four times the upstream value and a temperature

$$
T_s = \frac{3}{16}\,\frac{\mu m_\text{H}\,v_s^2}{k_\text{B}},
$$

where $\mu$ is the mean mass per particle in units of the hydrogen mass $m_\text{H}$, about $0.6$ for ionised gas of cosmic composition. Units check: $\mathrm{kg\,(m/s)^2/(J/K)} = \mathrm{K}$.

**Radiative phase.** As $v_s$ falls, so does $T_s$, and ionised gas radiates efficiently once it cools to several hundred thousand kelvin, where ions with bound electrons are abundant. Energy is then no longer conserved. The post-shock gas collapses into a cold dense shell pushed by the hot interior, a *snowplough*, whose radius grows more slowly, roughly as $t^{2/7}$ while the interior pressure still pushes and as $t^{1/4}$ when the shell coasts on its momentum alone. Finally the shell slows to the random speeds of interstellar gas and merges with it.

![Shock radius of a model remnant against age on logarithmic axes: a dashed straight line for free expansion up to about 200 years, a solid line of slope two fifths for the Sedov-Taylor phase, and a dash-dotted flatter line of slope two sevenths once radiative cooling starts after about 38,000 years. The model uses the numbers of the worked example.](../../../figures/stellar-astronomy/evolved-stars/snr-phases.svg)

## A worked example

Take $E = 10^{44}\unit{J}$ and $M_\text{ej} = 1.4$ solar masses moving at $10^7\unit{m/s}$, the typical ejecta speed of $10\,000\unit{km/s}$; note that $\tfrac12 M_\text{ej}v_\text{ej}^2 = 1.4\times10^{44}\unit{J}$, consistent with $E$. The surrounding gas has one hydrogen atom per cubic centimetre, $n = 10^6\unit{m^{-3}}$, and with helium included $\rho_0 = 1.4\,n\,m_\text{H} = 2.3\times10^{-21}\unit{kg/m^3}$. Set $\xi = 1$.

```python
import numpy as np
E, n, mH, k = 1e44, 1e6, 1.67e-27, 1.38e-23      # J, m^-3, kg, J/K
rho = 1.4*n*mH                                   # kg/m^3, helium included
Mej, vej = 1.4*1.99e30, 1e7                      # kg, m/s
pc, yr = 3.086e16, 3.156e7
R1 = (3*Mej/(4*np.pi*rho))**(1/3)
print(f"sweep-up radius {R1/pc:.1f} pc, time {R1/vej/yr:.0f} yr")
t = 1000*yr
R = (E*t**2/rho)**0.2; v = 0.4*R/t
T = 3/16*0.6*mH*v**2/k
print(f"at 1000 yr: R = {R/pc:.1f} pc, v = {v/1e3:.0f} km/s, T = {T:.1e} K")
```

```output
sweep-up radius 2.1 pc, time 208 yr
at 1000 yr: R = 4.3 pc, v = 1694 km/s, T = 3.9e+07 K
```

By hand: $(E t^2/\rho_0)^{1/5}$ with $t = 3.16\times10^{10}\unit{s}$ is $(10^{44}\times 10^{21}/2.3\times10^{-21})^{1/5} = (4.3\times10^{85})^{1/5} \approx 1.3\times10^{17}\unit{m}$, or $4.3$ parsecs. The free-expansion phase ends after about two centuries, so a thousand-year-old remnant like that of SN 1006 is well into the Sedov-Taylor phase, with a shock at a few thousand kilometres per second and gas at some $4\times10^7\unit{K}$. Repeating the calculation for $T_s = 5\times10^5\unit{K}$ gives a shock speed near $190\unit{km/s}$, reached at an age of about $4\times10^4$ years and a radius near 20 parsecs: the onset of the radiative phase. These are model numbers; real remnants expand into uneven gas and differ from them by factors of a few.

## How remnants are observed

At $4\times10^7\unit{K}$, $k_\text{B}T \approx 3.4\unit{keV}$, so the shocked gas shines in X-rays by [thermal bremsstrahlung](../../astrophysics/radiative-processes/thermal-bremsstrahlung.md) and emission lines of highly ionised oxygen, silicon, sulfur and iron. The line strengths reveal the composition of the ejecta heated by the reverse shock, and so which kind of star exploded. In the radio, remnants shine by [synchrotron emission](../../astrophysics/radiative-processes/astrophysical-synchrotron-emission.md) from relativistic electrons in compressed, amplified magnetic fields; the spectrum is a power law, and the radio emission is linearly polarised. In the radiative phase the cooling shell shows up in optical emission lines of hydrogen, sulfur and oxygen, the delicate filaments of old remnants.

## Shocks as particle accelerators

A charged particle scattered back and forth across the shock by magnetic irregularities gains energy on every round trip, because the scattering centres on the two sides approach each other. This diffusive shock acceleration, described on the [cosmic rays](../../astrophysics/high-energy-astrophysics/cosmic-rays.md) page, produces a power law in momentum whose index depends only on the shock compression ratio $r$: the number of particles per unit energy goes as $E^{-p}$ with $p = (r+2)/(r-1)$. For a strong shock, $r = 4$ and $p = 2$. Synchrotron emission from electrons with index $p$ has a flux density $S_\nu \propto \nu^{-(p-1)/2}$, so the prediction is a radio spectral index of $0.5$, a value that can be tested against measured radio spectra. In young remnants with fast shocks the synchrotron spectrum extends into X-rays, which for fields of tens of microgauss requires electrons of order $10\unit{TeV}$, direct evidence that the shocks accelerate particles to very high energy.

## Checks and misconceptions

The Sedov-Taylor law passes a simple check: the kinetic and thermal energy of the swept-up mass, of order $\rho_0 R^3 v_s^2$, must stay constant. With $R \propto t^{2/5}$ and $v_s \propto t^{-3/5}$ this is $t^{6/5}\,t^{-6/5} = t^0$, as required. In the radiative phase, momentum $\rho_0 R^3 v_s$ is conserved instead, which gives $R^4 \propto t$ and the $t^{1/4}$ law.

A common misconception is that the glowing material in a remnant is mostly the exploded star. After the first centuries most of the mass is swept-up interstellar gas; the ejecta are a minority traced by their unusual composition. Nor is the hot X-ray gas a sign of ongoing nuclear burning: it is heated by the shocks alone. Another is that remnants all look like the Crab Nebula; most are shells with no pulsar wind nebula inside.

## Connections

This page follows the explosions described in [core-collapse supernovae](core-collapse-supernovae.md) and [type Ia supernovae](type-ia-supernovae.md), and the fading light treated in [supernova light curves](supernova-light-curves.md). The shock physics is that of [shock waves](../../fluid-dynamics/compressible-flow/shock-waves.md). Remnants feed the hot phase of the [interstellar medium](../../astrophysics/interstellar-medium-and-star-formation/interstellar-medium-phases.md), and their compressed shells can trigger [star formation](../../astrophysics/interstellar-medium-and-star-formation/star-formation.md).
