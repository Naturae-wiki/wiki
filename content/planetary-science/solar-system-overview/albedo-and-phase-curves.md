---
id: planetary-science/solar-system-overview/albedo-and-phase-curves
title: Albedo and phase curves of planetary bodies
summary: The difference between Bond and geometric albedo, how the brightness of a body changes with the angle between Sun and observer, and how that phase curve links the two albedos and reveals the nature of a surface.
prerequisites: [planetary-science/solar-system-overview/planetary-equilibrium-temperature]
tags: [planetary-science, photometry, albedo]
aliases: [albedo geometrica, albedo di Bond, curva di fase]
references:
  - title: "Asteroids"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59866/index.cnxml
    license: CC-BY-4.0
    note: Checked the reflectivities of dark C-type asteroids (3 to 4%) and brighter S-type asteroids (about 15%) used in the worked example.
  - title: "Planetary Rings (and Enceladus)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m62178/index.cnxml
    license: CC-BY-4.0
    note: Checked the reflectivities of Saturn's rings (about 60%) and of the rings of Uranus and Neptune (about 5%).
  - title: "Enceladus and Jupiter as exoplanets: the opposition surge effect"
    author: Jones, Morris, Heng
    url: https://arxiv.org/abs/2502.14629
    license: CC-BY-4.0
    note: Checked reflected flux as geometric albedo times phase function, and the opposition surge from shadow hiding and coherent backscattering, narrower on solid surfaces.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

How bright a planet, moon or asteroid looks depends on three things: how big it is, how far it is from the Sun and from us, and how good its surface is at sending sunlight back. The last of these is the albedo, but there is more than one albedo, because "sending light back" can mean two different things. For the energy balance of a planet, what matters is the fraction of all incoming sunlight that leaves again in any direction. For a telescope, what matters is how much comes back towards the observer, usually measured when the body is fully lit. The two are linked by the **phase curve**, the way brightness changes as the angle between the Sun and the observer, seen from the body, opens up. The shape of that curve is itself a clue to what the surface is made of and how rough it is.

## Two albedos

Let a body of radius $R$ be lit by a solar flux $F$. The **Bond albedo** $A$ is the fraction of the total power intercepted, $\pi R^2 F$, that is scattered back into space over all directions and wavelengths. This is the albedo of the [equilibrium temperature](planetary-equilibrium-temperature.md) calculation, because what is not scattered is absorbed and must be re-radiated as heat.

The **geometric albedo** $p$ compares the body with an ideal reference. Look at the body at **phase angle** $\alpha = 0$, meaning the Sun is directly behind the observer and the whole visible face is lit. Now imagine a flat, perfectly white disc of the same radius, facing the Sun and scattering equally in all directions over the hemisphere it faces (a Lambert surface). The geometric albedo is the ratio of the body's brightness to that disc's brightness, both seen from the same distance. It can exceed 1 for a surface that throws light strongly back towards the Sun.

## The phase function and the phase integral

As the phase angle grows, less of the visible face is lit and the brightness falls. Write the body's brightness at phase angle $\alpha$ as its brightness at full phase times a **phase function** $\Phi(\alpha)$, with $\Phi(0) = 1$. The power scattered towards a distant observer at distance $\Delta$ per unit solid angle is proportional to $p\,\Phi(\alpha)$. Integrating over all directions around the body gives the total scattered power, and dividing by the intercepted power gives the Bond albedo. Using the symmetry of scattering about the Sun-body line, the solid-angle element for directions at angle $\alpha$ is $2\pi\sin\alpha\,\dd\alpha$, and the result is

$$
A = p\,q, \qquad q = 2\int_0^\pi \Phi(\alpha)\sin\alpha\,\dd\alpha.
$$

The number $q$ is the **phase integral**. It depends only on the shape of the phase curve, not on how bright the surface is.

## The Lambert sphere: a reference case worked out

The simplest model surface scatters every bit of light it receives, equally in all directions over its hemisphere. On a sphere of such material, a surface element whose normal makes angle $\theta$ with the direction to the Sun receives flux $F\cos\theta$, and its radiance, the same in all directions, is $F\cos\theta/\pi$. At full phase the observer looks along the Sun line, so the element is also seen at angle $\theta$ and presents a projected area $\cos\theta\,\dd S$. The flux reaching the observer is

