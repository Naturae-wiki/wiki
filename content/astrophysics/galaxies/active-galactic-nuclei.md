---
id: astrophysics/galaxies/active-galactic-nuclei
title: Active galactic nuclei
summary: Compact galactic centers powered by accretion onto supermassive black holes, including quasars and blazars.
prerequisites: [astrophysics/galaxies/galactic-dynamics]
tags: [astrophysics, galaxies, quasars, supermassive-black-holes, relativistic-jets, superluminal-motion]
aliases: [nuclei galattici attivi, quasar, galassie attive]
references:
  - title: "Active galactic nucleus"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Active_galactic_nucleus"
    license: "CC-BY-SA-4.0"
    note: "3C 273 redshift 0.158 (Schmidt, 1963), Seyfert's 1943 galaxies, disk and hot corona, type 1 and type 2 lines, dusty torus and unification by viewing angle."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In 1963 Maarten Schmidt puzzled over the spectrum of a faint blue "star" at the position of the radio source 3C 273. Its emission lines fitted no known element, until he saw that they were ordinary hydrogen lines shifted to the red by 16 percent. The object was not a star of our Galaxy. If the shift came from the expansion of the universe, it was about two billion light-years away, and to look as bright as it does it had to outshine whole galaxies. Such **quasars** ("quasi-stellar radio sources") are the extreme members of a family, the **active galactic nuclei** (AGN): centres of galaxies whose light does not come from stars. This page shows why the source must be a giant black hole that swallows gas, and why objects that look very different may be the same thing seen from different sides.

## How bright and how small

**Brightness.** 3C 273 has apparent visual magnitude about $12.9$ and redshift $0.158$. In a standard cosmological model with a Hubble constant of $70\unit{km\,s^{-1}\,Mpc^{-1}}$, its distance for the purpose of brightness is $755\unit{Mpc}$. The absolute magnitude is $12.9-5\log_{10}(7.55\times10^8/10) = -26.5$. The Sun has $+4.8$, so in visible light the quasar equals $10^{0.4\times31.3} = 3\times10^{12}$ Suns.

**Size.** Many AGN vary strongly in days, and some in hours. This limits their size. Suppose that the whole surface of a source of size $\ell$ brightens at the same instant. Light from its far side reaches us later than light from its near side by about $\ell/c$, where $c$ is the speed of light, so any flash is smeared over this time. A source that changes a good deal within a time $\Delta t$, and is not moving relativistically towards us, must therefore satisfy

$$
\ell\lesssim c\,\Delta t .
$$

For one day this is $173$ astronomical units, a few times the size of the solar system. The light of many galaxies comes from there.

**Mass.** Gas around the source must not be blown away by its light. For ionized hydrogen in a steady spherical flow the limit is the *Eddington luminosity*, $1.26\times10^{31}\unit W$ per solar mass (derived under *accretion*). A luminosity $L = 10^{39}\unit W$, typical of a quasar, then requires

$$
M\gtrsim\frac{10^{39}}{1.26\times10^{31}}\,M_\odot = 8\times10^7\,M_\odot .
$$

**Fuel.** If gas arrives at a rate $\dot M$ and a fraction $\eta$ of its rest energy is radiated, $L = \eta\dot Mc^2$. With $\eta = 0.1$, usual for gas spiralling into a black hole, $\dot M = 1.8\,M_\odot$ per year. Nuclear fusion, with $\eta = 0.007$, would need $25\,M_\odot$ per year and would pile up billions of solar masses of ash within the tiny source in $10^8$ years.

A hundred million Suns within a few times the size of the solar system, with an efficiency beyond that of fusion: only a **supermassive black hole** fed by a disk of gas satisfies all of this easily. Its Schwarzschild radius $2GM/c^2$ is $2\unit{AU}$ for $10^8\,M_\odot$, well within the limit of size.

## The parts

The spectrum of an AGN reaches from radio waves to X-rays, and in some cases to gamma rays, because several components shine at once.

