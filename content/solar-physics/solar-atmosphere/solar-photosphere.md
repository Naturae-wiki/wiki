---
id: solar-physics/solar-atmosphere/solar-photosphere
title: The photosphere and limb darkening
summary: The visible surface of the Sun, its temperature structure, H-minus opacity and the darkening of the disc toward the limb.
prerequisites: [astrophysics/stars/stellar-atmospheres, solar-physics/solar-interior/solar-convection-zone]
tags: [solar-physics, photosphere, limb-darkening, opacity, solar-atmosphere]
aliases: [fotosfera solare, oscuramento al bordo del Sole]
references:
  - title: "Astronomy 2e, The Structure and Composition of the Sun"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked the thickness of the photosphere, its range of temperatures, its pressure and density against air, and the contrast of granules.
  - title: Compendium solar spectrum formation
    author: Robert J. Rutten
    url: https://arxiv.org/abs/2103.02369
    license: CC-BY-SA-4.0
    note: Checked that H-minus gives the continuum, its 1.6 micrometre threshold, the electrons from metals (one per 10,000 hydrogen atoms), the 400 nm opacity minimum and the temperature minimum.
  - title: Photodetachment of negative hydrogen ion beam
    author: T. V. Gorlov, A. Aleksandrov, S. Cousineau, Y. Liu, A. Oguz, N. Evans
    url: https://arxiv.org/abs/2501.08106
    license: CC-BY-4.0
    note: Source of the binding energy of the negative hydrogen ion and of the formula and maximum value of its cross-section.
  - title: Limb darkening
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Limb_darkening
    license: CC-BY-SA-4.0
    note: Source of the solar values at 550 nm, an edge at 30% and a disc average at 80.5% of the central intensity.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Through a safely filtered telescope the Sun is a disc with a sharp edge, a little dimmer and redder towards the rim. The edge suggests a surface, but there is none. The gas merely thins out with height, and at a certain level it stops being opaque. The layer in which this happens, from which nearly all sunlight escapes, is the **photosphere**. It is only some hundreds of kilometres thick, a few hundredths of a percent of the solar diameter.

Two facts explain most of what we see there. The gas is opaque because of a fragile and very rare particle, the negative hydrogen ion, and its temperature falls with height. The dimming of the rim, called **limb darkening**, lets us measure that fall.

## What makes the gas opaque

The photosphere is mostly neutral hydrogen, and neutral hydrogen should be transparent to visible light. A photon of $550\unit{nm}$ carries $2.25\unit{eV}$, while ionizing the atom from its ground state takes $13.6\unit{eV}$. Only atoms already excited to the level $n=3$ or higher can be ionized by it, and they are rare: at $6000\unit K$ the level $n=3$ holds about six of every ten billion atoms.

The answer, now established, is the ion $\mathrm{H^-}$: a proton with two electrons. The second electron is held by only $0.75\unit{eV}$. Any photon with more energy, which means a wavelength shorter than about $1.65\unit{\mu m}$, can remove it:

$$
\mathrm{H^-}+\gamma\to\mathrm H+e^- .
$$

The reverse process, a free electron captured by a hydrogen atom, emits a photon with a continuous range of energies. Most of the visible light of the Sun is emitted in this way. Laboratory measurements are fitted by the cross-section

$$
\sigma=8\,\sigma_\text{max}\,\frac{E_b^{3/2}(E-E_b)^{3/2}}{E^3},
$$

with $E$ the photon energy, $E_b$ the binding energy and $\sigma_\text{max}=4.2\times10^{-21}\unit{m^2}$, reached at $E=2E_b$, near $820\unit{nm}$. At $550\unit{nm}$ it gives $3.5\times10^{-21}\unit{m^2}$. Beyond $1.65\unit{\mu m}$ a free electron passing a hydrogen atom can still absorb, and the opacity rises again. So the gas is most transparent near $1.6\unit{\mu m}$, with a second, shallower minimum near $400\unit{nm}$. At shorter wavelengths metals add strong absorption.

## Counting the negative ions

