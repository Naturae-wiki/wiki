---
id: solar-physics/solar-activity-and-heliosphere/sources-of-the-fast-and-slow-solar-wind
title: Coronal holes and the fast and slow solar wind
summary: How coronal holes feed the fast solar wind and streamers the slow wind, and the open questions about wind acceleration.
prerequisites: [solar-physics/solar-atmosphere/solar-corona, plasma-physics/fusion-and-space-plasmas/solar-wind]
tags: [solar-physics, solar-wind, coronal-holes, corona, heliosphere]
aliases: [buchi coronali, vento solare veloce, vento solare lento]
references:
  - title: "Day-to-Day Boundary Fluctuations in Coronal Holes: Causes and Consequences"
    author: I. Ugarte-Urra, Y.-M. Wang, K. Muglach, N. R. Sheeley Jr.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC12864261/
    license: CC-BY-4.0
    note: Checked why holes are dark, the source surface at 2.5 solar radii, the expansion factor and its wind-speed classes, and the variability of the slow wind.
  - title: "The multi-scale nature of the solar wind"
    author: D. Verscharen, K. G. Klein, B. A. Maruca
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6934245/
    license: CC-BY-4.0
    note: Checked speed ranges, the Ulysses results at solar minimum and maximum, composition, and the warning against classifying wind by speed alone.
  - title: "Solar wind stream interaction regions throughout the heliosphere"
    author: I. G. Richardson
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6390897/
    license: CC-BY-4.0
    note: Checked Mariner 2 streams, the M-region puzzle, the 1973 X-ray identification of holes, oxygen charge ratios and the Ulysses latitudes.
  - title: "Solar wind energy flux observations in the inner heliosphere: First results from Parker Solar Probe"
    author: M. Liu, K. Issautier, N. Meyer-Vernet et al.
    url: https://arxiv.org/abs/2101.03121
    license: CC-BY-4.0
    note: Checked the energy flux scaled to one solar radius (70 and 79 watts per square metre) and its similarity in fast and slow wind.
  - title: "Interchange reconnection as the source of the fast solar wind within coronal holes"
    author: S. D. Bale, J. F. Drake, M. D. McManus et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10247371/
    license: CC-BY-4.0
    note: Checked the microstreams, the reconnection interpretation and the energy flux needed at the base of the fast wind.
  - title: "Astronomy 2e, The Structure and Composition of the Sun"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked that coronal holes are relatively cool and that the wind comes mainly from them, along open field lines.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An X-ray picture of the Sun shows bright loops and, between them or over the poles, large dark patches. The dark patches are **coronal holes**. They look empty because they leak: the magnetic field there does not arch back to the surface but runs out into space, and the plasma runs out along it. From the large holes comes the *fast* solar wind, steady and thin. The *slow* wind, denser and more irregular, comes from the edges of the holes and the neighbourhood of the closed loops, and its origin is less clear.

The surprise is that the bright, dense, hot parts of the corona do not make the fastest wind. The picture to keep in mind is a fixed supply of energy shared among particles: where few take part, each leaves fast; where many do, all leave slowly.

## Open and closed corona

Low in the corona the magnetic pressure is far larger than the gas pressure, so the field decides where plasma can go. Along a *closed* line, with both ends on the Sun, the plasma is held. It accumulates there and shines. Along an *open* line it escapes as wind, which carries away both mass and energy. The density stays low, and since the ultraviolet and X-ray emission of coronal plasma grows roughly as the square of its density, the region looks dark. It is not a hole in the surface: in visible light the photosphere below looks normal.

Holes lie inside regions where one magnetic polarity dominates, left behind when [active regions](../solar-magnetism/active-regions-and-faculae.md) decay and their flux spreads. Around solar minimum the field resembles a dipole nearly aligned with the rotation axis, with a large hole over each pole and a belt of closed loops at low latitudes. The belt is topped by *helmet streamers*, loops drawn out into a cusp with a thin ray above it. Around maximum the polar holes vanish for a time and smaller holes appear at low and middle latitudes too.

## Two kinds of wind

