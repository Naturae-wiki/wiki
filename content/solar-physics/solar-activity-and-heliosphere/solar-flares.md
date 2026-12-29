---
id: solar-physics/solar-activity-and-heliosphere/solar-flares
title: Solar flares
summary: "Sudden releases of magnetic energy in active regions, their emission across the spectrum and the standard reconnection model."
prerequisites: [solar-physics/solar-magnetism/active-regions-and-faculae, plasma-physics/magnetohydrodynamics/magnetic-reconnection]
tags: [solar-physics, solar-flares, magnetic-reconnection, x-rays, corona]
aliases: [brillamenti solari, brillamento solare, eruzioni solari]
references:
  - title: "Extreme solar events"
    author: Edward W. Cliver, Carolus J. Schrijver, Kazunari Shibata and Ilya G. Usoskin
    url: https://arxiv.org/abs/2205.09265
    license: CC-BY-4.0
    note: "Checked GOES classes and their recalibration, record flares, power-law index, free and released energy, white light share, phases, Neupert effect and flares without CMEs."
  - title: "Flare-productive active regions"
    author: Shin Toriumi and Haimin Wang
    url: https://doi.org/10.1007/s41116-019-0019-7
    license: CC-BY-4.0
    note: "Checked GOES definition, the 1859 flare, the standard model and its evidence, ribbons, delta spots and region NOAA 12192."
  - title: "Earth-affecting solar transients: a review of progresses in solar cycle 24"
    author: Jie Zhang et al.
    url: https://doi.org/10.1186/s40645-021-00426-7
    license: CC-BY-4.0
    note: Checked wavelength coverage, counts of M and X flares in cycles 23 and 24 and the effects on the ionosphere.
  - title: "Astronomy 2e, The Sun: A Garden-Variety Star, Solar Activity above the Photosphere"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59879/index.cnxml
    license: CC-BY-4.0
    note: Checked the temperature of flare plasma, durations and the link with sunspot maximum.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

On 1 September 1859 Richard Carrington was drawing a large sunspot group when two patches of white light flared up in front of it and faded within minutes. Richard Hodgson saw the same thing independently. It was the first recorded **solar flare**: a sudden brightening that, as we now know, extends from radio waves to gamma rays.

The energy comes from the magnetic field of the corona. Motions below the surface slowly twist and shear the field of an active region for hours or days, as one winds a spring. A flare is the moment when the spring lets go. Reconnection allows the field to fall to a simpler shape, and the difference in energy goes into fast particles, heat, moving plasma and, in the end, light.

## The energy that can be released

Not all the magnetic energy of an active region is available. During a flare the dense photosphere hardly moves, so the normal component $B_n$ at the surface stays nearly fixed. Which field has the least energy for a given $B_n$?

Compare the real field $\vec B$ with the current-free field $\vec B_\text p=-\nabla\phi$ that has the same $B_n$ on the boundary, and write $\vec B=\vec B_\text p+\vec b$. Then $b_n=0$ on the boundary and $\nabla\cdot\vec b=0$. The energy contains the cross term

$$
\int\vec B_\text p\cdot\vec b\,\dd V=-\int\nabla\cdot(\phi\,\vec b)\,\dd V=-\oint\phi\,b_n\,\dd S=0,
$$

with fields that vanish fast enough far away. Hence

$$
W=\int\frac{B_\text p^2}{2\mu_0}\,\dd V+\int\frac{b^2}{2\mu_0}\,\dd V .
$$

The current-free field is the minimum. Only the second term, the **free energy** carried by coronal currents, can power a flare. For large eruptive events one study took the free energy to be about $30$ percent of the potential-field energy, and estimated that about $30$ percent of the free energy was released. Most of the magnetic energy stays, and the field in the dense photosphere hardly moves, so a sunspot group looks much the same after a flare as before.

Large currents need sheared field, so strong flares favour complex regions. The typical site is a sheared polarity inversion line, above all in a *$\delta$-spot*, where umbrae of opposite polarity share one penumbra.

