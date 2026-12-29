---
id: solar-physics/solar-interior/radiative-zone-and-photon-diffusion
title: The radiative zone and photon diffusion
summary: How energy random-walks outward through the opaque radiative zone of the Sun, what sets the opacity, and why light needs tens of thousands of years or more to do what a neutrino does in seconds.
prerequisites: [solar-physics/solar-interior/solar-core-and-energy-generation, astrophysics/radiative-processes/radiative-transfer]
tags: [solar-physics, solar-interior, radiative-transport, opacity, diffusion]
aliases: [zona radiativa, diffusione dei fotoni]
references:
  - title: Solar structure and evolution
    author: Jørgen Christensen-Dalsgaard
    url: https://doi.org/10.1007/s41116-020-00028-3
    license: CC-BY-4.0
    note: Used Model S opacity, density and temperature, the Rosseland mean, elements that dominate the opacity, the Kelvin-Helmholtz time, the depth of the convection zone and the iron opacity experiment.
  - title: "Astronomy 2e, The Solar Interior: Theory"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59887/index.cnxml
    license: CC-BY-4.0
    note: Checked the zigzag description of energy transport, the quoted 100,000 to 1,000,000 years, the free path of 0.01 m and the two seconds for neutrinos.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A neutrino made at the centre of the Sun reaches the surface in a little over two seconds. The energy released as light by the same reaction takes many thousands of years. Both travel at practically the speed of light, but light keeps being stopped. Deep in the solar interior a photon goes a few millimetres at most, and near the centre far less, before an electron scatters it or an ion absorbs it, and the light that comes out next heads in a random direction. Energy therefore does not stream out of the Sun. It diffuses, like a drop of ink in still water, through a thick shell called the **radiative zone**.

## Where radiation carries the energy

The radiative zone lies between the [core](solar-core-and-energy-generation.md), which ends near $0.25$ of the solar radius $R$, and the base of the convection zone at $0.712\,R$. Radiation also carries the energy inside the core. What distinguishes the zone is that hardly any energy is released there: the luminosity crossing every sphere is the same to about $1\%$, $L = 3.85\times10^{26}\unit{W}$.

In the [standard solar model](standard-solar-model.md) called Model S the zone spans a large range of conditions. The temperature falls from $7.9$ to $2.2$ million kelvin and the density from $21\,000$ to $190\unit{kg/m^3}$. The gas is not stirred, because its temperature falls too gently with height for convection to start.

## Free path and opacity

The opacity $\kappa$ is the effective area, in $\mathrm{m^2/kg}$, that a kilogram of gas presents to photons. A photon then travels on average

$$
\lambda = \frac{1}{\kappa\rho}
$$

between interactions. Since $\kappa$ depends on frequency, one uses the *Rosseland mean*: $1/\kappa$ is the average of $1/\kappa_\nu$, weighted by the temperature derivative of the Planck function. This favours the frequencies at which the gas is most transparent, because most of the flux flows there.

| $r/R$ | $T$ ($10^6\unit{K}$) | $\rho$ ($\mathrm{kg/m^3}$) | $\kappa$ ($\mathrm{m^2/kg}$) | $\lambda$ (mm) |
|---|---|---|---|---|
| 0 | 15.7 | 154 000 | 0.124 | 0.052 |
| 0.3 | 6.79 | 12 050 | 0.331 | 0.25 |
| 0.5 | 3.98 | 1353 | 0.771 | 0.96 |
| 0.7 | 2.33 | 208 | 1.92 | 2.5 |

The free path grows outwards because the density falls faster than the opacity rises. The rise has a clear cause. Scattering by free electrons contributes only $0.02\,(1+X)\unit{m^2/kg}$, with $X$ the hydrogen fraction. That is about a fifth of $\kappa$ at the centre and $4\%$ at $0.5\,R$. The rest is absorption, and in the radiative zone heavy elements dominate it although they make up only about $2\%$ of the mass. Hydrogen and helium have lost practically all their electrons, but iron, and further out oxygen and neon, keep some of theirs. A bound electron can absorb a photon outright. As the gas cools outwards, these ions hold more electrons and block more light.

