---
id: extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/agn-feedback
title: AGN feedback
summary: How energy from accreting black holes heats and expels gas, quenching star formation in massive galaxies.
prerequisites: [extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/m-sigma-relation, extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/radio-galaxies]
tags: [extragalactic-astronomy, active-galaxies, black-holes, galaxy-evolution]
aliases: [feedback da AGN, retroazione dei nuclei galattici attivi]
references:
  - title: "Feedback from Active Galactic Nuclei in Galaxy Groups"
    author: D. Eckert, M. Gaspari, F. Gastaldello, A. M. C. Le Brun, E. O'Sullivan
    url: https://arxiv.org/abs/2106.13259
    license: CC-BY-4.0
    note: Checked cavity enthalpy, age estimates, Table A1 (data of the figure and of HCG 62), the fit of cavity power against cooling, shocks, and energy against binding energy.
  - title: "Observational Tests of Active Galactic Nuclei Feedback: An Overview of Approaches and Interpretation"
    author: C. M. Harrison, C. Ramos Almeida
    url: https://arxiv.org/abs/2404.08050
    license: CC-BY-4.0
    note: Checked modes and their limits, time scales, coupling efficiencies, outflow measurements, and which galaxies host active nuclei.
  - title: "Recent Progress in Modeling the Macro- and Micro-Physics of Radio Jet Feedback in Galaxy Clusters"
    author: M. A. Bourne, H.-Y. K. Yang
    url: https://arxiv.org/abs/2305.00019
    license: CC-BY-4.0
    note: Checked the self-regulated loop in clusters and the open question of how jets heat the gas.
  - title: "Astronomy 2e, section Quasars as Probes of Evolution in the Universe"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59966/index.cnxml
    license: CC-BY-4.0
    note: Checked the ratio 1/200 of black hole to bulge mass, and that jets, winds and radiation can suppress or promote star formation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A supermassive black hole has a small fraction of the mass of its galaxy, and its gravity rules only the innermost region. Yet while it grows it releases more energy than is needed to unbind the whole stellar bulge around it. If a small part of that energy reaches the galaxy's gas, it can heat it, stir it or drive it away. Since the same gas feeds both the black hole and the birth of stars, the black hole then limits its own meals and the galaxy's growth together. This action of the active nucleus back on its surroundings is **AGN feedback**. Models of galaxy formation use it to explain why the most massive galaxies stopped forming stars, although hot gas that could cool and form more of them still surrounds many of them.

## Enough energy, if it can be delivered

Gas that falls into a black hole through an accretion disc releases a fraction $\varepsilon\approx0.1$ of its rest energy. A black hole that has grown to mass $M_\text{BH}$ mostly in this way has therefore released about

$$
E_\text{BH}\approx\varepsilon M_\text{BH}c^2 .
$$

A bulge of mass $M_\text b$ whose stars move with velocity dispersion $\sigma$ has, by the virial theorem, a binding energy of order $M_\text b\sigma^2$. The ratio is

$$
\frac{E_\text{BH}}{E_\text b}\approx\varepsilon\,\frac{M_\text{BH}}{M_\text b}\left(\frac{c}{\sigma}\right)^2 .
$$

With $M_\text{BH}/M_\text b\approx1/200$, the value found in nearby galaxies, and $\sigma = 200\unit{km/s}$, this is $0.1\times0.005\times(1500)^2\approx1100$. One part in a thousand of the energy would matter.

The number says that feedback is possible, not that it happens. Light can escape through gaps, and a jet can leave its energy far outside the galaxy. The fraction transferred to the gas is called the **coupling efficiency**. It depends on the power, on the gas and on geometry: a jet that ploughs through the plane of a gas disc drags along more gas than one that leaves at right angles. An early and influential simulation put 5 percent of the luminosity into the nearby gas, a value adjusted to reproduce the [relation between black hole mass and velocity dispersion](m-sigma-relation.md). More recent ones use from 0.5 to 15 percent.

## Two ways to stop star formation