## Measuring size: the GOES classes

Flares are classified by the peak flux at the Earth of soft X-rays between $0.1$ and $0.8\unit{nm}$, monitored by the GOES satellites.

| Class | Peak flux in $\mathrm{W/m^2}$ |
|:--|:--|
| A | $10^{-8}$ to $10^{-7}$ |
| B | $10^{-7}$ to $10^{-6}$ |
| C | $10^{-6}$ to $10^{-5}$ |
| M | $10^{-5}$ to $10^{-4}$ |
| X | $10^{-4}$ and more |

A number multiplies the lower limit: M3.4 means $3.4\times10^{-5}\unit{W/m^2}$. The X class has no upper end. The strongest flare since GOES monitoring began, on 4 November 2003, saturated the detector and is estimated at X$35\pm5$; Carrington's is put at X$45\pm5$. These values, and the flare counts below, use the original scale. A later recalibration multiplies all fluxes measured before the GOES-16 satellite by $1/0.7=1.43$, which turns X45 into X64.

Small flares are far more common than large ones. The number of flares per unit peak flux follows a power law, $\dd N/\dd F\propto F^{-\alpha}$ with $\alpha=2.1$, so the number above $F$ varies as $F^{1-\alpha}=F^{-1.1}$, and a tenfold larger threshold means about $13$ times fewer flares. The records agree roughly: solar cycle 23 had 1584 flares of class M or X and 128 of class X, a ratio of $12$, and cycle 24 had 809 and 49, a ratio of $17$.

## The standard model

In the most widely used picture, known as **CSHKP** after Carmichael, Sturrock, Hirayama, Kopp and Pneuman, a twisted flux rope above the inversion line becomes unstable and rises. It stretches the arcade that covers it. Below the rope the two legs of the arcade, with opposite directions, are drawn together into a vertical current sheet and [reconnect](../../plasma-physics/magnetohydrodynamics/magnetic-reconnection.md).

![The standard flare model in cross-section, with field lines traced in an exact field containing a rising flux rope and a vertical current sheet. Plasma flows in from the sides (grey arrows). Reconnection leaves closed loops below (thick), rooted in the chromosphere at the two dots, and adds flux around the rope above.](../../../figures/solar-physics/solar-activity-and-heliosphere/standard-flare-model.svg)

The lower products are closed loops. The energy runs down them as heat and as fast electrons, which strike the chromosphere at the two feet. Seen from above, the rows of feet form two bright **flare ribbons**, one on each side of the inversion line. As reconnection proceeds, it reaches field lines rooted farther out, so new and higher loops brighten and the ribbons move apart.

This motion measures the reconnection rate. If a ribbon moves at speed $v$ across a vertical field $B_n$, then in unit time and per unit length of ribbon it sweeps the flux $vB_n$. All of it has passed through the current sheet, where the flux reconnected per unit time and length equals the electric field. Hence $E=vB_n$. For example, $v=20\unit{km/s}$ and $B_n=0.05\unit T$ (illustrative values) give $E=1\unit{kV/m}$.

Observations that support the picture include cusp-shaped loops in soft X-rays, inflows towards the sheet and a hard X-ray source above the loop tops.

## From fast electrons to a burst of X-rays

An electron of energy $\mathcal E$ crossing ionised gas of density $n$ loses energy to the ambient electrons at a rate $\dd\mathcal E/\dd s=-Kn/\mathcal E$, because each encounter lasts longer when the electron is slower. Integrating, it stops after a column

$$
N=\int n\,\dd s=\frac{\mathcal E^2}{2K},\qquad K=2\pi\left(\frac{e^2}{4\pi\varepsilon_0}\right)^2\ln\Lambda\approx2.9\times10^{-22}\unit{keV^2\,m^2}
$$

for a Coulomb logarithm of $22$. A $20\unit{keV}$ electron needs $7\times10^{23}\unit{m^{-2}}$. A coronal path of $2\times10^7\unit m$ at $n=10^{15}\unit{m^{-3}}$ offers only $2\times10^{22}\unit{m^{-2}}$. The electron crosses it in a quarter of a second and stops in the chromosphere, where it emits **hard X-rays** by bremsstrahlung. If the loop is already a hundred times denser, it stops in the corona instead.