- The **accretion disk** gives the ultraviolet and blue light. A hot gas near it adds X-rays.
- **Broad-line clouds**, light-days to light-months away (about 150 light-days in 3C 273), are lit by the disk. They move at thousands of $\mathrm{km/s}$, so their emission lines are smeared out by the Doppler effect.
- A **dusty torus**, of roughly parsec size, surrounds the equator. It absorbs light and radiates infrared. "Torus" is a convenient word. The real structure is probably clumpy and changing.
- **Narrow-line clouds**, hundreds of parsecs out and beyond, move at a few hundred $\mathrm{km/s}$.
- In a minority, about one in ten of the luminous ones, two strong opposite **jets** of fast particles in a magnetic field shine by *synchrotron emission* in radio waves, in some sources far beyond the galaxy.

![Left: schematic side view of an active nucleus. The observer decides what is seen: along the jet a blazar (A), over the edge of the torus both kinds of lines (B), through the torus only the narrow lines (C). Right: apparent speed of a blob in the jet across the sky, computed for two true speeds. Near the line of sight it exceeds the speed of light many times](../../../figures/astrophysics/galaxies/agn-unified-model.svg)

## One object, many names

Observers found classes before they understood them. *Seyfert galaxies*, described by Carl Seyfert in 1943, are nearby spirals with a bright nucleus. **Type 1** shows broad and narrow lines, **type 2** only narrow ones. *Quasars* are the same with a nucleus that outshines its galaxy. *Radio galaxies* are mostly ellipticals, many with great radio lobes. *Blazars* are strongly variable, polarized and rich in gamma rays.

The **unified model** explains much of this by direction. Over the edge of the torus we see the disk and the broad-line clouds: type 1. Through the torus these are hidden: type 2. When a jet points almost at us, it outshines everything else: a blazar. A strong argument came in 1985, when Robert Antonucci and Joseph Miller found broad lines in the *polarized* light of the type 2 galaxy NGC 1068. The hidden region was seen by reflection, as in a mirror, from gas above the torus.

**Example: counting angles.** If tori leave open a double cone of half-angle $\psi$ and axes point at random, the fraction of nuclei seen as type 1 is the fraction of the sphere covered by the two cones, $1-\cos\psi$. Equal numbers of both types would mean $\cos\psi = \tfrac12$, $\psi = 60^\circ$. Direction is not everything, however. The luminosity, the rate of accretion and the presence of jets differ in truth and not only in appearance.

## Faster than light?

Radio telescopes see blobs in some jets move across the sky at several times the speed of light. This is an effect of perspective. Let a blob move at speed $v = \beta c$ at an angle $\theta$ to the line of sight. In a time $\Delta t$ it moves $v\Delta t\sin\theta$ across the sky and $v\Delta t\cos\theta$ towards us. Light sent at the end has a shorter way to go, so we receive the two signals separated by only

$$
\Delta t_\text{obs} = \Delta t-\frac{v\Delta t\cos\theta}{c} = \Delta t\,(1-\beta\cos\theta).
$$

The apparent speed across the sky, in units of $c$, is

$$
\beta_\text{app} = \frac{\beta\sin\theta}{1-\beta\cos\theta} .
$$

Set its derivative with respect to $\theta$ to zero: $\cos\theta(1-\beta\cos\theta) = \beta\sin^2\theta$, so $\cos\theta = \beta$. There $\sin\theta = 1/\gamma$, with $\gamma = (1-\beta^2)^{-1/2}$, and

$$
\beta_\text{app,max} = \frac{\beta/\gamma}{1-\beta^2} = \beta\gamma .
$$