| At $1\unit{au}$ | Fast wind | Slow wind |
|---|---|---|
| Speed | $500$ to $800\unit{km/s}$ | $300$ to $500\unit{km/s}$ |
| Density | lower, steady | higher, variable |
| Proton temperature | higher | lower |
| Composition | close to the photosphere | enriched in easily ionised elements such as magnesium, silicon and iron |
| Ratio $\mathrm{O^{7+}/O^{6+}}$ | lower | higher |
| Source | interior of large holes | hole edges, small holes, streamer belt |

The last two measured rows are fingerprints of the source. Near the Sun electron collisions set how many electrons each oxygen ion has lost. As the wind expands the density drops, collisions become too rare to change the charge, and the ratio is frozen for the rest of the journey. More $\mathrm{O^{7+}}$ means that the *electrons* in the source were hotter. The slow wind thus comes from the hotter corona, contrary to what the isothermal [solar wind](../../plasma-physics/fusion-and-space-plasmas/solar-wind.md) model suggests.

In 1962 the Mariner 2 probe found fast streams that returned with each solar rotation. In 1973 a comparison of X-ray rocket images with wind measurements traced one such stream back to a coronal hole. The Ulysses probe then flew over the poles in 1994 and 1995, near solar minimum, and found fast wind at all latitudes above about $40^\circ$ and slow wind near the equator. In its next orbit, around maximum, fast and slow streams were mixed at every latitude.

## How much a flux tube opens

Take the simplest global field: a dipole at the surface, no currents in the corona, and an imposed *source surface* at radius $R_\text s=2.5R_\odot$, beyond which the wind has pulled the field radial. With $s=R_\text s/R_\odot$ and $x=r/R_\odot$, the potential $(x-s^3/x^2)\cos\theta$ solves Laplace's equation and is constant (zero) at $x=s$, so the field there is purely radial. Its radial component is

$$
B_r=B_\text{p}\cos\theta\,\frac{1+2s^3/x^3}{1+2s^3},
$$

where $\theta$ is the angle from the axis and $B_\text p$ the polar field. The magnetic flux through a cap of angle $\theta$ is proportional to $x^2(1+2s^3/x^3)\sin^2\theta$, and this quantity is constant along each field line.

The last open line reaches the source surface at the equator. Setting its flux equal at $x=1$ and at $x=s$, $(1+2s^3)\sin^2\theta_\text e=3s^2$, so $\sin^2\theta_\text e=18.75/32.25$ and $\theta_\text e=49.7^\circ$. The model has polar holes reaching down to latitude $40^\circ$, and beyond them everything is closed.

A thin tube that starts with field strength $B_0$ (all of it, not only the radial part) and arrives with $B_\text s$ has its area multiplied by $B_0/B_\text s$, because its flux is constant. A purely radial tube would grow by $s^2$. Their ratio is the **expansion factor**

$$
f=\frac1{s^2}\,\frac{B_0}{B_\text s}.
$$

On the axis $f=(1+2s^3)/(3s^2)=1.72$. For a line at the very edge, $B_\text s\to0$ and $f\to\infty$. Tubes from the middle of a hole open gently; those from its edge flare to fill the space above the streamers.

Since 1990 this number has been used to forecast the wind, because the speed at $1\unit{au}$ is observed to fall as $f$ rises. In one recent calibration $f<4$ goes with more than $650\unit{km/s}$ and $f>30$ with less than $450\unit{km/s}$.

![Left: field lines of a dipole with a source surface at 2.5 solar radii (dotted), drawn in a plane through the rotation axis. Open lines leave from the two polar holes, closed loops are trapped below, and a current sheet (thick straight line) separates outward from inward field. Right: the expansion factor of the open tubes rises steeply for those that end near the equator. Dashed levels divide the wind speeds that the empirical relation assigns to them.](../../../figures/solar-physics/solar-activity-and-heliosphere/dipole-coronal-hole-expansion.svg)

In the model only wind within about $2^\circ$ of the equator has $f>30$, and beyond about $19^\circ$ all has $f<4$. The real belt of slow wind is wider, partly because the dipole is tilted and the field has finer structure.

## Worked example: the energy bill