**Ejective feedback** removes the gas that is already in the galaxy. Radiation, winds from the accretion disc or jets push on it and drive an outflow. The simplest estimate uses only momentum. Light of luminosity $L$ carries momentum at the rate $L/c$, and at the Eddington limit $L = 4\pi GM_\text{BH}c/\kappa$, where $\kappa$ is the opacity of ionised gas to electron scattering. Suppose that all of this momentum pushes on a shell of gas of radius $r$. In a galaxy with constant $\sigma$ (an isothermal sphere) the mass inside $r$ is $2\sigma^2r/G$. If a fraction $f$ of it is gas, swept up in the shell, the weight of the shell is

$$
\frac{G}{r^2}\left(\frac{2\sigma^2r}{G}\right)\left(\frac{2f\sigma^2r}{G}\right) = \frac{4f\sigma^4}{G},
$$

which does not depend on $r$. Setting the push $4\pi GM_\text{BH}/\kappa$ equal to it gives

$$
M_\text{BH} = \frac{f\kappa}{\pi G^2}\,\sigma^4 .
$$

Below this mass the shell falls back; above it the gas is driven out, and the black hole loses its supply. For $f = 0.16$, about the cosmic share of ordinary matter, $\kappa = 0.034\unit{m^2/kg}$ (ionised hydrogen and helium) and $\sigma = 200\unit{km/s}$ the formula gives $3.1\times10^8\,M_\odot$, the size of the black holes observed in such galaxies. The agreement is suggestive, but the model is bare: a smooth sphere, all momentum absorbed once, a black hole at its Eddington limit.

**Maintenance feedback** acts later, on hot gas. Massive [elliptical galaxies](../galaxy-types/elliptical-galaxies.md), and above all groups and clusters, are filled with gas at millions of kelvins, tens of millions in clusters, that shines in X-rays. In the dense centre the gas would radiate its energy away, cool and form stars unless something replaced the loss. Here the heater is usually a [radio galaxy](radio-galaxies.md), whose black hole accretes slowly and puts its power into jets rather than light. Nothing needs to be expelled.

![The feedback loop. Hot gas cools and becomes cold gas in the galaxy, a small part of which reaches the black hole; about a tenth of the rest energy of what it swallows comes out as jets, winds and light. This energy acts back on the supply in two ways, by keeping the hot gas from cooling and by expelling cold gas.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/agn-feedback-loop.svg)

The loop in the figure regulates itself. If the gas cools faster, more of it reaches the black hole, the jets strengthen and the cooling slows; with less cooling the black hole starves and the heating fades. It behaves like a thermostat.

## Measuring the power with X-ray cavities

Where jets inflate lobes inside hot gas, they push it aside, and X-ray images show dark **cavities** filled with radio-emitting plasma. To inflate a cavity of volume $V$ slowly against a pressure $p$, the jet does the work $pV$. It must also supply the internal energy of the plasma inside, which for a ratio of specific heats $\gamma$ is $pV/(\gamma-1)$. The sum is the enthalpy

$$
H = pV+\frac{pV}{\gamma-1} = \frac{\gamma}{\gamma-1}\,pV .
$$

For a relativistic plasma $\gamma = 4/3$ and $H = 4pV$; for an ordinary gas with $\gamma = 5/3$, $H = 2.5\,pV$. The pressure comes from the X-ray emission of the surrounding gas, the volume from the image. The age $t$ is estimated from the time the bubble needs to rise to its present distance, by buoyancy or at the speed of sound. The **cavity power** is $P = H/t$. It is a lower limit to the power of the jets, because it leaves out shocks and sound waves.

![Cavity power against X-ray luminosity of the cooling gas in 14 galaxy groups, on logarithmic scales. Circles and the square (HCG 62, the worked example) are computed from published pressures, volumes and ages. On the dashed line heating would equal cooling; 12 of the 14 groups lie above it. The solid line is a power law with exponent 0.70 fitted by a review to a larger sample that includes clusters.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/agn-feedback-cavity-power.svg)