$$
\frac{1}{\Delta^2}\int \frac{F\cos\theta}{\pi}\cos\theta\,\dd S = \frac{F}{\pi\Delta^2}\,2\pi R^2\int_0^{\pi/2}\cos^2\theta\sin\theta\,\dd\theta = \frac{2}{3}\,\frac{F R^2}{\Delta^2}.
$$

The flat white reference disc of the same radius, facing the Sun and the observer, gives $(F/\pi)\,\pi R^2/\Delta^2 = F R^2/\Delta^2$. So the geometric albedo of a perfectly white Lambert sphere is $p = 2/3$, even though it reflects all the light it receives. A longer integration over the lit and visible part of the sphere gives its phase function,

$$
\Phi(\alpha) = \frac{\sin\alpha + (\pi - \alpha)\cos\alpha}{\pi},
$$

plotted in the figure. Its phase integral can be computed numerically:

```python
import numpy as np
a = np.linspace(0, np.pi, 2001)
phi = (np.sin(a) + (np.pi - a) * np.cos(a)) / np.pi
q = 2 * np.trapezoid(phi * np.sin(a), a)
print(f'phase integral q = {q:.4f}')
print(f'Bond albedo of a white Lambert sphere = {2/3*q:.4f}')
```

```output
phase integral q = 1.5000
Bond albedo of a white Lambert sphere = 1.0000
```

The check closes: $A = pq = \tfrac23 \times \tfrac32 = 1$, as it must be for a surface that absorbs nothing. This is the cleanest demonstration that $p$ and $A$ measure different things.

![The phase function of a Lambert sphere falls smoothly from 1 at full phase to 0 at a phase angle of 180 degrees. A marked point at 90 degrees, the half-lit quarter phase, sits at one over pi, about 0.32 of the full-phase brightness or 1.24 magnitudes fainter.](../../../figures/planetary-science/solar-system-overview/lambert-phase-curve.svg)

## Real surfaces and what phase curves reveal

Real bodies depart from the Lambert curve in telling ways. Many airless, dark, rough bodies brighten sharply in the last few degrees before full phase, an **opposition surge**. Two effects contribute: near zero phase each grain hides its own shadow, and light scattered along time-reversed paths inside a porous surface adds coherently in the exact backward direction. A strong surge therefore points to a porous, shadowed regolith. Such surfaces have phase integrals well below $1.5$, because their light is concentrated backwards. Bodies with thick clouds, by contrast, scatter more evenly. Phase curves are measured by following a body's brightness over many nights as the geometry changes; for Jupiter and the bodies beyond it only small phase angles can be reached from Earth, so large-angle data come from spacecraft.

## A worked example: size from brightness

Two asteroids at the same distances from the Sun and the Earth, seen at the same phase angle, appear equally bright. One is a dark C-type, reflecting about $3.5\%$ of the light, the other an S-type reflecting about $15\%$. Brightness at full phase scales as $pR^2$, so equal brightness means

$$
\frac{R_C}{R_S} = \sqrt{\frac{p_S}{p_C}} = \sqrt{\frac{0.15}{0.035}} = 2.07.
$$

The dark asteroid is about twice as wide and, at equal density, nearly nine times as massive. This is why sizes estimated from visible brightness alone are uncertain by a factor of two or more unless the albedo is known, often from thermal infrared measurements, since a darker body absorbs more and glows more strongly in the infrared. The same reasoning explains how dark the rings of Uranus and Neptune, at about $5\%$, appear next to Saturn's icy rings at about $60\%$.

## Common misconceptions

Albedo is not simply "how white a surface looks". A high geometric albedo with a small phase integral can hide a modest Bond albedo, and using $p$ in place of $A$ in an energy balance biases the temperature. The phase angle is not the phase of a calendar: it is the Sun-body-observer angle, and Mercury and Venus can be seen at nearly any phase angle from Earth while the giant planets always appear nearly full. Finally, "albedo" without a wavelength is incomplete; a body can be bright in visible light and dark in the infrared.

## Connections

This page builds on the energy balance of the [planetary equilibrium temperature](planetary-equilibrium-temperature.md), which needs the Bond albedo. Later pages use the geometric albedo to turn brightness into size, for *asteroid spectral types and composition*, *near-Earth objects and the impact hazard* and the *large trans-Neptunian objects*, and the ring reflectivities appear in [planetary ring systems](../planetary-rings/planetary-ring-systems.md).