Each kilogram of wind needs its final kinetic energy plus the energy to climb out of the Sun's gravity, $GM/R_\odot=1.91\times10^{11}\unit{J/kg}$. The energy flux at $1\unit{au}$ is

$$
W=nm_pv\left(\frac{v^2}2+\frac{GM}{R_\odot}\right).
$$

**Fast**, with typical $n=2.5\times10^6\unit{m^{-3}}$ and $v=750\unit{km/s}$: the mass flux is $3.14\times10^{-15}\unit{kg/(m^2\,s)}$, the energy per kilogram $(2.81+1.91)\times10^{11}\unit{J}$, and $W=1.48\times10^{-3}\unit{W/m^2}$.

**Slow**, with $n=10^7\unit{m^{-3}}$ and $v=400\unit{km/s}$: $6.69\times10^{-15}\unit{kg/(m^2\,s)}$, $(0.80+1.91)\times10^{11}\unit{J}$, and $W=1.81\times10^{-3}\unit{W/m^2}$.

The slow stream carries twice the mass but nearly the same energy. Scaled to one solar radius by $(1\unit{au}/R_\odot)^2=4.62\times10^4$, the two values are $68$ and $84\unit{W/m^2}$. Measured averages are $79\unit{W/m^2}$ over 24 years of data from several probes and $70$ from the first orbits of Parker Solar Probe, similar in fast and slow wind.

At the real base the open tubes cover less area, so the flux there is $f$ times greater. With $f=5$ the fast wind needs about $340\unit{W/m^2}$, inside the usual estimate of $100$ to $1000\unit{W/m^2}$.

## Why the same energy makes different speeds

Let $F$ be the energy flux and $J$ the mass flux at the base of a tube. Both are diluted in the same way as the tube widens, so their ratio is conserved, and far away

$$
\frac{v^2}2=\frac FJ-\frac{GM}{R_\odot}.
$$

The speed is set by energy *per unit mass*, and $J$ depends on where the heat is released. Below the critical point the flow is subsonic and the gas almost hydrostatic. In Parker's model the density there is proportional to $\exp(-2r_c/R_\odot)$, with $r_c\propto1/T$ the critical radius. For $10^6\unit K$, $r_c=5.8R_\odot$. With the density at the base held fixed, heating the gas by 10 percent raises the density at the critical point by a factor $2.9$ and the mass flux, proportional to $r_c^2\rho c$, by $2.5$. Heat given low down therefore lifts more mass and makes a slow, dense wind. Heat given beyond the critical point can no longer change $J$, since the flow is supersonic, and goes into speed.

A rapidly expanding tube weakens its field quickly and tends to dissipate its energy low; a gently expanding one carries it further out. This is a plausible reason for the relation between $f$ and $v$.

## What is still open

The energy comes from convection shaking the field, but how it reaches the wind is debated. In *wave-driven* models Alfvén waves travel up open lines, become turbulent and dissipate. In *reconnection-driven* models open lines continually reconnect with small loops at their feet (*interchange reconnection*) and receive bursts of heat and flow. In 2021 Parker Solar Probe found the fast wind near the Sun divided into bursts spaced like the supergranules below, which its team reads as evidence for reconnection. Reconnection also makes waves, so both pictures may hold.

The slow wind has several possible sources. Open tubes just inside a hole's edge give slow wind by expansion alone. Reconnection at streamer cusps adds plasma that had been trapped in loops, which accounts for its composition. Hole edges also shift from day to day, which makes this wind variable.

## Common mistakes and limits

- **"The fast wind is fast because its source is hotter."** The electrons in coronal holes are cooler than elsewhere in the corona.
- **Sorting wind by speed alone.** Some slow wind has the composition and waves of fast wind. Composition tells more about the source.
- **Trusting the source surface.** It is a computing device. The real corona carries currents.

## Connections

This page adds magnetic geometry to Parker's spherical wind. *The Parker spiral and heliospheric current sheet* follows both streams outwards, where rotation makes them collide. The energy question is the open-field side of the [coronal heating problem](../solar-atmosphere/coronal-heating-problem.md).
