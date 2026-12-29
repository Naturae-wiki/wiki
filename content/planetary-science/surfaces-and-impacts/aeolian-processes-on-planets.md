---
id: planetary-science/surfaces-and-impacts/aeolian-processes-on-planets
title: Aeolian processes on Mars, Venus and Titan
summary: How wind lifts and moves sand and dust on other worlds, and how gravity, air density and grain density set the wind needed to start transport and the size of the dunes it builds on Mars, Venus and Titan.
prerequisites: [geophysics/atmosphere-and-ocean/atmospheric-dynamics]
tags: [planetary-science, aeolian-processes, dunes, mars, venus, titan]
aliases: [processi eolici, dune planetarie, erosione eolica]
references:
  - title: "Water and Life on Mars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59856/index.cnxml
    license: CC-BY-4.0
    note: Checked the Martian surface pressure of 0.007 bar, the weak force of thin-air winds, planet-wide dust storms and yardangs.
  - title: "The Massive Atmosphere of Venus"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59840/index.cnxml
    license: CC-BY-4.0
    note: Checked the surface pressure of 90 bar, the temperature above 700 K and the calm surface winds of Venus.
  - title: "Titan and Triton"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59863/index.cnxml
    license: CC-BY-4.0
    note: Checked Titan's surface pressure of 1.6 bar, the surface density about four times Earth's and the surface temperature of 94 K.
  - title: "Selected Moons of the Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59999/index.cnxml
    license: CC-BY-4.0
    note: Titan's diameter and mass, used to compute its surface gravity.
  - title: "Physical and Orbital Data for the Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59998/index.cnxml
    license: CC-BY-4.0
    note: Surface gravities of Venus (0.90 of Earth's) and Mars (0.38), converted to 8.83 and 3.73 m/s^2.
  - title: "Searching for Life beyond Earth"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59990/index.cnxml
    license: CC-BY-4.0
    note: Checked that Cassini and Huygens imagery shows dunes on Titan made of organic particles settling from the haze.
  - title: "Dune"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Dune
    license: CC-BY-SA-4.0
    note: Checked saltation as grains skipping along the ground, creep driven by their impacts, and dunes on Mars and Titan.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Wind shapes the surfaces of every world with an atmosphere and loose grains. On Earth it builds desert dunes and carries dust across oceans; on Mars it raises storms that can hide the whole planet and carves rock into streamlined ridges; Titan, Saturn's largest moon, has fields of dunes made of material quite unlike terrestrial sand; and on Venus the dense air near the ground moves slowly but heavily. The physics is the same everywhere. A grain on the surface starts to move when the push of the wind beats its weight, and once moving it is carried a distance set by how quickly the air can bring it up to speed. Both depend on three things that differ hugely between worlds: the density of the air, the gravity, and the density of the grains. Comparing them explains why Martian winds must be fast to move sand at all, and why dunes come in different sizes on different worlds.

## Transport by wind

Grains move in three ways. The finest particles, dust, are lifted and held aloft by turbulence and travel in **suspension**, sometimes for long distances. Sand-sized grains move by **saltation**: they are lifted, accelerated by the wind and fall back in low arcs, and each impact can splash other grains into the air or nudge larger ones along the surface in **creep**. Saltation is the process that builds dunes and ripples and that abrades rock. Its key variable is not the wind speed at some height but the **friction velocity** $u_*$, defined from the shear stress $\tau$ that the wind exerts on the ground through $\tau = \rho_\text a u_*^2$, with $\rho_\text a$ the air density. Wind speed increases with height above the surface within the turbulent boundary layer that [atmospheric dynamics](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md) describes, and $u_*$ sets the scale of that profile.

## The threshold for moving a grain

Consider a grain of diameter $d$ and density $\rho_\text p$ resting on a bed. The aerodynamic force on it scales with the stress times its exposed area, $F_\text{aero}\sim\rho_\text a u_*^2 d^2$. Its weight minus buoyancy is $F_\text g\sim(\rho_\text p-\rho_\text a)\,g\,d^3$. Motion starts when the ratio of the two reaches a critical value, which defines the threshold friction velocity

$$
u_{*\text t} = A\sqrt{\frac{(\rho_\text p-\rho_\text a)\,g\,d}{\rho_\text a}},
$$

where $A$ is a dimensionless coefficient found by experiment. Check the dimensions: $(\mathrm{kg\,m^{-3}})(\mathrm{m\,s^{-2}})(\mathrm{m})/(\mathrm{kg\,m^{-3}}) = \mathrm{m^2\,s^{-2}}$, whose square root is a speed. The formula says that thin air, strong gravity and dense grains all raise the threshold.

The simple form fails at both ends of the grain-size range. Very fine grains are held by cohesion between particles, which this force balance leaves out, so they are harder to lift than it predicts; the threshold therefore has a minimum at an intermediate grain size, and dust is often raised indirectly, by saltating sand grains striking it. $A$ itself also varies with the grain Reynolds number, which matters in the thin Martian air. For comparisons between worlds at fixed grain size, however, the ratio of thresholds depends only on the densities and the gravity, and $A$ cancels.

## How far a grain must travel

A grain lifted into the wind does not instantly move at wind speed. The drag force per unit mass is of order $\rho_\text a u^2 d^2/(\rho_\text p d^3)$, so the distance needed to accelerate the grain to a speed $u$ is

$$
L\sim\frac{u^2}{\rho_\text a u^2/(\rho_\text p d)} = \frac{\rho_\text p}{\rho_\text a}\,d .
$$

The speed cancels: this **drag length** depends only on the density ratio and the grain size. The sand flux responds to a change in wind over a distance proportional to $L$, and a bump in the sand smaller than a few drag lengths cannot grow, because the flux has no room to adjust to it. The smallest dunes therefore scale with $L$.

## Comparing four worlds

Treat the air as an ideal gas, $\rho_\text a = pM/(RT)$, with $R = 8.314\unit{J\,mol^{-1}\,K^{-1}}$. Mars has a surface pressure of about $700\unit{Pa}$ ($0.007\unit{bar}$) of carbon dioxide; Venus about $90\unit{bar}$ of carbon dioxide at over $700\unit{K}$; Titan $1.6\unit{bar}$ of nitrogen at $94\unit{K}$. Surface gravities are $3.73\unit{m/s^2}$ on Mars and $8.83\unit{m/s^2}$ on Venus, from the tabulated $0.38$ and $0.90$ of Earth's; for Titan, mass $1.346\times10^{23}\unit{kg}$ and radius $2575\unit{km}$ give $g = GM/R^2 = 1.35\unit{m/s^2}$. For grains, take silicate sand of $2650\unit{kg/m^3}$ on Earth, Mars and Venus and, as an illustrative value, $1000\unit{kg/m^3}$ for Titan's dune material, which is made of organic particles that settle out of its hazy atmosphere. The Martian temperature of $210\unit{K}$ and the Venusian $735\unit{K}$ are also illustrative.

```python
import numpy as np
R = 8.314
# name: surface pressure Pa, temperature K, molar mass kg/mol, gravity m/s^2, grain density kg/m^3
w = {"Earth": (1.013e5, 288, 0.029, 9.81, 2650), "Mars": (700, 210, 0.044, 3.73, 2650),
     "Venus": (9.0e6, 735, 0.044, 8.83, 2650), "Titan": (1.6e5, 94, 0.028, 1.35, 1000)}
E = None
for k, (p, T, M, g, rp) in w.items():
    ra = p * M / (R * T)                   # ideal-gas air density
    u = np.sqrt((rp - ra) * g / ra)        # threshold friction speed / (A sqrt(d))
    L = rp / ra                            # drag length / d
    E = E or (u, L)
    print(f"{k:6s} rho_air = {ra:7.3f} kg/m3   u*_t ratio = {u/E[0]:5.2f}   L ratio = {L/E[1]:7.3f}")
```

```output
Earth  rho_air =   1.227 kg/m3   u*_t ratio =  1.00   L ratio =   1.000
Mars   rho_air =   0.018 kg/m3   u*_t ratio =  5.14   L ratio =  69.548
Venus  rho_air =  64.803 kg/m3   u*_t ratio =  0.13   L ratio =   0.019
Titan  rho_air =   5.732 kg/m3   u*_t ratio =  0.11   L ratio =   0.081
```

Check Mars by hand: $\rho_\text a = 700\times0.044/(8.314\times210) = 30.8/1746 = 0.0176\unit{kg/m^3}$, seventy times thinner than Earth's $1.23\unit{kg/m^3}$. The threshold ratio is $\sqrt{(2650\times3.73/0.0176)/(2650\times9.81/1.23)} = \sqrt{5.62\times10^5/2.12\times10^4} = \sqrt{26.5} = 5.1$. The Titan result, $5.7\unit{kg/m^3}$, is close to the "about four times Earth's" surface density quoted from spacecraft measurements, a reasonable check on the ideal-gas estimate.

![Horizontal bars on logarithmic scales compare Mars, Venus and Titan with Earth for sand of the same grain size: the threshold friction speed is about five times Earth's on Mars and about a tenth of it on Venus and Titan, while the drag length that sets the smallest dune size is about seventy times longer on Mars and much shorter on Venus and Titan.](../../../figures/planetary-science/surfaces-and-impacts/aeolian-threshold-comparison.svg)

## What the numbers mean on each world

On **Mars** the shear stress for a given wind speed is small because the air is so thin, so the wind must blow roughly five times faster, in friction velocity, to start sand moving. Martian winds can be fast, but only the strongest gusts exert enough stress to start sand moving; yet once a grain is airborne it flies far in the thin air and low gravity, and impacts are energetic. Dust raised in storms can spread to cover the planet, and wind-carved ridges called yardangs line up with the prevailing wind. The long drag length predicts that the smallest Martian dunes should be tens of times larger than the smallest terrestrial ones for the same sand.

On **Venus** the air near the ground is about fifty times denser than Earth's, so even the calm surface winds there exert a large stress, and a gentle breeze can move sand. The drag length is very short, and the dense fluid makes transport there more like sand moving under water than in Earth's air.

On **Titan** low gravity, light grains and dense cold air combine to give a threshold similar to that on Venus, so modest winds should be able to move its grains and build the dunes that Cassini images show there.

## Common misconceptions

A faster wind on Mars does not mean a stronger push: what matters is $\rho_\text a u_*^2$, and the Martian air is so thin that a fast wind exerts little force. Lower gravity alone does not make transport easier if the air is also thinner. Dust is not necessarily lifted by the wind alone; saltating sand grains, which knock the finer dust loose, can do much of the work. And dune size is not simply set by wind strength; the smallest stable dune scales with the drag length, which does not depend on wind speed at all.

## Connections

The boundary-layer winds that drive transport come from [atmospheric dynamics](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md). Wind-blown deposits interact with impact craters, described in [mechanics of impact crater formation](impact-cratering-mechanics.md), by filling and eroding them, which affects *crater counting and the dating of planetary surfaces*. Surface mapping of dunes and dust relies on *spectroscopic remote sensing of planetary surfaces* and on [planetary radar](../exploration-methods/planetary-radar.md).