![Left: a computed random walk in a plane. A photon starting at the centre needs 120 steps to leave a circle whose radius is only 14 mean steps. Right: mean free path of photons in Model S on a logarithmic scale, rising from 0.05 mm at the centre to 2.5 mm at the base of the convection zone.](../../../figures/solar-physics/solar-interior/radiative-zone-random-walk.svg)

## From random steps to a diffusion law

Let a photon make $N$ independent steps $\vec s_1,\dots,\vec s_N$ in random directions. The mean displacement is zero. The mean square is

$$
\langle|\vec r|^2\rangle = \sum_i\langle s_i^2\rangle + \sum_{i\ne j}\langle\vec s_i\cdot\vec s_j\rangle = N\langle s^2\rangle,
$$

since the average of $\vec s_i\cdot\vec s_j$ vanishes for independent directions. The probability of travelling a distance $s$ without interaction is $e^{-s/\lambda}$, which gives $\langle s^2\rangle = 2\lambda^2$. In a time $t$ the photon covers a path $ct$ and makes $N = ct/\lambda$ steps, so

$$
\langle|\vec r|^2\rangle = 2\lambda ct .
$$

Diffusion in three dimensions has $\langle|\vec r|^2\rangle = 6Dt$, and comparison gives the **photon diffusion coefficient**

$$
D = \frac{\lambda c}{3}.
$$

Radiation in this dense gas is very nearly blackbody, with energy density $u = a_\text{rad}T^4$ and $a_\text{rad} = 7.566\times10^{-16}\unit{J\,m^{-3}\,K^{-4}}$. Energy flows down the gradient of $u$:

$$
F = -D\,\frac{\dd u}{\dd r} = -\frac{4a_\text{rad}cT^3}{3\kappa\rho}\,\frac{\dd T}{\dd r}.
$$

With $F = L/4\pi r^2$ this is the radiative transport equation of the [stellar equilibrium equations](../../astrophysics/stars/stellar-equilibrium-equations.md), found there from the momentum of light.

**In numbers.** At $0.5\,R = 3.48\times10^8\unit{m}$ the flux is $F = 2.53\times10^8\unit{W/m^2}$. Solving for the gradient with the values of the table,

$$
\left|\frac{\dd T}{\dd r}\right| = \frac{3\times0.771\times1353\times2.53\times10^8}{4\times7.566\times10^{-16}\times2.998\times10^8\times(3.98\times10^6)^3} = 0.014\unit{K/m},
$$

which is the slope of Model S at that point. Over one free path the temperature changes by $1.3\times10^{-5}\unit{K}$. A blackbody at this temperature sends $a_\text{rad}cT^4/4 = 1.4\times10^{19}\unit{W/m^2}$ through a surface in each direction. The Sun's entire output is the tiny imbalance between the two streams, about one part in $6\times10^{10}$.

## How long the light takes

**A uniform sphere.** Suppose photons are supplied at the centre with power $L$ and escape at radius $a$. In a steady state $L = -4\pi r^2D\,\dd u/\dd r$, so $u = \frac{L}{4\pi D}\left(\frac1r-\frac1a\right)$. The radiation stored in the sphere is

$$
E_\text{rad} = \int_0^a4\pi r^2u\,\dd r = \frac LD\left(\frac{a^2}{2}-\frac{a^2}{3}\right) = \frac{La^2}{6D}.
$$

Energy that enters at the rate $L$ and fills a store $E_\text{rad}$ stays there on average for $E_\text{rad}/L$. Therefore

$$
t_\text{diff} = \frac{a^2}{6D} = \frac{a^2}{2\lambda c}.
$$

Compared with the straight flight time $a/c$, the delay is a factor $a/2\lambda$.

**The Sun.** Where $\lambda$ varies, the same steps give $t_\text{diff} = \int_0^a(r/\lambda c)\,\dd r$. For Model S up to $a = 0.712\,R = 4.96\times10^8\unit{m}$ this amounts to an effective free path of $0.415\unit{mm}$:

$$
t_\text{diff} = \frac{(4.96\times10^8)^2}{2\times4.15\times10^{-4}\times2.998\times10^8} = 9.9\times10^{11}\unit{s}\approx3\times10^4\ \text{years}.
$$

A straight flight would take $1.7\unit{s}$. The number of steps is roughly $ct_\text{diff}/\lambda\approx7\times10^{23}$.

Textbooks often quote longer times, from $100\,000$ to a million years. The answer depends strongly on the free path assumed: using the central value, $0.052\unit{mm}$, everywhere would give $2.5\times10^5$ years. OpenStax *Astronomy* quotes a typical free path of about $1\unit{cm}$, much longer than any value in the table; the formula would then give only some $1300$ years. It also depends on what is being timed, as the next section shows.

A small simulation confirms the formula, which in steps reads $N = a^2/2\lambda^2$:

```python
import numpy as np
rng = np.random.default_rng(1)
radius, walkers = 20.0, 5000             # radius in units of the free path
pos = np.zeros((walkers, 3))
steps = np.zeros(walkers)
inside = np.ones(walkers, bool)
while inside.any():
    n = inside.sum()
    u = rng.normal(size=(n, 3))
    u /= np.linalg.norm(u, axis=1)[:, None]
    pos[inside] += rng.exponential(size=n)[:, None] * u
    steps[inside] += 1
    inside = np.linalg.norm(pos, axis=1) < radius
print("mean number of steps:", round(steps.mean()))
print("formula:", round(radius**2 / 2))
```

```output
mean number of steps: 209
formula: 200
```

The small excess is an edge effect of the order of $\lambda/a$, negligible in the Sun.

## Photons are quick, heat is slow

No individual photon makes the journey. Most interactions are absorptions, and the energy then joins the thermal motion of the gas until some ion or electron radiates it again. The radiation at the centre consists of X-rays, with $k_\text BT = 1.35\unit{keV}$. At the surface, where $T$ is about 2700 times lower, the same energy leaves as some 2700 times more photons, mostly visible and infrared.

The gas is also a far larger store than the light. In Model S, out to $0.712\,R$, the radiation contains $3.3\times10^{38}\unit{J}$ and the thermal motion of the particles $3.0\times10^{41}\unit{J}$, over 900 times more. Dividing by $L$ gives two different times:

- $2.7\times10^4$ years for energy to pass through the store of radiation. It is slightly less than $t_\text{diff}$ because the light starts throughout the core and not at the centre.
- $2.5\times10^7$ years to replace the heat of the gas. This is essentially the *Kelvin-Helmholtz time* $GM^2/LR\approx3\times10^7$ years.

The second time governs how the Sun responds to change. If fusion stopped today, the surface would show no large effect for a very long time, of the order of millions of years. Only the neutrinos would report the change at once.

## Testing the opacity

Opacity cannot be measured directly inside the Sun, but its effects can. It sets the temperature gradient and with it the speed of sound, which *helioseismology* measures. An opacity that is too low also makes the convection zone too shallow, compared with the measured depth of $0.287\pm0.001\,R$. In the laboratory, iron heated to conditions close to those at the base of the convection zone absorbed substantially more than calculations predicted. Why is still being investigated.

## Common misconceptions

- **"The sunlight we see is made of photons born in the core."** The energy came from there. The photons were made in the surface layers.
- **"Photons slow down in the Sun."** Between interactions they move at essentially the speed of light. Their path is long and crooked.
- **"A higher opacity traps the energy for good."** In a steady state the same power flows through. A larger $\kappa$ demands a steeper temperature gradient.

## Connections

The page applies [radiative transfer](../../astrophysics/radiative-processes/radiative-transfer.md) in the limit of a very opaque gas, and its random walk is the one of [Brownian motion](../../statistical-mechanics/stochastic-and-nonequilibrium-processes/brownian-motion.md). Near $0.7\,R$ the rising opacity makes the required gradient so steep that the gas begins to overturn. There *the convection zone* takes over, and carries the heat much faster.
