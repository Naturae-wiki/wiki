---
id: climate-science/climate-system-and-forcing/planetary-albedo
title: "Planetary albedo"
summary: "The fraction of sunlight Earth reflects, the contributions of clouds, ice, land and ocean, and how albedo is measured from space."
prerequisites: [geophysics/climate-and-energy/earths-radiative-balance]
tags: [albedo, radiation, clouds, satellites, energy-balance]
aliases: ["Albedo planetaria", "Albedo terrestre", "Albedo di Bond"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Albedo"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Albedo"
    license: "CC-BY-SA-4.0"
    note: "Definition, table of sample albedos (drawn in the figure), snow 0.2 to 0.9, water at low sun, half of Earth cloudy, earthshine dimming 1998-2017."
  - title: "Earth's energy budget"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Earth%27s_energy_budget"
    license: "CC-BY-SA-4.0"
    note: "About 340 W/m2 incoming, 77 reflected by clouds and atmosphere, 23 by the surface, 240 absorbed; imbalance 0.90 W/m2 in 2005-2019."
  - title: "Clouds and the Earth's Radiant Energy System"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Clouds_and_the_Earth%27s_Radiant_Energy_System"
    license: "CC-BY-SA-4.0"
    note: "Channels of the radiometers, launches, scan modes, angular models, 0.9% accuracy of the shortwave channel, anchoring to ocean heat data."
  - title: "Cloud albedo"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cloud_albedo"
    license: "CC-BY-SA-4.0"
    note: "Clouds account for about half of Earth's albedo; cloud albedo from under 10% to over 90%, dependence on water content, thickness and droplet size."
---

Seen from space, the Earth is a dark blue ball streaked with white. The dark parts, mostly ocean, absorb nearly all the sunlight that reaches them. The white parts, mostly clouds and ice, send much of it back. Added together over the whole planet and the whole year, about 30 of every 100 units of sunlight return to space without warming anything. This fraction is the **planetary albedo**.

It matters because reflected light takes no part in heating. In [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md) the albedo is one of the few numbers that fix the temperature of the planet, and it is one that the climate itself can change.

## Definition

The **albedo** of a surface is the ratio of the reflected flux to the incident flux, both in $\mathrm{W/m^2}$, summed over all directions of reflection. It is a pure number between 0 and 1. Unless a wavelength is named, it refers to the whole solar spectrum. For the planet we count the light that leaves the top of the atmosphere:

$$
\alpha=\frac{\int F_\uparrow\,\dd A}{\int F_\downarrow\,\dd A},
$$

where $F_\downarrow$ is the sunlight arriving on each unit of horizontal area, $F_\uparrow$ the reflected sunlight leaving, and the integrals run over the globe. This is also called the **Bond albedo**. If each region $i$, with area fraction $a_i$, receives $F_i$ and has local albedo $\alpha_i=F_{\uparrow i}/F_i$, then

$$
\alpha=\frac{\sum_i a_iF_i\,\alpha_i}{\sum_i a_iF_i}.
$$

The albedo of the Earth is therefore an average *weighted by sunlight*, not by area. The caps poleward of $70^\circ$ cover $6.0\,\%$ of the globe, but an integration of the insolation over the year gives them only $3.3\,\%$ of the sunlight. Bright polar ice counts for about half of what its area suggests.

## Who does the reflecting

Averaged over the globe and over several years, about $340\unit{W/m^2}$ arrive. About $77$ are reflected by clouds and the atmosphere and about $23$ by the surface, so

$$
\alpha\approx\frac{77+23}{340}=0.29,
$$

usually rounded to $0.3$. Roughly three quarters of the reflection takes place above the ground.

**Clouds** account for about half of the planetary albedo. Their droplets scatter visible light many times and absorb little of it, so a thick cloud looks white. Reflection grows with the amount of condensed water and, for a given amount, with smaller droplets, which have more surface. Single clouds range from less than $0.1$, for thin veils, to more than $0.9$.

**The surface** varies widely, as the figure shows. Open ocean reflects about $0.06$, forests $0.08$ to $0.18$, grass $0.25$, desert sand $0.40$. Fresh snow reaches $0.8$ to $0.9$, but melting snow falls to about $0.4$ and dirty snow to about $0.2$. Water changes most with the height of the Sun: it reflects very little when the Sun is high and much more at grazing incidence.

**Air and aerosols** scatter light too, which is why the clear sky is bright.

![Typical albedos of natural surfaces, from the table of the source; bars show ranges and points single values. The dashed line is the planetary albedo of about 0.30. Most of the surface lies well below it, and clouds make up the difference.](../../../figures/climate-science/climate-system-and-forcing/surface-albedos.svg)

## A layer above a surface

Why does a bright surface count for less when seen from space? Let the atmosphere, clouds included, reflect a fraction $r$ and transmit a fraction $t$ of the light falling on it from either side; the rest is absorbed. Below it is a surface of albedo $\alpha_s$. Suppose that all light is diffuse, and that $r$ and $t$ are the same at each passage.

Of one unit of sunlight, $r$ is reflected at once and $t$ reaches the ground. There $t\alpha_s$ is reflected, and $t^2\alpha_s$ escapes. The remaining upward light is partly sent back down, giving $t\alpha_sr$ at the ground, and the cycle repeats. Each further round multiplies the contribution by $\alpha_sr$, so

$$
\alpha=r+t^2\alpha_s\left[1+\alpha_sr+(\alpha_sr)^2+\dots\right]=r+\frac{t^2\alpha_s}{1-\alpha_sr}.
$$

With $r=0.23$, $t=0.55$ and $\alpha_s=0.13$, values close to the global mean, the surface term is $0.3025\times0.13/0.970\approx0.041$, so $\alpha\approx0.27$. This is somewhat lower than the $0.29$ of the budget. The model overstates the loss on the way up: light that has already crossed the air has lost the wavelengths that air absorbs best, so more than a fraction $t$ gets out. The lesson survives. Here a surface change of $0.10$ alters the planetary value by only $0.03$ to $0.05$, because the atmosphere screens it.

*Limits.* For $\alpha_s=0$ the result is $r$. With no atmosphere, $r=0$ and $t=1$, it is $\alpha_s$.

## What a change of albedo does

The effective temperature of the planet is $T_\text{e}=[(1-\alpha)S/4\sigma]^{1/4}$, with $S$ the solar constant and $\sigma$ the Stefan–Boltzmann constant. Taking the logarithm and differentiating,

$$
\frac{\dd T_\text{e}}{\dd\alpha}=-\frac{T_\text{e}}{4(1-\alpha)}.
$$

With $T_\text{e}=255\unit{K}$ and $\alpha=0.30$ this is $-91\unit{K}$ per unit of albedo.

**Worked example 1.** Raise $\alpha$ from $0.30$ to $0.31$. Absorbed sunlight falls by $0.01\times340=3.4\unit{W/m^2}$, and $T_\text{e}$ by $0.9\unit{K}$, before any feedback. For comparison, doubling carbon dioxide gives a [radiative forcing](radiative-forcing.md) of about $3.7\unit{W/m^2}$. One hundredth of albedo is therefore a large quantity in climate.

**Worked example 2.** If clouds supply half of the albedo, removing them while changing nothing else would leave about $0.15$, and the planet would absorb about $51\unit{W/m^2}$ more. Let the covered fraction be $f$ and the clear planet have $\alpha_0=0.15$. From $\alpha=f\alpha_c+(1-f)\alpha_0$ the mean albedo of cloudy regions is

$$
\alpha_c=\alpha_0+\frac{\alpha-\alpha_0}{f}\approx0.45\ \text{ for } f=0.5,\qquad 0.38\ \text{ for } f=\tfrac23 .
$$

Both lie within the observed range for single clouds. The estimate is not the full effect of clouds, which also trap infrared; the balance of the two is treated in [cloud feedbacks](../feedbacks-and-sensitivity/cloud-feedbacks.md).

## Measuring it from space

A satellite radiometer does not measure a flux. It looks in one direction and records a **radiance** $L$, the power per unit area and per unit solid angle, in $\mathrm{W\,m^{-2}\,sr^{-1}}$. If the scene reflected equally in all directions, the flux would be

$$
F_\uparrow=\int L\cos\theta\,\dd\Omega=2\pi L\int_0^{\pi/2}\cos\theta\sin\theta\,\dd\theta=\pi L .
$$

Real scenes do not. The sea has a bright glint, and clouds have lit and shaded sides. One therefore writes $F_\uparrow=\pi L/R$, where the factor $R$ depends on the type of scene and on the angles of the Sun and of the view. It is found by observing similar scenes from many directions.

The CERES instruments, first launched in 1997 and carried by several satellites since, measure reflected sunlight between $0.2$ and $5$ micrometres in one channel, the total radiation in another, and the infrared window in a third. Some were operated in a rotating scan precisely to build these angular models. Geostationary satellites fill in the hours between passes, since clouds change during the day.

**How accurate?** The stated accuracy of the shortwave channel is about $0.9\,\%$ (one standard deviation). On $100\unit{W/m^2}$ of reflected light this is $0.9\unit{W/m^2}$, as large as the whole energy imbalance of the Earth, $0.90\pm0.15\unit{W/m^2}$ for 2005–2019. Satellites follow *changes* much better than absolute values, and the absolute imbalance is tied to measurements of [ocean heat uptake](../carbon-ocean-and-cryosphere/ocean-heat-uptake.md).

An independent method observes **earthshine**, sunlight reflected by the Earth onto the dark part of the Moon. A study published in 2021 found a dimming of about $0.5\,\%$ between 1998 and 2017, that is about $0.5\unit{W/m^2}$ less reflected light. Whether this is a lasting trend or a fluctuation was left open by that record.

## Common mistakes

- **Averaging by area.** Weights must include sunlight, otherwise polar ice counts too much.
- **Confusing surface albedo with planetary albedo.** The first refers to the ground, the second to the top of the atmosphere.
- **Treating the albedo of a material as a constant.** It depends on wavelength, on the angle of the Sun, and on wetness, age and dirt.
- **Assuming that brighter always means colder locally.** Deserts are bright and hot, since they receive much sunlight under a clear sky.

## Where it leads

When warming melts snow and ice, the surface darkens and absorbs more: the [ice–albedo feedback](../feedbacks-and-sensitivity/ice-albedo-feedback.md). Particles in the air reflect light directly and brighten clouds, as described in [aerosols and climate](aerosols-and-climate.md).
