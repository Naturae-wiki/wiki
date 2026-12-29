---
id: stellar-astronomy/variable-stars/stellar-pulsation-and-the-kappa-mechanism
title: Stellar pulsation and the kappa mechanism
summary: Radial pulsation as a standing sound wave in a star, the period-density relation that follows from the sound crossing time, and how partial ionization zones of hydrogen and helium drive the oscillation by trapping heat on compression.
prerequisites: [stellar-astronomy/variable-stars/classification-of-variable-stars, astrophysics/stars/stellar-structure]
tags: [astrophysics, stars, variable-stars, pulsation]
aliases: [meccanismo kappa, pulsazione stellare, valvola di Eddington]
references:
  - title: "Variable Stars: One Key to Cosmic Distances, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59906/index.cnxml
    license: CC-BY-4.0
    note: Checked that pulsating stars change radius, temperature and luminosity, the Doppler measurement of the surface motion, Cepheid periods of 3 to 50 days and RR Lyrae periods under a day.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A pulsating star breathes. Its outer layers rise and fall in a regular rhythm, and with them its radius, surface temperature and luminosity change. The motion is a standing sound wave trapped between the centre and the surface, much as air rings in an organ pipe, and its period is set by how long sound takes to cross the star. That explains the period but not why the oscillation keeps going. Any real gas loses energy as it oscillates, so a pulsation dies away unless something pumps it. In Cepheids, RR Lyrae stars and their relatives the pump is a layer in the envelope where hydrogen or helium is partly ionized. There the opacity rises when the gas is compressed, so the layer traps heat at the right moment and releases it at the right moment, like a valve in an engine. This is the **kappa mechanism**, named after the symbol $\kappa$ for opacity.

## Radial pulsation as a standing sound wave

In the simplest mode, the fundamental radial mode, every layer moves in and out in phase, with a node at the centre and the largest motion at the surface. Higher radial overtones have nodal spheres inside the star where the gas stays still. As with any standing wave, the fundamental period is about the time for a sound wave to travel from one end of the cavity to the other and back.

OpenStax *Astronomy 2e* describes how the motion is seen. The spectral lines shift towards the blue while the surface approaches and towards the red while it recedes, and the colour changes too, showing that the temperature varies along with the radius. Integrating the radial-velocity curve over time gives the change in radius directly, and combined with the light and colour curves, which follow the changing temperature, it gives the radius itself.

## The period-density relation

Take a star of uniform density $\rho$ as a rough model. Hydrostatic equilibrium, $\dd P/\dd r = -G m(r)\rho/r^2$ with $m(r) = \frac{4}{3}\pi r^3\rho$, integrates with $P(R) = 0$ to

$$
P(r) = \frac{2\pi}{3}G\rho^2\left(R^2 - r^2\right).
$$

The adiabatic sound speed is $c_s = \sqrt{\gamma P/\rho}$, with $\gamma$ the ratio of specific heats, so

$$
c_s(r) = \sqrt{\frac{2\pi}{3}\gamma G\rho\left(R^2 - r^2\right)} .
$$

The period is roughly the time to cross the radius twice:

$$
\Pi \approx 2\int_0^R \frac{\dd r}{c_s} = \frac{2}{\sqrt{\frac{2\pi}{3}\gamma G\rho}}\int_0^R\frac{\dd r}{\sqrt{R^2 - r^2}} = \frac{2}{\sqrt{\frac{2\pi}{3}\gamma G\rho}}\cdot\frac{\pi}{2} = \sqrt{\frac{3\pi}{2\gamma G\rho}} .
$$

The radius has dropped out: the period depends only on the mean density, $\Pi \propto \rho^{-1/2}$. Dimensionally, $G\rho$ has units of $\mathrm{s^{-2}}$, so $(G\rho)^{-1/2}$ is a time, the same combination that sets the free-fall time and the orbital period at the surface. Real stars are centrally condensed, so the constant in front changes, but the scaling $\Pi\sqrt{\bar\rho} \approx \text{constant}$ for a given mode survives and is called the period-mean density relation. It is why large, tenuous supergiants pulsate in days to weeks and compact stars in minutes or less.

## How partial ionization drives the pulsation

Consider a thin layer of the envelope through one cycle. If it gains heat when it is most compressed and loses heat when it is most expanded, the pressure is higher during the expansion than during the compression at the same volume, and the cycle does net work on the surroundings, like the power stroke of a heat engine. If the timing is reversed, the layer absorbs work and damps the motion.

In most of a star the timing is wrong. With a Kramers-like opacity, $\kappa \propto \rho\,T^{-3.5}$, a compression raises the temperature enough to make the gas more transparent, and the extra heat leaks out just when it should be retained. These layers damp the pulsation.

