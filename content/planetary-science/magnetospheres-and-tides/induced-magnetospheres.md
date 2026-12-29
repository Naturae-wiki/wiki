---
id: planetary-science/magnetospheres-and-tides/induced-magnetospheres
title: Induced magnetospheres of Venus, Mars and comets
summary: How the solar wind meets a body with no magnetic field of its own but an electrically conducting ionosphere, piles its magnetic field up in front of it, drapes it into a tail, and strips away ions from the upper atmosphere.
prerequisites: [plasma-physics/fusion-and-space-plasmas/solar-wind]
tags: [planetary-science, space-plasma, magnetospheres, venus, mars, comets]
aliases: [magnetosfera indotta]
references:
  - title: "Ranking the drivers of the Venusian bow shock and ion composition boundary locations"
    author: "Garnier, Persson, Bergman et al."
    url: https://arxiv.org/abs/2607.27866
    license: CC-BY-4.0
    note: Checked that Venus has an induced magnetosphere with a bow shock and ion composition boundary, that EUV and mass loading enlarge the obstacle, and that Mars crustal fields shift its bow shock.
  - title: "The Structure and Composition of the Sun (Astronomy 2e, 15.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Took the solar wind speed of about 400 km/s and the mass loss of 1 to 2 million tonnes per second used to estimate the wind density.
  - title: "Solar wind interaction with a comet: evolution, variability, and implication"
    author: "Götz, Deca, Mandt and Volwerk"
    url: https://arxiv.org/abs/2211.04887
    license: CC-BY-4.0
    note: Checked that ionised coma gas mass-loads the solar wind, and that comets form an induced cometosphere with a bow shock, field draping, a magnetotail and a diamagnetic cavity.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Earth holds off the solar wind with its own magnetic field, many Earth radii out. Venus and Mars have no global field today, yet the wind does not simply crash into their atmospheres. The top of each atmosphere is ionised by solar ultraviolet light, and an ionised gas conducts electricity. When the magnetised wind arrives, currents flow in that conducting layer and generate a field that opposes the change, just as eddy currents in a metal plate resist a moving magnet. The interplanetary field is stopped, piles up on the dayside and wraps around the planet like a wet cloth thrown over a pole, trailing behind it in a two-lobed tail. The result is an obstacle shaped like a magnetosphere but made entirely of borrowed field: an **induced magnetosphere**. Comets build a similar obstacle out of gas evaporated from their nuclei.

## The regions of the interaction

Moving inward from the Sun, the wind first meets a **bow shock**, a standing fast magnetosonic shock where the supersonic flow slows, heats and turns aside. Behind it lies the **magnetosheath** of shocked, compressed plasma. Closer in, the field strength rises in the **magnetic pile-up region**, and the solar wind protons give way to heavy planetary ions such as oxygen at a boundary that observers call the ion composition boundary or induced magnetospheric boundary. Lowest of all, on the dayside, the **ionopause** separates magnetised sheath plasma from the dense, cold ionosphere. Behind the planet the draped field forms two lobes of opposite direction with a current sheet between them.