The Saha equation of [stellar atmospheres](../../astrophysics/stars/stellar-atmospheres.md) applies to $\mathrm{H^-}$ as well: here $\mathrm{H^-}$ is the "atom" and neutral hydrogen the "ion". The statistical weights are $1$ for $\mathrm{H^-}$, whose two electrons have opposite spins, $2$ for the ground state of $\mathrm H$ and $2$ for the free electron. Solved for the bound species,

$$
\frac{n(\mathrm{H^-})}{n(\mathrm H)}=\frac{n_e}{4}\left(\frac{h^2}{2\pi m_ek_BT}\right)^{3/2}e^{E_b/k_BT}.
$$

The number is proportional to the density of free electrons, $n_e$. In the upper photosphere hydrogen is not ionized, and the electrons come from metals that lose one easily, such as magnesium, silicon and iron: about one electron for every $10^4$ hydrogen atoms. Deeper, above about $6000\unit K$, hydrogen begins to ionize and soon supplies most of them. The opacity then climbs steeply with depth, because both the hydrogen density and $n_e$ increase. This is why the Sun turns from transparent to opaque over so short a distance.

**Worked example.** Take the level where light of $550\unit{nm}$ has optical depth 1. The model described below gives $T=6210\unit K$, $n(\mathrm H)=1.35\times10^{23}\unit{m^{-3}}$ and $n_e=4.6\times10^{19}\unit{m^{-3}}$. Then $k_BT=0.535\unit{eV}$ and the bracket to the power $3/2$ is $1/(1.18\times10^{27}\unit{m^{-3}})$, so

$$
\frac{n(\mathrm{H^-})}{n(\mathrm H)}=\frac{4.6\times10^{19}}{4\times1.18\times10^{27}}\,e^{0.754/0.535}=4.0\times10^{-8}.
$$

Four atoms in a hundred million carry the extra electron. Atoms in the level $n=3$ are $9e^{-12.09/0.535}=1.4\times10^{-9}$ of the total, almost thirty times fewer. The mean free path of a photon is

$$
\ell=\frac1{n(\mathrm{H^-})\,\sigma}=\frac1{1.35\times10^{23}\times4.0\times10^{-8}\times3.5\times10^{-21}}\approx5\times10^4\unit m .
$$

Fifty kilometres in a gas some four thousand times thinner than the air at sea level: this is the scale of the fog that hides the interior.

## Reading temperature from the limb

Let $\mu=\cos\theta$, where $\theta$ is the angle between the line of sight and the local vertical. At the centre of the disc $\mu=1$, at the limb $\mu=0$. The emergent intensity is

$$
I(\mu)=\int_0^\infty S(\tau)\,e^{-\tau/\mu}\,\frac{\dd\tau}{\mu},
$$

with $\tau$ the vertical optical depth and $S$ the source function. An oblique ray collects a slant path of 1 already at $\tau=\mu$, so near the limb we see higher layers.

The page on stellar atmospheres used a theoretical $S$ to predict $I(\mu)$. Now reverse the argument and let the Sun tell us $S$. Since $\int_0^\infty\tau^ke^{-\tau/\mu}\dd\tau/\mu=k!\,\mu^k$, a polynomial for the intensity corresponds term by term to one for the source function:

$$
\frac{I(\mu)}{I(1)}=a_0+a_1\mu+a_2\mu^2
\quad\Longleftrightarrow\quad
\frac{S(\tau)}{I(1)}=a_0+a_1\tau+\tfrac12a_2\tau^2 .
$$

At $550\unit{nm}$ the limb has 30 percent of the central intensity and the average over the disc is 80.5 percent. Three conditions fix the coefficients. The limb gives $a_0=0.30$ and the centre $a_0+a_1+a_2=1$. A ring of the disc at $\mu$ has an area proportional to $2\mu\,\dd\mu$, so the average is $a_0+\frac23a_1+\frac12a_2=0.805$. Subtracting half of the second condition from the third gives $\frac12a_0+\frac16a_1=0.305$, hence $a_1=0.93$ and $a_2=-0.23$.

In local thermodynamic equilibrium $S$ is the Planck function, which converts these numbers into temperatures once the scale is set. We assume that the disc-averaged intensity at $550\unit{nm}$ is that of a black body at the effective temperature, $5772\unit K$. The result is