A partial ionization zone behaves differently. When it is compressed, much of the work goes into ionizing more atoms instead of raising the temperature. With $\rho$ up and $T$ almost unchanged, the opacity rises, so the layer blocks the outward flow of radiation and dams up heat during compression, and lets it go during expansion when the gas recombines. Both the rise in opacity, the kappa effect, and the small temperature rise, sometimes called the gamma effect because it lowers the effective $\gamma$, push the timing in the driving direction. A valve of this kind, often called the Eddington valve, is what an oscillation needs to keep going, and the ionization zones supply it.

Where are the zones? The Saha equation for an ionization in which the statistical weights combine to one, as for $\mathrm{H}\rightarrow\mathrm{H^+}$ and $\mathrm{He^+}\rightarrow\mathrm{He^{2+}}$, gives half ionization when $n_e = (2\pi m_e k_BT/h^2)^{3/2}e^{-\chi/k_BT}$. Solving for an assumed envelope electron density of $10^{22}\unit{m^{-3}}$:

```python
import numpy as np
from scipy.optimize import brentq
h, k, me, eV = 6.62607015e-34, 1.380649e-23, 9.1093837e-31, 1.602176634e-19
f = lambda T, chi, ne: (2*np.pi*me*k*T/h**2)**1.5*np.exp(-chi*eV/(k*T)) - ne
for name, chi in [("H", 13.598), ("He II", 54.418)]:
    print(name, round(brentq(f, 3e3, 3e5, args=(chi, 1e22)), -2), "K")
```

```output
H 12400.0 K
He II 43300.0 K
```

The hydrogen zone lies near $10^4\unit{K}$ and the second helium ionization zone near $4\times10^4\unit{K}$, with only logarithmic sensitivity to the assumed density. Both zones can drive; how much each contributes, and how each shapes the light curve, depends on its depth in the particular star and needs detailed models.

![Ionized fraction against temperature for hydrogen, solid, and for the second ionization of helium, dashed, computed from the Saha equation at an electron density of 10 to the 22 per cubic metre; each curve rises from zero to one over a narrow range of temperature, near 12 000 K for hydrogen and 43 000 K for helium, and these steep parts are the partial ionization zones where compression goes into ionization and the opacity valve operates.](../../../figures/stellar-astronomy/variable-stars/ionization-zones.svg)

## A worked example

Consider an illustrative Cepheid of $M = 5\,M_\odot = 9.95\times10^{30}\unit{kg}$ and $R = 40\,R_\odot = 2.78\times10^{10}\unit{m}$. Its volume is $\frac{4}{3}\pi R^3 = 9.03\times10^{31}\unit{m^3}$, so $\bar\rho = 0.110\unit{kg/m^3}$, about one ten-thousandth of the density of water. With $\gamma = 5/3$,

$$
\Pi \approx \sqrt{\frac{3\pi}{2\times\frac{5}{3}\times6.674\times10^{-11}\times0.110}} = \sqrt{3.85\times10^{11}}\unit{s} = 6.2\times10^5\unit{s} \approx 7.2\ \text{days}.
$$

That falls inside the range of $3$ to $50$ days that OpenStax gives for Cepheid periods. The same formula for the Sun, $\bar\rho = 1410\unit{kg/m^3}$, gives about $1.5$ hours, while RR Lyrae stars, smaller and denser than Cepheids, have periods of less than a day.

## Checks and limits

The relation behaves correctly at the extremes. A denser star has stiffer gravity and higher sound speed, and its period shortens as $\rho^{-1/2}$. If $\gamma$ approached $4/3$, as it does deep inside a zone where ionization absorbs the compression work, the restoring force weakens and the period lengthens; for a whole star with $\gamma$ below $4/3$, hydrostatic equilibrium would itself be unstable. The driving also has limits. The zone must sit at the right depth: in a hotter star it lies too near the surface and contains too little mass to drive the star, and in a cooler star convection in the envelope carries the heat and disrupts the valve. This confines pulsation to a narrow band of effective temperature on the HR diagram.

## Common misconceptions

A pulsating star is not burning fuel unsteadily; the core is untouched, and the energy that drives the oscillation is diverted from the steady outward flux in a thin layer. The brightness does not peak at minimum radius either: in Cepheids the maximum light comes close to the time of fastest outward motion, because the heat released by the ionization zone takes time to reach the surface. Finally, the kappa mechanism is not the only driver. The Sun and red giants oscillate in many modes excited stochastically by convection, the basis of *asteroseismology*.

## Place in the wiki

This page explains the physics behind the pulsating families listed on [classification of variable stars](classification-of-variable-stars.md), using hydrostatic equilibrium from [stellar structure](../../astrophysics/stars/stellar-structure.md), the [sound waves](../../fluid-dynamics/ideal-fluids/sound-waves.md) and [standing waves](../../mechanics/mechanical-waves/standing-waves.md) of general physics and the Saha equation of [stellar atmospheres](../../astrophysics/stars/stellar-atmospheres.md). The band where pulsation is possible is the subject of *the instability strip*, and the main pulsators are treated on the pages on *classical Cepheids* and *RR Lyrae stars*.
