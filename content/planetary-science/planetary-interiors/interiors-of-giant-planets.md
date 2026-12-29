---
id: planetary-science/planetary-interiors/interiors-of-giant-planets
title: Interiors of giant planets
summary: What lies beneath the clouds of Jupiter and Saturn, from hydrogen and helium squeezed to millions of bars, metallic hydrogen, helium rain, and the debate over whether their cores are compact or spread out.
prerequisites: [planetary-science/planetary-interiors/bulk-density-and-planetary-composition, planetary-science/planetary-interiors/planetary-gravity-fields]
tags: [planetary-science, giant-planets, interiors, high-pressure, jupiter, saturn]
aliases: [interno dei pianeti giganti, idrogeno metallico]
references:
  - title: "The Giant Planets (Astronomy 2e, 11.2)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59858/index.cnxml
    license: CC-BY-4.0
    note: Checked metallic hydrogen in Jupiter and Saturn, cores of about 10 Earth masses at tens of millions of bars, internal powers of 4e17 and 2e17 W, and helium separation in Saturn.
  - title: "Physical and Orbital Data for the Planets (Astronomy 2e, appendix)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59998/index.cnxml
    license: CC-BY-4.0
    note: Took the diameters, masses and mean densities of Jupiter and Saturn used in the worked example.
  - title: "Saturn's Interior After the Cassini Grand Finale"
    author: Fortney, Militzer, Mankovich, Helled, Wahl, Nettelmann et al.
    url: https://arxiv.org/abs/2304.09215
    license: CC-BY-4.0
    note: Checked the helium rain layer and hydrogen-helium demixing, the dilute core spanning about 60 percent of Saturn's radius and model central densities near 6 g per cubic cm.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Jupiter and Saturn are made mostly of the two lightest elements, yet their interiors are nothing like a gas. Under the weight of hundreds of Earth masses of overlying material, hydrogen is squeezed until it behaves first like a dense liquid and then like a liquid metal, helium stops mixing with it and sinks, and whatever heavier material the planet holds is buried under pressures of tens of millions of bars. No probe can go there. Everything known comes from combining the planet's mass, radius, shape and gravity field with laboratory and computed equations of state for hydrogen and helium, and from the heat the planets still radiate. The simplest physical model, a self-gravitating ball whose pressure grows as the square of its density, already gets the central pressure of Jupiter to within a modest factor, and the ways real planets depart from it are where the interesting questions lie.

## What the planets are made of

The low mean densities of Jupiter and Saturn, $1.33$ and $0.69\unit{g/cm^3}$, rule out rock or ice as the bulk material, as explained in the page on [bulk density and composition](bulk-density-and-planetary-composition.md). Only hydrogen and helium, compressed, can match their masses and radii. Their gravity fields, described by the coefficients $J_2$, $J_4$ and higher in the page on [planetary gravity fields](planetary-gravity-fields.md), show in addition that mass is concentrated towards the centre more than a uniform mixture would allow, so both planets also contain heavier elements, usually lumped as "rock" (iron, silicon, oxygen) and "ice" (compounds of carbon, nitrogen and oxygen with hydrogen). Textbook models put about ten Earth masses of such material in each, about $3\%$ of Jupiter's mass and about $10\%$ of Saturn's. Uranus and Neptune are different: most of their mass is in the heavier material, and they are not treated here.

## Hydrostatic structure and the n = 1 polytrope

A giant planet is close to hydrostatic equilibrium: at radius $r$ the pressure gradient supports the weight of the overlying layer,

$$
\frac{\dd P}{\dd r} = -\frac{G m(r)\,\rho}{r^2}, \qquad \frac{\dd m}{\dd r} = 4\pi r^2 \rho ,
$$

where $m(r)$ is the mass inside $r$ and $G = 6.674\times10^{-11}\unit{m^3\,kg^{-1}\,s^{-2}}$. Closing the system needs an equation of state. Over much of a giant planet's interior, a useful approximation for compressed hydrogen, adopted here as a model, is $P = K\rho^2$ with a constant $K$, a *polytrope of index one*. Multiplying the hydrostatic equation by $r^2/\rho$ and differentiating eliminates $m$:

$$
\frac{1}{r^2}\frac{\dd}{\dd r}\left(\frac{r^2}{\rho}\frac{\dd P}{\dd r}\right) = -4\pi G\rho .
$$

With $P = K\rho^2$, $\dd P/\dd r = 2K\rho\,\dd\rho/\dd r$, and the equation becomes linear:

$$
\frac{1}{r^2}\frac{\dd}{\dd r}\left(r^2\frac{\dd\rho}{\dd r}\right) + k^2\rho = 0, \qquad k^2 = \frac{2\pi G}{K}.
$$

The solution that is finite at the centre is $\rho = \rho_c \sin(kr)/(kr)$, and the surface, where $\rho = 0$, lies at $kR = \pi$. A striking consequence is that the radius $R = \pi\sqrt{K/(2\pi G)}$ does not depend on the mass: adding mass makes the planet denser, not larger. Integrating the density gives the mass, $M = 4\pi\rho_c k^{-3}\int_0^\pi x\sin x\,\dd x = 4\pi^2\rho_c/k^3$, so

$$
\rho_c = \frac{\pi M}{4R^3} = \frac{\pi^2}{3}\,\bar\rho, \qquad P_c = K\rho_c^2 = \frac{\pi}{8}\,\frac{G M^2}{R^4},
$$

with $\bar\rho$ the mean density. The centre is about $3.3$ times denser than the average.

