---
id: extragalactic-astronomy/galaxy-evolution-and-surveys/lyman-alpha-forest-and-intergalactic-medium
title: The Lyman-alpha forest and the intergalactic medium
summary: Absorption lines in quasar spectra that trace the diffuse gas between galaxies and its temperature and ionization.
prerequisites: [extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/quasars, cosmology/homogeneous-universe/cosmological-redshift]
tags: [extragalactic-astronomy, intergalactic-medium, quasar-absorption-lines, photoionization]
aliases: [foresta Lyman-alfa, mezzo intergalattico]
references:
  - title: "A consistent and robust measurement of the thermal state of the IGM at 2 ≤ z ≤ 4 from a large sample of Lyα forest spectra: Evidence for late and rapid HeII reionization"
    author: P. Gaikwad, R. Srianand, M. G. Haehnelt and T. R. Choudhury
    url: https://arxiv.org/abs/2009.00016
    license: CC-BY-4.0
    note: Mean transmission and temperature tables, 103 spectra, 6 km/s resolution, optical depth scaling with density and temperature, cosmological parameters, helium reionization near z = 3.
  - title: "Lyman-alpha forest"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lyman-alpha_forest
    license: CC-BY-SA-4.0
    note: Lynds 1970 and 4C 05.34, origin of the lines, damped systems, metal lines, the trough near redshift 6, limits on dark matter particles.
  - title: "Witnessing the onset of reionization through Lyman-α emission at redshift 13"
    author: J. Witstok, P. Jakobsen, R. Maiolino et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11946913/
    license: CC-BY-4.0
    note: Column density that defines damped Lyman-alpha systems.
  - title: "Astronomy 2e, The Challenge of Dark Matter"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59973/index.cnxml
    license: CC-BY-4.0
    note: About four grams of non-luminous ordinary matter, mainly intergalactic hydrogen and helium, for each gram of luminous matter.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most of the ordinary matter in the universe is not in stars. For each gram of luminous matter there are about four grams that do not shine, mainly hydrogen and helium spread between the galaxies. This **intergalactic medium** is far too thin to be photographed easily, but it casts a shadow. Put a bright quasar behind it, and hydrogen atoms along the way remove light at one particular ultraviolet wavelength. Because the light is stretched as it travels, atoms at different distances take their bite at different places in the spectrum we record. The result is a thicket of hundreds of narrow absorption lines, the **Lyman-alpha forest**. Read from one end to the other, it is a one-dimensional map of the gas along the line of sight.

Roger Lynds noticed the unusual crowd of lines in 1970, in the spectrum of the quasar 4C 05.34, then the most distant object known. He proposed that nearly all of them were the same transition seen at many redshifts.

## One line at many redshifts

The Lyman-alpha line joins the ground state of hydrogen ($n = 1$) to the first excited state ($n = 2$). Its rest wavelength is $\lambda_\alpha = 121.567\unit{nm}$. An atom that absorbs soon emits the photon again, but in another direction, so the photon is lost from our line of sight.

Consider a quasar at redshift $z_\text{q}$. A photon emitted at a wavelength shorter than $\lambda_\alpha$ is [stretched by the expansion](../../cosmology/homogeneous-universe/cosmological-redshift.md) until, at some redshift $z$ on the way, its local wavelength equals $\lambda_\alpha$. Gas at that place can absorb it. We observe the missing light at

$$
\lambda_\text{obs} = (1+z)\,\lambda_\alpha,\qquad z<z_\text{q}.
$$

So the forest lies on the short-wavelength side of the quasar's own Lyman-alpha emission line, and each wavelength corresponds to one redshift. Photons emitted redward of the line can never meet the resonance, and there the spectrum is free of the forest. Below the quasar's Lyman-beta line ($102.572\unit{nm}$ at rest) a second forest, made by the $n=1\to3$ transition, overlaps the first and the reading becomes ambiguous.

