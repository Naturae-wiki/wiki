---
id: climate-science/climate-system-and-forcing/aerosols-and-climate
title: "Aerosols and climate"
summary: "Sulfate, black carbon, dust and sea salt aerosols, their scattering and absorption of sunlight, and the direct aerosol forcing."
prerequisites: [climate-science/climate-system-and-forcing/radiative-forcing, geophysics/atmosphere-and-ocean/cloud-physics]
tags: [climate, aerosols, sulfate, black-carbon, scattering]
aliases: [aerosol atmosferici e clima, effetto diretto degli aerosol]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Particulates"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Particulates"
    license: "CC-BY-SA-4.0"
    note: "Aerosol types, removal in weeks, single-scattering albedo 1 for sea salt and 0.23 for soot, effect of surface albedo, black carbon +0.71 (0.08-1.27) W/m2, cooling 0.1-0.7 C."
  - title: "Global dimming"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Global_dimming"
    license: "CC-BY-SA-4.0"
    note: "Dimming until the 1980s and partial reversal; best estimate 0.5 C of cooling (IPCC 2021), black carbon about 0.1 C of warming."
---

On a hazy day the Sun looks pale and distant hills fade into white. The haze is made of tiny particles, and the whiteness is sunlight that they have turned aside. Some of it goes back to space and never warms the ground. Particles from chimneys, fires, deserts and sea spray do this over the whole planet.

An **aerosol** is a suspension of fine solid or liquid particles in air. For the climate most aerosols act as a weak parasol, and those rich in soot act as a dark blanket that takes in sunlight. The balance is a cooling, which has hidden part of the warming caused by greenhouse gases. How large a part is one of the main open questions of climate science.

## The main types

- **Sulfate.** Burning coal and oil that contain sulfur releases sulfur dioxide, which turns into sulfuric acid and its salts. Volcanoes and marine plankton are natural sources. Sulfate particles scatter sunlight and hardly absorb it.
- **Black carbon.** The dark part of soot, from the incomplete burning of fuels and vegetation. It absorbs strongly. It is emitted together with organic particles, which mostly scatter.
- **Mineral dust.** Raised by wind in deserts. The particles are often larger than a micrometre, absorb some sunlight, and also act on infrared.
- **Sea salt.** Left by drying spray. It scatters and practically does not absorb.

Sulfate forms in the air from a gas and is called *secondary*. Dust, salt and soot enter the air as particles and are *primary*.

## Why they stay where they are made

The smallest particles, below a micrometre, remain aloft for days to weeks and are removed mostly by rain. Large ones fall by themselves. With the Stokes law used in [cloud physics](../../geophysics/atmosphere-and-ocean/cloud-physics.md), a dust grain of density $2600\unit{kg/m^3}$ falls at

$$
v=\frac{2\rho gr^2}{9\eta}.
$$

With $\eta=1.75\times10^{-5}\unit{Pa\,s}$, a radius of $10$ micrometres gives $3.2\unit{cm/s}$, and the grain loses a kilometre in about nine hours. A radius of $1$ micrometre gives a speed a hundred times smaller, and a kilometre takes $36$ days, so rain usually arrives first.

A life of weeks is too short for the winds to mix the particles around the globe. Unlike carbon dioxide, aerosols are concentrated near and downwind of their sources, and their amount follows emissions almost at once. In the stratosphere there is no rain, and droplets from [large eruptions](../variability-and-natural-forcing/volcanic-eruptions-and-climate.md) can last up to two years.

## Optical properties

Three numbers describe a layer of aerosol at a given wavelength.

- The **optical depth** $\tau$: a vertical beam loses a fraction $1-e^{-\tau}$ on its way through, about $\tau$ if the layer is thin.
- The **single-scattering albedo** $\omega$: the fraction of the intercepted light that is scattered instead of absorbed. It is close to $1$ for sulfate and sea salt, and about $0.23$ for soot.
- The **upscatter fraction** $\beta$: the part of the scattered light that goes back upwards. Particles about as large as the wavelength scatter mostly forwards, so $\beta$ is well below one half.

For spheres of radius $r$ and density $\rho$, each intercepts light over an area $Q\pi r^2$, with $Q$ about $2$ when the particle is not much smaller than the wavelength. A mass $M$ per unit area contains $3M/(4\pi\rho r^3)$ particles, so

$$
\tau=\frac{3QM}{4\rho r}.
$$

Small particles are therefore far more effective per gram. If they are much smaller than the wavelength, however, $Q$ falls steeply, as in [Rayleigh scattering](../../electromagnetism/radiation/rayleigh-scattering.md). Sizes of a few tenths of a micrometre are the most effective at reflecting visible light.

## The direct forcing