![Schematic of an induced magnetosphere, not to scale. The solar wind flows from the left carrying vertical interplanetary field lines. Behind a dashed bow shock the lines slow and crowd together in a pile-up region in front of the planet's ionosphere, then wrap around it and are stretched into a long tail in which the field points in opposite directions above and below a central current sheet.](../../../figures/planetary-science/magnetospheres-and-tides/induced-magnetosphere-draping.svg)

## Why the field cannot get in

In the solar wind the magnetic field is frozen into the plasma, because the wind is an excellent conductor on large scales. In the frame of the planet the moving field carries a motional electric field $\vec E = -\vec v \times \vec B$, with $v$ the flow speed and $B$ the interplanetary field. This field drives currents in the ionosphere. By Faraday's law and Lenz's rule these currents create a field that cancels the imposed one inside the conductor, so the external field is excluded from the ionosphere and pressed against its top.

How long can a conductor keep the field out? A field diffuses into a medium of conductivity $\sigma$ over a length $L$ in a time

$$
\tau = \mu_0\,\sigma\,L^2,
$$

which follows from combining Ohm's law, $\vec J = \sigma \vec E$, with Faraday's and Ampère's laws to obtain a diffusion equation $\partial \vec B/\partial t = (\mu_0\sigma)^{-1}\nabla^2\vec B$. An ionosphere hundreds of kilometres thick with a high conductivity has a diffusion time long compared with the time the wind takes to flow past the planet, so the field drapes around rather than soaking through. When the ionosphere is weak, at night or when the wind pressure is very high, the field does penetrate and is found inside the ionosphere itself.

## Pressure balance at the obstacle

The position of the ionopause follows from a balance of pressures. Far upstream the wind carries momentum flux $\rho v^2$, where $\rho$ is its mass density. In the pile-up region the flow has been brought nearly to rest and this momentum flux has been converted into magnetic pressure $B^2/2\mu_0$. At the ionopause that magnetic pressure is held by the thermal pressure of the ionospheric plasma, $p = n k_B (T_e + T_i)$ for electrons and ions of density $n$:

$$
\rho v^2 \simeq \frac{B_\text{pile-up}^2}{2\mu_0} \simeq n k_B (T_e + T_i).
$$

The factor in front of $\rho v^2$ is close to one at the subsolar point and drops away from it; we take it as one for an estimate.

## Worked example: the pile-up field at Venus and Mars

The Sun loses about 1 to 2 million tonnes of solar wind per second at about $400\unit{km/s}$. Taking $\dot M = 1.5\times10^9\unit{kg/s}$ spread over a sphere of radius $r$, the proton number density is $n = \dot M / (4\pi r^2 m_p v)$. At $1\unit{au}$ this gives $8\times10^6\unit{m^{-3}}$, or $8\unit{cm^{-3}}$, and it falls as $1/r^2$.

```python
import numpy as np
mp, mu0, au, kB = 1.6726e-27, 4e-7 * np.pi, 1.496e11, 1.381e-23
Mdot, v = 1.5e9, 4.0e5                       # kg/s, m/s
for name, a in [("Venus", 0.723), ("Mars", 1.524)]:
    n = Mdot / (4 * np.pi * (a * au)**2 * mp * v)
    P = n * mp * v**2                         # dynamic pressure, Pa
    B = np.sqrt(2 * mu0 * P)                  # pile-up field, T
    print(f"{name}: n = {n/1e6:.1f} cm^-3, rho v^2 = {P*1e9:.1f} nPa, B = {B*1e9:.0f} nT")
```

```output
Venus: n = 15.3 cm^-3, rho v^2 = 4.1 nPa, B = 101 nT
Mars: n = 3.4 cm^-3, rho v^2 = 0.9 nPa, B = 48 nT
```

The upstream interplanetary field is only a few nanotesla, so the pile-up region has a field ten or more times stronger than the wind that brought it. To hold off $4.1\unit{nPa}$ at Venus with electrons and ions each at an assumed $5000\unit{K}$, the ionosphere needs $n = 4.1\times10^{-9}/(1.381\times10^{-23}\times 10^4) \approx 3\times10^{10}\unit{m^{-3}}$, that is $3\times10^4\unit{cm^{-3}}$ at the ionopause. These temperatures are illustrative; the point is that a dayside ionosphere easily reaches such densities a few hundred kilometres up, whereas at the lower pressure of Mars the balance sits in thinner plasma.

## Checks and limits

The units check: $\rho v^2$ in $\mathrm{kg\,m^{-1}\,s^{-2}} = \mathrm{Pa}$, and $B^2/2\mu_0$ in $\mathrm{T^2\,A/(T\,m)} = \mathrm{Pa}$. If the ionosphere vanished, $\sigma \to 0$ and $\tau \to 0$: the field would pass straight through and the wind would strike the neutral atmosphere, as it does at the airless Moon, which absorbs the wind on its dayside and leaves a plasma wake behind. In the opposite limit of a strong intrinsic field, the obstacle moves far out and becomes an ordinary magnetosphere. Mars sits between the cases in places: patches of magnetised crust in its southern hemisphere add local mini-magnetospheres, and they measurably shift its boundaries.

## Mass loading and comets

The upper atmosphere also extends above the ionopause as a neutral exosphere. Its atoms are ionised by sunlight or charge exchange, feel the motional electric field and are accelerated, picking up the speed of the flow. Each new ion adds mass to the wind and slows it, a process called **mass loading**, and ions picked up this way escape from the planet. This is one of the routes by which Venus and Mars lose water and oxygen, and because ultraviolet flux controls ionisation, the boundaries swell at solar maximum.

A comet near the Sun is almost entirely mass loading. Its nucleus is kilometres across, but its gas spreads over a vast volume. Ionised cometary molecules slow the wind gradually, so a bow shock forms far from the nucleus, the field piles up and drapes, and the draped field forms a magnetotail along the ion tail. Close to the nucleus the outflowing gas can keep the field out entirely, leaving a field-free cavity.

## Common misconceptions

An induced magnetosphere does not mean the planet has a weak dynamo; the field is interplanetary, and its direction flips whenever the interplanetary field does. Nor does the lack of a field leave the atmosphere defenceless in a simple sense: the ionosphere still stands off the bulk of the wind, and whether magnetised planets lose atmosphere more slowly is debated. Finally, the field does not have to be strong to be stopped; what matters is the conductivity of the obstacle.

## Connections

This page applies the [solar wind](../../plasma-physics/fusion-and-space-plasmas/solar-wind.md) properties directly and contrasts with intrinsic [planetary magnetospheres](../../plasma-physics/fusion-and-space-plasmas/planetary-magnetospheres.md). The page *Planetary dynamos across the solar system* explains why Venus and Mars lack a field today, and the page [planetary aurorae](planetary-aurorae.md) describes how fields guide particles into atmospheres to make them glow.