| $\tau$ (550 nm) | $S/I(1)$ | $T$ (K) | Grey model (K) |
|---|---|---|---|
| 0 | 0.300 | 4750 | 4850 |
| 0.2 | 0.481 | 5190 | 5180 |
| 1 | 1.115 | 6210 | 6100 |
| 2 | 1.700 | 6890 | 6860 |

The measured curve and the grey atmosphere, which knows only the effective temperature, agree to about 100 kelvins, although the grey optical depth is an average over all wavelengths and not exactly that at $550\unit{nm}$.

## From optical depth to kilometres

Limb darkening gives temperature against $\tau$, not against height. For the height we need the extinction coefficient $\alpha=n(\mathrm{H^-})\,\sigma$, in $\mathrm{m^{-1}}$, and the density $\rho$. Hydrostatic equilibrium, $\dd P=-\rho g\,\dd z$, and $\dd\tau=-\alpha\,\dd z$ combine into

$$
\frac{\dd P}{\dd\tau}=\frac{g\rho}{\alpha},\qquad \frac{\dd z}{\dd\tau}=-\frac1\alpha .
$$

Starting from the top, with $g=274\unit{m/s^2}$, the temperatures above, one helium atom for ten of hydrogen and $\mathrm{H^-}$ as the only absorber, both equations can be integrated numerically.

![Left: a vertical line of sight reaches optical path 1 at height zero, while a slanted one at cosine 0.2 stops 110 km higher; slopes are schematic. Right: temperature against height in the model built from limb darkening and H-minus opacity. The slanted ray sees gas about 1000 K cooler than the vertical one.](../../../figures/solar-physics/solar-atmosphere/photosphere-depth-and-temperature.svg)

The model puts $\tau=0.001$ at $430\unit{km}$ above $\tau=1$ and $\tau=2.9$ at $44\unit{km}$ below it. The whole passage from nearly transparent to nearly opaque takes less than $500\unit{km}$, close to the usual textbook figure of just over $400\unit{km}$. The pressure at $\tau=1$ is $1.3\times10^4\unit{Pa}$, about an eighth of an atmosphere, and at $\tau=0.1$ the density is $1.2\times10^{-4}\unit{kg/m^3}$, one ten-thousandth of that of air. Seen from the Earth, $400\unit{km}$ subtend $0.55$ arcseconds, against a solar diameter of some $1900$: hence the sharp edge.

## Checks and limits

- **Isothermal gas.** If $S$ is constant, $a_1=a_2=0$ and the disc is uniform. Darkening needs a temperature gradient, not only an oblique view.
- **Colour.** For small changes $\delta B/B\approx\frac{x}{1-e^{-x}}\,\delta T/T$, with $x=hc/\lambda k_BT$. At $5772\unit K$ the factor is $6.2$ at $400\unit{nm}$, $4.6$ at $550\unit{nm}$ and $2.0$ at $1.6\unit{\mu m}$. The same drop in temperature dims blue light more than red, so the limb looks redder.
- **Top of the model.** Above a few hundred kilometres the outcome depends on extrapolating the limb curve to $\mu=0$, where it is hardest to measure. In more complete models the temperature reaches a minimum and then rises into the *chromosphere*.
- **One dimension.** The real photosphere is a boiling surface. Hot gas from the [convection zone](../solar-interior/solar-convection-zone.md) overshoots into it, forming the cells described under *granulation and supergranulation*. The model is an average over them.

## Common mistakes

- **"The limb is dark because more gas stands in the way."** Gas at the same temperature would emit as much as it absorbs. The limb is darker because the visible gas there is cooler.
- **"The photosphere has a temperature of 5772 K."** That is the effective temperature, a measure of total flux. The light comes from gas between roughly $4500$ and $6800\unit K$.
- **"The Sun is opaque because it is dense."** The photosphere is far thinner than air. It is opaque because $\mathrm{H^-}$ absorbs at all visible wavelengths and the path is long.

## Connections

The temperature drop found here is what turns selective absorption into dark lines, the subject of *the solar spectrum and Fraunhofer lines*. It is also the reference against which sunspots are cool and faculae bright. The same analysis, applied to other stars, enters the shape of the brightness dips caused by [transiting planets](../../astrophysics/planetary-systems-and-exoplanets/exoplanet-detection-methods.md).