For $\beta = 0.99$, $\gamma = 7.1$ and the greatest value is $7.0$, at $\theta = 8^\circ$. Conversely, an observed $\beta_\text{app}$ proves that $\gamma\ge\sqrt{1+\beta_\text{app}^2}$. (At cosmological distances $\Delta t_\text{obs}$ is stretched by $1+z$ in addition, which must be corrected first.) **Limits:** for $\theta = 90^\circ$, $\beta_\text{app} = \beta$; for slow motion $\beta_\text{app}\approx\beta\sin\theta$, ordinary projection.

The same motion concentrates the light forwards. Frequencies are multiplied by the Doppler factor $\delta = 1/[\gamma(1-\beta\cos\theta)]$, and the flux by a high power of it, about $\delta^3$ to $\delta^4$. At $\theta = 10^\circ$ and $\beta = 0.99$ the approaching jet has $\delta = 5.6$, and with $\delta^3$ it looks $5\times10^5$ times brighter than its receding twin. That is why many jets appear one-sided, and why blazars, though rare, are the most common identified gamma-ray sources outside our Galaxy. It also shortens variations, so the simple limit $c\,\Delta t$ does not apply to them.

## Weighing the engine

The black hole dominates the motions of stars only within about $GM/\sigma^2$, with $\sigma$ the velocity spread of the surrounding stars, as estimated in [galactic dynamics](galactic-dynamics.md). For $10^8\,M_\odot$ and $200\unit{km/s}$ this is $11\unit{pc}$, too small to resolve in distant galaxies. In type 1 nuclei time replaces angle. When the disk flickers, the broad lines follow with a delay $\tau$, the time light needs to reach the clouds. This is **reverberation mapping**. The clouds are at $R\approx c\tau$, and if they are bound by gravity,

$$
M = f\,\frac{c\tau\,(\Delta v)^2}{G},
$$

where $\Delta v$ is the velocity from the line width and $f$ a factor of order one that depends on the unknown geometry.

**Example.** $\tau = 20$ days and $\Delta v = 3000\unit{km/s}$ give $R = 5.2\times10^{14}\unit m = 3500\unit{AU}$ and $M = 3.5\times10^7f\,M_\odot$. **Dimensions:** $\mathrm{m\,(m/s)^2/(m^3\,kg^{-1}\,s^{-2})} = \mathrm{kg}$.

Such masses, and those of quiet black holes in nearby galaxies, rise steeply with $\sigma$ of the central stars, although these lie far outside the hole's reach. This suggests that hole and galaxy grew together. Energy is certainly available. A hole of $10^8\,M_\odot$ released about $0.1Mc^2$ while growing. That is some 450 times $M_\text{b}\sigma^2$ for a surrounding bulge of $M_\text{b} = 5\times10^{10}\,M_\odot$ and $\sigma = 200\unit{km/s}$. Even a small part of it, given to the gas, could stop star formation. How much really happens is an active question.

## Common mistakes and limits

- **"Every galaxy with a black hole is active."** Most large galaxies have one, and most are starved. Our own, with $4\times10^6\,M_\odot$, shines at a tiny fraction of its Eddington limit.
- **"Quasars are still common."** Luminous quasars were most numerous roughly 10 billion years ago. The nearby quiet black holes are, in part, their remains.
- **"The redshift is the speed of the gas."** It is mostly cosmic expansion. Motion in the nucleus shows in the *width* of the lines.
- **"Superluminal motion breaks relativity."** Nothing overtakes light. The blob nearly keeps up with its own light.
- **Taking $c\,\Delta t$ as the size.** It is an upper limit, for the part that varies.
- **Limits.** The Eddington argument assumes a steady spherical flow. The unified model is a frame, not a law, and some type 2 nuclei seem to lack broad-line clouds altogether.

## Connections

The motions of stars and gas near a centre come from [galactic dynamics](galactic-dynamics.md). *Accretion* derives the disk's temperature, efficiency and Eddington limit, *astrophysical black holes* the orbits that set $\eta$. The two-humped spectrum of blazars is due, at least in many cases, to synchrotron light and *inverse Compton scattering*. Blazar jets are also a likely source of some *astrophysical neutrinos*.