The figure compares this power with the luminosity that the cooling gas loses. The two rise together over several powers of ten, as a thermostat requires, and in most of these groups the power is sufficient. The fitted slope is less than one: small groups receive more heat, relative to their losses, than clusters. Since only groups with detected cavities are plotted, the figure does not show how often the heater is off.

## Worked example: the group HCG 62

HCG 62 is a compact group of galaxies with a pair of cavities. The published values are:

| | north | south |
|---|---|---|
| $pV$ | $2.9\times10^{49}\unit{J}$ | $2.1\times10^{49}\unit{J}$ |
| buoyancy age | $15\unit{Myr}$ | $16\unit{Myr}$ |

The gas inside the cooling region radiates $L = 1.8\times10^{35}\unit{W}$.

**Power.** With $1\unit{Myr} = 3.16\times10^{13}\unit{s}$, the northern cavity gives $4\times2.9\times10^{49}/(4.73\times10^{14}) = 2.5\times10^{35}\unit{W}$ and the southern one $1.7\times10^{35}\unit{W}$. The total, $4.1\times10^{35}\unit{W}$, is 2.3 times $L$.

**How often.** The two cavities hold $4\times5.0\times10^{49} = 2.0\times10^{50}\unit{J}$. The gas radiates that much in $2.0\times10^{50}/1.8\times10^{35} = 1.1\times10^{15}\unit{s}$, or $35\unit{Myr}$. One such outburst every 35 million years would balance the cooling, if all the energy stayed in the cooling region.

**The fuel.** At $\varepsilon = 0.1$, the power requires $\dot M = P/(\varepsilon c^2) = 4.1\times10^{35}/(9.0\times10^{15}) = 4.6\times10^{19}\unit{kg/s}$, or $7\times10^{-4}\,M_\odot$ per year.

**How sure.** The published uncertainty of $pV$ is a factor of about two, and the three usual estimates of the age differ by a similar factor. With $2.5\,pV$ instead of $4\,pV$ the power falls to $2.6\times10^{35}\unit{W}$, still above $L$. Heating and cooling are comparable; the exact ratio is not known.

## What the evidence does and does not show

For groups and clusters nearby the case is good: the energy is seen, and it is about the right amount. How it becomes heat is still debated. Weak shocks, turbulence, sound waves, mixing with the plasma of the bubbles and cosmic rays are all candidates.

For ejection the evidence is harder to read. The mass and power of the outflows depend on uncertain densities and geometries. Moving at $1000\unit{km/s}$, gas takes a million years to travel a kiloparsec, and black holes may flicker in less than that, while star formation in a galaxy changes over a hundred million years or more. The nucleus we see today is thus not a guide to the energy delivered in the past. A better record is the mass of the black hole, which adds up all its growth. At fixed stellar mass, central galaxies with heavier black holes are indeed more often without star formation. Feedback predicts this, though a correlation does not prove the cause.

## Common misconceptions

**"Active galaxies form stars, so feedback fails."** Luminous active nuclei usually live in gas-rich, star-forming galaxies, because both activities need gas. Simulations that include feedback show the same: its effect accumulates over many episodes.

**"Quasars expel, radio galaxies heat."** The two modes are useful names for two effects, not two kinds of object. Quasars can also have jets and heat distant gas.

**"Feedback always suppresses stars."** An outflow can also compress gas and trigger star formation locally.

**"All galaxies are quenched this way."** In galaxies below about $10^{10}\,M_\odot$ of stars, stellar winds and supernovae are usually considered sufficient to limit star formation.

## Connections

The page combines the energy output of [active galactic nuclei](../../astrophysics/galaxies/active-galactic-nuclei.md) with the black hole masses of the [M-sigma relation](m-sigma-relation.md). It offers one reason why many massive galaxies sit on the [red sequence](../galaxy-types/red-sequence-and-blue-cloud.md). The page on *cool cores and the cooling-flow problem* works out the cooling side of the balance in clusters, and *galaxy evolution and quenching* places feedback among the other processes that end star formation.