![Simulated spectrum of a quasar at redshift 3.2. Above, the light before absorption (dashed) and after it (solid): lines crowd every wavelength shorter than the quasar's Lyman-alpha emission at 510.6 nm, and none appear on the other side. Below, the boxed interval at high resolution, where single lines and blends can be told apart. The gas distribution is random and illustrative, scaled to the measured mean transmission.](../../../figures/extragalactic-astronomy/galaxy-evolution-and-surveys/lyman-alpha-forest-simulated-spectrum.svg)

## How much gas blocks the light

The strength of absorption is measured by the **optical depth** $\tau$: a fraction $F = e^{-\tau}$ of the light is transmitted. Take gas with $n_\text{HI}$ neutral hydrogen atoms per unit volume and let $\sigma(\nu)$ be the cross-section of an atom at frequency $\nu$. Along the path $c\,\dd t$,

$$
\tau = \int n_\text{HI}\,\sigma(\nu)\,c\,\dd t .
$$

The local frequency of the photon falls with the expansion at the rate $\dd\nu/\dd t = -H\nu$, where $H(z)$ is the Hubble rate at that epoch. The line is so narrow that $n_\text{HI}$ and $H$ hardly change while the photon crosses it. Replacing $\dd t$ by $\dd\nu/(H\nu)$ in magnitude,

$$
\tau = \frac{c\,n_\text{HI}}{H\nu_\alpha}\int\sigma\,\dd\nu
= \frac{e^2 f}{4\varepsilon_0m_ec}\,\frac{\lambda_\alpha\,n_\text{HI}(z)}{H(z)} .
$$

The last step uses the general result $\int\sigma\,\dd\nu = e^2f/(4\varepsilon_0m_ec)$, where $f = 0.416$ is the [oscillator strength](../../atomic-molecular-optical-physics/radiation-matter-interaction/electric-dipole-transitions.md) of the line, $e$ and $m_e$ the charge and mass of the electron and $\varepsilon_0$ the vacuum permittivity. The integral equals $1.105\times10^{-6}\unit{m^2\,s^{-1}}$. This is the **Gunn-Peterson optical depth** of smoothly expanding gas.

Now put in numbers for $z=3$. With a Hubble constant of $67.4\unit{km\,s^{-1}\,Mpc^{-1}}$, matter and baryon fractions $0.31$ and $0.0486$, and $76\%$ of the baryonic mass in hydrogen, there are $12.1$ hydrogen nuclei per cubic metre on average and $H = 9.90\times10^{-18}\unit{s^{-1}}$. If all the hydrogen were neutral,

$$
\tau = \frac{1.105\times10^{-6}\times1.216\times10^{-7}\times12.1}{9.90\times10^{-18}} \approx 1.6\times10^5 .
$$

No light at all would get through. Yet at $z = 3$ the measured mean transmission is $0.71$, equivalent to $\tau = -\ln0.71 = 0.34$. In uniform gas the neutral fraction would then be $0.34/(1.6\times10^5)\approx2\times10^{-6}$. The intergalactic gas is **ionized** almost completely, and the forest is made by the few atoms in a million that happen to be neutral.

## Why the gas is ionized, and why it is not uniform

Quasars and young hot stars fill space with ultraviolet photons above $13.6\unit{eV}$. Let $\Gamma$ be the rate at which this background ionizes one atom, and $\alpha(T)$ the recombination coefficient. In equilibrium, as in [H II regions](../../astrophysics/interstellar-medium-and-star-formation/hii-regions.md), losses balance gains:

$$
n_\text{HI}\,\Gamma = \alpha(T)\,n_e\,n_\text{p}\quad\Longrightarrow\quad n_\text{HI} = \frac{\alpha(T)\,n_e\,n_\text{p}}{\Gamma}.
$$

Since nearly all atoms are ionized, $n_e$ and $n_\text{p}$ are both proportional to the gas density. The neutral density therefore goes as the *square* of the density. With $\alpha\propto T^{-0.7}$ and $\Delta$ the density in units of the cosmic mean,

$$
\tau\propto\frac{\Delta^2\,T^{-0.7}}{\Gamma}\,\frac{(1+z)^6}{H(z)} .
$$

Slightly denser regions give clear absorption and emptier ones are almost transparent. The modern picture follows from this: most of the lines are not separate clouds floating in a void but gentle crests in a continuous medium, which gathers under gravity along the filaments of the *cosmic web*. The forest thus samples the [matter power spectrum](../../cosmology/large-scale-structure/matter-power-spectrum.md) on small scales, and it limits how fast dark matter particles could have been moving.

The formula also explains the evolution. At these redshifts $H\propto(1+z)^{3/2}$ approximately, so uniform gas with constant $\Gamma$ and $T$ would have $\tau\propto(1+z)^{4.5}$. The measured transmission does fall with redshift, though less steeply than this. Real gas is clumpy, and saturated lines cannot get any darker; the ultraviolet background and the temperature change as well.

![Left: mean fraction of light transmitted by the forest, falling from 0.87 at redshift 2 to 0.47 at 3.8, with the prediction for uniform gas at constant temperature and ionization rate, matched at redshift 2 (dashed). Right: temperature of gas at the mean density, with a maximum near redshift 3. Bars are measurement uncertainties; data from Gaikwad and colleagues.](../../../figures/extragalactic-astronomy/galaxy-evolution-and-surveys/intergalactic-transmission-and-temperature.svg)

## Taking the temperature

Atoms of mass $m_\text{H}$ at temperature $T$ move at random and widen the line by the Doppler effect. The conventional width is

$$
b_\text{th} = \sqrt{\frac{2k_BT}{m_\text{H}}} = 12.8\unit{km/s}\,\sqrt{\frac{T}{10^4\unit K}} .
$$

Spectrographs with a resolution of about $6\unit{km/s}$ can resolve this. Widths alone give only upper limits, because the Hubble expansion across the absorber and bulk motions broaden the line too. In practice the statistics of many spectra are compared with simulations of the gas. An analysis of 103 quasars found the temperature at mean density climbing from about $9250\unit K$ at $z=3.8$ to $14\,750\unit K$ near $z = 3$, then falling to $9500\unit K$ at $z=2$. The bump is interpreted as the heat released when helium lost its second electron, which takes photons of at least $54.4\unit{eV}$.

## Worked example: one line

Take the quasar of the first figure, $z_\text{q}=3.2$, and an absorption line at $480.25\unit{nm}$ that lets through $15\%$ of the light at its centre. Suppose its fitted width is $b = 26\unit{km/s}$ (an invented value).

- **Is it in the clean forest?** The quasar's Lyman-alpha is at $4.2\times121.567 = 510.6\unit{nm}$ and Lyman-beta at $4.2\times102.572 = 430.8\unit{nm}$. The line falls between them.
- **Redshift.** $z = 480.25/121.567-1 = 2.950$.
- **Position.** The comoving distance from the quasar is about $c\,\Delta z/H$, with $\Delta z = 0.250$ and $H = 314\unit{km\,s^{-1}\,Mpc^{-1}}$ at the midpoint: $240\unit{Mpc}$. The gas has nothing to do with the quasar.
- **Temperature.** If the width were purely thermal, $T = 10^4\,(26/12.8)^2 = 41\,000\unit K$. This is a ceiling. At $14\,750\unit K$ thermal motion gives $15.6\unit{km/s}$, and the other $\sqrt{26^2-15.6^2} = 20.8\unit{km/s}$ comes from expansion and flows.
- **Amount of gas.** The central optical depth is $\tau_0 = -\ln0.15 = 1.90$. For a Gaussian profile the number of neutral atoms per unit area, the **column density**, is

$$
N_\text{HI} = \frac{\sqrt\pi\,b\,\tau_0}{(1.105\times10^{-6})\,\lambda_\alpha} = \frac{1.772\times2.6\times10^4\times1.90}{1.343\times10^{-13}} = 6.5\times10^{17}\unit{m^{-2}} .
$$

## From forest to walls

Column densities span many orders of magnitude. The cross-section for ionizing hydrogen is $6.3\times10^{-22}\unit{m^2}$ at threshold, so an absorber blocks ionizing photons once $N_\text{HI}$ exceeds about $1.6\times10^{21}\unit{m^{-2}}$. Our line is $2400$ times below that and is lit throughout. Above $2\times10^{24}\unit{m^{-2}}$ the natural width of the line shows as broad wings: these are **damped Lyman-alpha systems**, mostly neutral gas associated with galaxies. Weak lines of elements such as carbon and silicon at the same redshifts show that part of the gas between galaxies has been enriched by stars.

A limiting case shows where the method fails. For $z=3$, a neutral fraction of only $3\times10^{-5}$ already gives $\tau = 5$ and a transmission below $1\%$. The forest measures tiny neutral fractions superbly and cannot distinguish $10^{-4}$ from $1$. Near redshift $6$ the lines merge into a continuous dark trough, and *observations of cosmic reionization* must turn to other methods.

## Common misconceptions

- **"More absorption means more hydrogen."** It means more *neutral* hydrogen, a trace that depends on density squared, temperature and ultraviolet light.
- **"The lines belong to the quasar."** Nearly all come from unrelated gas in front of it. Gas close to the quasar is an exception, since the quasar itself ionizes it more strongly, and it is left out of measurements of the average.
- **"Equilibrium needs time to recombine."** Mean-density gas at $z=3$ needs some $7\unit{Gyr}$ to recombine, longer than the $2.2\unit{Gyr}$ age of the universe then. The neutral *fraction*, however, settles in a time $1/\Gamma$, of order $10^4$ years, so the balance above holds.

## Connections

The page builds on [quasars](../supermassive-black-holes-and-active-galaxies/quasars.md) as background lamps and on the redshift law as a ruler. The structures seen here in absorption are traced by galaxies in [redshift surveys](galaxy-redshift-surveys.md). Going back in time, the gas was made neutral at [recombination](../../cosmology/thermal-history/recombination.md), and the study of how it was ionized again starts from the optical depth derived above.