The heated chromosphere expands upwards and fills the loops. This is called **chromospheric evaporation**, although nothing liquid is involved. The loops now hold plasma at ten million kelvin or more, and shine in **soft X-rays** until they cool.

If hard X-rays trace the heating rate and soft X-rays the heat accumulated, the first should look like the time derivative of the second, as long as cooling is slow. This is the **Neupert effect**. It separates a flare into an *impulsive phase* of minutes and a *gradual phase* that can last hours. Many flares follow it, but not all: heat conduction and late reconnection also play a part.

![Model light curves of a flare. The heating rate (solid), traced by hard X-rays, comes in three pulses with invented heights. The stored heat (dashed), traced by soft X-rays, is their running sum with cooling in 15 minutes, and peaks when the pulses are nearly over.](../../../figures/solar-physics/solar-activity-and-heliosphere/neupert-effect.svg)

## Worked example: the flare of 28 October 2003

This X17 flare (about X24 after recalibration) radiated about $3.6\times10^{25}\unit J$. Together with the kinetic energy of the mass ejected, the total was about $1.6\times10^{26}\unit J$.

- **Field needed.** Suppose it came from a cube of side $L=10^8\unit m$ (an assumed size, that of a large active region). The energy density is $1.6\times10^{26}/10^{24}=160\unit{J/m^3}$, so $b=\sqrt{2\mu_0\times160}=0.020\unit T$. This is reasonable for a corona above spots of a few tenths of a tesla.
- **Time.** With $n=10^{15}\unit{m^{-3}}$ the Alfvén speed in this field is $1.4\times10^7\unit{m/s}$ and $L/v_A=7\unit s$. Reconnection inflow at $0.01$ to $0.1\,v_A$ empties the cube in $12$ minutes to about $1$ minute, the length of an impulsive phase.
- **Density.** Shared among the original coronal electrons, $160\unit{J/m^3}$ would mean $1\unit{MeV}$ each. Flare plasma near $10^7\unit K$ has $3nk_\text BT$ per unit volume. If even a tenth of the energy became heat, $n=16/(3k_\text B\times10^7)=4\times10^{16}\unit{m^{-3}}$, forty times the starting value. The extra matter must have come from below.
- **Share of soft X-rays.** The recalibrated class gives $4\pi d^2F=6.8\times10^{20}\unit W$ with $d=1\unit{au}$. Even kept up for $1000\unit s$, this is only $1.9$ percent of the radiated energy.

The last line is a useful check on what the class means. It is a peak flux in one narrow band, not an energy. Most of the radiation, about $70$ percent by one estimate, leaves as white light, which is still hard to see against the disc.

## Flares are not mass ejections

About $90$ percent of X-class flares are accompanied by a *coronal mass ejection*, but only some $20$ percent of weak C-class ones. In October 2014 the huge region NOAA 12192 produced six X-class flares, none with an ejection: the overlying field held the rope down. Such flares are called *confined*. Flare radiation reaches the Earth in $8$ minutes and disturbs the ionosphere, while the strongest magnetic storms come from ejected plasma, usually one to several days later. After Carrington's flare it took less than $18$ hours.

Two further misconceptions are worth naming. A flare is a coronal event powered by the magnetic field, not a nuclear explosion on the surface, and it hardly changes the brightness of the Sun as a whole: the energy radiated by Carrington's flare, about $5\times10^{25}\unit J$, equals the output of the Sun in $0.13\unit s$. Nor can the standard model tell when a given region will flare. It is two-dimensional and describes what follows the onset.

[Active regions](../solar-magnetism/active-regions-and-faculae.md) supply the field, and a [filament](../solar-magnetism/prominences-and-filaments.md) often marks the flux rope. Later pages follow the consequences: *solar radio bursts*, *solar energetic particles* and *space weather*.