Consider a thin layer over a surface of reflectivity $R$. Of the light falling on it, the layer reflects $\rho_a=\omega\beta\tau'$ and absorbs $\alpha_a=(1-\omega)\tau'$, where $\tau'$ is the depth along the slanted path. The rest, $t=1-\rho_a-\alpha_a$, goes on. Light can bounce many times between surface and layer, and the series sums to

$$
R'=\rho_a+\frac{t^2R}{1-\rho_aR}.
$$

Keep only first-order terms in $\rho_a$ and $\alpha_a$: $t^2\approx1-2\rho_a-2\alpha_a$ and $1/(1-\rho_aR)\approx1+\rho_aR$. Then

$$
R'-R\approx\rho_a(1-R)^2-2\alpha_aR .
$$

The first term is the parasol. The second is absorption, which counts twice because reflected light crosses the layer on the way up too.

Now average over the globe. For the Sun at zenith angle $\theta$ the flux on a horizontal area is $S\cos\theta$, but the path is longer, $\tau'=\tau/\cos\theta$. The cosines cancel, and each sunlit place contributes $S\tau$. Half the Earth is sunlit, so the average is $S\tau/2$. Air above the layer transmits a fraction $T_a$ each way, and we neglect the effect where clouds, covering a fraction $A_c$, lie above it. The [radiative forcing](radiative-forcing.md) is

$$
\Delta F=-\frac S2\,T_a^2(1-A_c)\,\tau\left[\omega\beta(1-R)^2-2(1-\omega)R\right].
$$

The formula assumes a thin layer, one effective wavelength and a $\beta$ that does not depend on the Sun's height. It serves for estimates.

**The sign depends on what lies below.** The bracket vanishes when

$$
\omega_c=\frac{2R}{2R+\beta(1-R)^2}.
$$

With $\beta=0.2$, a dark sea with $R=0.05$ gives $\omega_c=0.36$, so nearly any natural mixture cools. Over snow with $R=0.8$, $\omega_c=0.995$, and a slight trace of soot is enough to warm. The same smoke can cool over the ocean and warm over ice or above a bright cloud.

![Direct forcing per unit optical depth against the reflectivity of the surface, computed with the formula of the text for four single-scattering albedos: bright particles cool, dark ones warm, and mixtures change sign](../../../figures/climate-science/climate-system-and-forcing/direct-forcing-surface-albedo.svg)

## Worked example

Take assumed but reasonable values for particles of human origin: $\tau=0.02$ as a global mean, $\omega=0.95$, $\beta=0.2$, $R=0.15$, $T_a=0.76$, $A_c=0.6$, with $S=1361\unit{W/m^2}$. The factor in front is $680\times0.578\times0.4\times0.02=3.14\unit{W/m^2}$. The bracket is $0.137-0.015=0.122$. Hence $\Delta F\approx-0.38\unit{W/m^2}$.

The assessed effective forcing from the direct interaction with radiation is $-0.3\unit{W/m^2}$ for 1750-2014, with a range from $-0.6$ to $0.0$ ([IPCC, 2021](https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-7/)). The estimate has the right size, and the inputs could easily move it by half.

How much material is this? For sulfate-like spheres with $r=0.2$ micrometres and $\rho=1700\unit{kg/m^3}$, $\tau=0.02$ requires $M=4\rho r\tau/(3Q)=4.5\unit{mg/m^2}$. Over the whole Earth that is about $2.3$ million tonnes, less than a millionth of the mass of the carbon dioxide in the air.

## What is known, and how well

The total aerosol forcing, including the [effect on clouds](aerosol-cloud-interactions.md), was assessed at $-1.3\unit{W/m^2}$ for 1750-2014, with a range from $-2.0$ to $-0.6$. The clouds account for the larger part. That aerosols cool overall is well established. The IPCC's best estimate in 2021 was about $0.5\unit{K}$ of hidden warming, and models range from $0.1$ to $0.7\unit{K}$.

Black carbon is less certain. A 2013 study gave a direct forcing of $+0.71\unit{W/m^2}$ for 1750-2005, with bounds of $0.08$ and $1.27$, while the IPCC's estimate of 2007 was $0.34\pm0.25$. Soot also heats the air around it, which can thin or thicken clouds, and darkens snow.

Aerosols are observed from satellites, from networks of sun photometers that measure $\tau$ on the ground, and from aircraft. The hard part is not today's amount but that of 1750, and the split between natural and human particles. Sunlight reaching the ground decreased from the 1950s to the 1980s, *global dimming*, and has partly recovered since, as sulfur emissions fell in many regions.

## Common mistakes

- **"Aerosols cool."** The sum does; soot generally warms.
- **Confusing dimming at the ground with forcing.** An absorbing layer darkens the surface while the planet as a whole gains energy.
- **Treating the masking as permanent.** When emissions stop, the particles disappear within weeks, and carbon dioxide does not.