![Density and pressure inside Jupiter in the n equals 1 polytrope model, against fractional radius. The solid density curve falls from 4.35 grams per cubic centimetre at the centre to zero at the surface, crossing the dotted mean density of 1.32; the dashed pressure curve, read on the right-hand scale, falls from 39 megabars at the centre and drops faster than density near the surface.](../../../figures/planetary-science/planetary-interiors/jupiter-polytrope-profile.svg)

## Worked example: Jupiter and Saturn as polytropes

Take Jupiter's mass as $318$ Earth masses and its radius as $70\,000\unit{km}$, half its listed diameter of $140\,000\unit{km}$; for Saturn, $95.2$ Earth masses and $58\,500\unit{km}$.

```python
import math
G, ME = 6.674e-11, 5.97e24
for name, m, R in [("Jupiter", 318, 7.0e7), ("Saturn", 95.2, 5.85e7)]:
    M = m * ME
    rho_mean = 3 * M / (4 * math.pi * R**3) / 1000      # g/cm^3
    rho_c = math.pi**2 / 3 * rho_mean
    P_c = math.pi / 8 * G * M**2 / R**4 / 1e11          # Mbar (1 Mbar = 1e11 Pa)
    print(f"{name:7s} mean {rho_mean:.2f}  centre {rho_c:.2f} g/cm3  P_c = {P_c:.0f} Mbar")
```

```output
Jupiter mean 1.32  centre 4.35 g/cm3  P_c = 39 Mbar
Saturn  mean 0.68  centre 2.23 g/cm3  P_c = 7 Mbar
```

The mean densities match the tabulated $1.33$ and $0.69\unit{g/cm^3}$, a check on the inputs. The central pressure of Jupiter comes out near $40$ million bars, in line with the "tens of millions of bars" that detailed models give for the core region. Saturn's model centre, at $2.2\unit{g/cm^3}$, is far below the roughly $6\unit{g/cm^3}$ of models fitted to Cassini's gravity and ring data: Saturn concentrates heavy elements towards its centre much more than a pure hydrogen polytrope can.

## Metallic hydrogen and helium rain

A few thousand kilometres below the visible clouds, hydrogen is compressed into a dense fluid without any sharp surface. Deeper still, the electrons are no longer bound to individual protons and the fluid conducts electricity like a liquid metal. In Jupiter most of the interior is metallic hydrogen, and convection in this conducting layer generates the planet's strong magnetic field. Saturn, less massive and less compressed, has a smaller metallic region.

Helium dissolves freely in hydrogen at low pressure but not everywhere inside these planets. Under some combinations of pressure and temperature in the metallic region, the mixture separates, and helium forms droplets that sink. Their fall releases gravitational energy as heat. This *helium rain* is the leading explanation for Saturn's surprisingly large internal heat: Saturn emits about $2\times10^{17}\unit{W}$ from its interior, half of Jupiter's $4\times10^{17}\unit{W}$, from less than a third of the mass ($95.2/318 = 0.30$), so about $1.7$ times as much per kilogram, more than leftover heat of formation can supply on its own. The sinking helium also depletes the outer envelope of helium, which is why measured atmospheric helium fractions are a test of the theory.

## Compact or dilute cores

The classical picture places a distinct core of rock and ice, of order ten Earth masses, at the centre of each giant. Recent spacecraft data have made this less certain. For Saturn, oscillation modes recorded as waves in its rings, combined with the gravity field from Cassini's final orbits, are best fitted by a *dilute core*: a stably stratified region, with heavy elements increasing gradually towards the centre, that extends over roughly the inner $60\%$ of the planet's radius. Gravity data for Jupiter from Juno have similarly led to models in which heavy elements are spread through a large part of the interior rather than confined to a small central ball. How such gradients formed and survived billions of years of convection is not settled.

## Checks and limits

Dimensionally, $GM^2/R^4$ has units of $\mathrm{N\,m^2\,kg^{-2}}\cdot\mathrm{kg^2}/\mathrm{m^4} = \mathrm{N/m^2}$, a pressure. A uniform sphere of the same mass and radius would have central pressure $3GM^2/(8\pi R^4)$, smaller by a factor $\pi^2/3 \approx 3.3$, as it must be when mass is moved outwards. The polytrope fails near the surface, where hydrogen is an ideal gas with $P \propto \rho T$, and at the centre, where heavy elements dominate. Its moment of inertia, $\tfrac{2}{3}(1 - 6/\pi^2)\,MR^2 \approx 0.261\,MR^2$, is a benchmark for comparing measured values, as discussed in *the moment of inertia factor as a probe of interiors*.

## Common misconceptions

Giant planets are not balls of gas with a solid surface hidden underneath. The transition from gas to dense fluid is continuous, and there is no surface to land on. "Ice" and "rock" in their cores are compositional labels, not the familiar solids, since neither exists in a recognisable form at tens of millions of bars and thousands of kelvins. Finally, the heat a giant radiates is not mainly from radioactivity or fusion: for Jupiter it is mostly primordial heat left over from its formation, and for Saturn helium rain adds to it.

## Connections

The page builds on [bulk density and composition](bulk-density-and-planetary-composition.md) and on [planetary gravity fields](planetary-gravity-fields.md), whose $J_2$ and $J_4$ constrain the density profile. The [hydrostatic shape of rotating planets](hydrostatic-shape-of-rotating-planets.md) links the same profile to oblateness. Later pages on *zonal jets, storms and vortices on giant planets* and on *planetary heat budgets and thermal evolution* use the internal heat and the metallic region discussed here.
