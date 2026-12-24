---
id: thermodynamics/temperature-and-heat/thermal-conduction
title: "Thermal conduction"
summary: "Fourier's law, thermal conductivity, conduction through slabs and thermal resistance."
prerequisites: [thermodynamics/temperature-and-heat/heat-transfer]
tags: [thermodynamics, heat-transfer, diffusion]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.2 \"Heat, Specific Heat, and Heat Transfer\": conduction."
  - title: "Thermal conductivity and resistivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermal_conductivity_and_resistivity"
    license: "CC-BY-SA-4.0"
    note: "Definition, typical conductivities and the Wiedemann-Franz law."
aliases: [conduzione termica, conduzione del calore]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Hold one end of a metal rod in a flame and before long the other end is too hot to touch, though nothing visible has moved along it. The energy has been handed on from place to place inside the metal. This is **thermal conduction**: heat transfer through a material without any bulk motion of the material. A good picture is a line of people passing buckets. Each stays in place, and each passes water only to a neighbour who has less. The flow depends on how steeply the level drops along the line and on how good the people are at passing. Fourier's law says the same about heat: the flow is proportional to the steepness of the temperature, times a constant that belongs to the material.

## Fourier's law

The **heat flux** $\vec q$ is the energy crossing a unit area per unit time, in $\mathrm{W/m^2}$, and points along the flow. **Fourier's law** (1822) states that

$$
\vec q = -k\,\nabla T ,
$$

where $\nabla T$ is the temperature gradient, in $\mathrm{K/m}$, and $k$ is the **thermal conductivity** of the material, in $\mathrm{W/(m\,K)}$. The gradient points towards higher temperature, so the minus sign, with $k > 0$, sends heat from hot to cold. The law is empirical: it holds very well when the temperature varies little over the distance that the energy carriers travel between collisions.

| Material | $k$ ($\mathrm{W/(m\,K)}$) |
|---|---|
| copper | $400$ |
| aluminium | $237$ |
| steel | $50$ |
| glass | $0.8$ |
| water | $0.6$ |
| brick | $0.6$ |
| wood | $0.1$ – $0.2$ |
| polystyrene foam | $0.03$ |
| still air | $0.025$ |

These are typical values near room temperature; those for steel, brick and wood vary a good deal with composition.

The range comes from the carriers. In every solid, vibrations of the lattice carry energy. In metals, free electrons carry far more, and since they also carry electric current, good electrical conductors conduct heat well too. The **Wiedemann–Franz law** makes this quantitative: $k \approx L\sigma T$, with $\sigma$ the electrical conductivity and $L \approx 2.44\times10^{-8}\unit{W\,\Omega/K^2}$. For copper at $293\unit{K}$, with $\sigma = 6.0\times10^7\unit{S/m}$, it gives about $430\unit{W/(m\,K)}$, close to the measured value. Diamond, an electrical insulator that conducts heat better than copper, is a reminder that lattice vibrations alone can also do the job. Gases conduct poorly because, being so dilute, they hold little thermal energy per unit volume. Thinning a gas further does not lower $k$ at ordinary pressures, though: there are fewer molecules, but each travels farther between collisions.

## Steady flow through a slab

Consider a slab of area $A$ and thickness $d$, with one face at $T_1$ and the other at a lower temperature $T_2$, and let $x$ run from the hot face to the cold one. In the **steady state** temperatures no longer change, so no energy accumulates anywhere, and the same power $P$ crosses every section:

$$
P = -kA\,\frac{\dd T}{\dd x} = \text{const} .
$$

With $k$ and $A$ constant, $\dd T/\dd x$ is constant too: the temperature falls along a straight line. Integrating from $x = 0$ to $x = d$ gives $Pd = kA\,(T_1 - T_2)$, that is

$$
P = \frac{kA\,(T_1 - T_2)}{d} .
$$

![Steady conduction through a uniform slab with faces at $T_1$ and $T_2$: the temperature falls linearly across the thickness $d$, and the power crossing the slab is $P = kA\,\Delta T/d$.](../../../figures/thermodynamics/temperature-and-heat/slab-conduction.svg)

**Dimensional check:** $\mathrm{W/(m\,K)}\times\mathrm{m^2}\times\mathrm{K}/\mathrm{m} = \mathrm{W}$. The result also behaves sensibly in the limits: a very thick slab, or equal temperatures on both sides, gives no flow.

## Layers in series

Writing $P = \Delta T/R$ defines the thermal resistance of a slab, $R = d/(kA)$, in $\mathrm{K/W}$. In a wall of several layers the same $P$ crosses each one in the steady state, so the temperature drops $PR_i$ add up and

$$
P = \frac{\Delta T}{\sum_i R_i}, \qquad R_i = \frac{d_i}{k_iA} .
$$

**Worked example.** A brick wall is $0.20\unit{m}$ thick and $10\unit{m^2}$ in area, with its inner face at $20^\circ\mathrm{C}$ and its outer face at $5^\circ\mathrm{C}$. Its resistance is $0.20/(0.6\times10) = 0.0333\unit{K/W}$, so the loss is $15/0.0333 = 450\unit{W}$.

Now add $5\unit{cm}$ of foam outside, keeping the outermost and innermost faces at the same temperatures. The foam has $R = 0.05/(0.03\times10) = 0.167\unit{K/W}$, five times that of the brick although it is four times thinner. The total is $0.200\unit{K/W}$ and the loss drops to

$$
P = \frac{15\unit{K}}{0.200\unit{K/W}} = 75\unit{W}.
$$

The drop across the brick is $75\times0.0333 = 2.5\unit{K}$ and across the foam $75\times0.167 = 12.5\unit{K}$; they add to $15\unit{K}$, as they must. In the figure below, the line is steep where the conductivity is low: equal flux needs a gradient inversely proportional to $k$. Because the foam is outside, the brick stays warm, which keeps it clear of frost.

![Temperature through a wall of 20 cm of brick and 5 cm of foam in the steady state, with faces at 20 °C and 5 °C. The same 75 W crosses both layers, but the temperature falls by only 2.5 K in the brick and by 12.5 K in the foam, where the line is much steeper.](../../../figures/thermodynamics/temperature-and-heat/composite-wall-profile.svg)

In a real house the air films on both faces add resistance of their own, as explained in [heat transfer](heat-transfer.md), so the $450\unit{W}$ for bare brick would be an overestimate if $20$ and $5^\circ\mathrm{C}$ were the *air* temperatures.

## Pipes

Around a pipe, heat spreads outwards through ever larger areas, so the gradient is not uniform. Let insulation fill the space between radii $r_1$ and $r_2$ over a length $\ell$, with temperatures $T_1$ inside and $T_2$ outside. The cylinder of radius $r$ has area $2\pi r\ell$, and in the steady state each carries the same power:

$$
P = -k\,(2\pi r\ell)\,\frac{\dd T}{\dd r}
\quad\Rightarrow\quad
\frac{P}{2\pi k\ell}\,\frac{\dd r}{r} = -\dd T .
$$

Integrating from $r_1$ to $r_2$,

$$
P = \frac{2\pi k\ell\,(T_1 - T_2)}{\ln(r_2/r_1)} .
$$

For insulation with $k = 0.035\unit{W/(m\,K)}$ from $r_1 = 10\unit{mm}$ to $r_2 = 30\unit{mm}$, and a difference of $50\unit{K}$, the loss is $10.0\unit{W}$ per metre of pipe. Doubling the thickness, to $r_2 = 50\unit{mm}$, lowers it only to $6.8\unit{W}$, because the outer layers have more area to conduct through.

**Limiting case.** For a thin layer, $r_2 = r_1 + d$ with $d \ll r_1$, $\ln(1 + d/r_1) \approx d/r_1$ and the formula becomes $P = k\,(2\pi r_1\ell)\,\Delta T/d$: the slab again, with the area of the pipe.

## When temperatures change

Before the steady state is reached, energy accumulates in the material. A small volume with density $\rho$ and specific heat $c$ gains energy at the rate $\rho c\,\partial T/\partial t$ per unit volume, and this must equal the net inflow of heat, $-\nabla\cdot\vec q$. Inserting Fourier's law with constant $k$ gives the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md),

$$
\frac{\partial T}{\partial t} = D\,\nabla^2T, \qquad D = \frac{k}{\rho c} ,
$$

where $D$, in $\mathrm{m^2/s}$, is the **thermal diffusivity**. The only length that can be built from $D$ and a time $t$ is $\sqrt{Dt}$, and it sets how far a temperature change spreads: to go twice as far takes four times as long.

For soil, $D \approx 5\times10^{-7}\unit{m^2/s}$. In one day $\sqrt{Dt} \approx 0.2\unit{m}$, and in one year about $4\unit{m}$. More precisely, solving the equation for a surface whose temperature oscillates with period $\tau$ shows that the swing shrinks by a factor $e$ over a depth $\sqrt{D\tau/\pi}$: $12\unit{cm}$ for the daily cycle and $2.2\unit{m}$ for the yearly one. Twenty centimetres down, the daily swing is already reduced to $18\%$. A deep cellar hardly notices the seasons.

## Common mistakes

- **"Metal is colder than wood."** In the same room both have the same temperature. Metal feels colder because it draws heat from the hand faster.
- **Confusing conductivity with diffusivity.** $k$ fixes the steady flow, $D$ the speed of change. Still air is a very poor conductor, yet its diffusivity is higher than that of steel, because it has so little heat capacity per unit volume.
- **Adding conductivities of layers in series.** It is the resistances that add.
- **Using the slab formula before the steady state.** Early on, the profile is curved and the power entering one face differs from the power leaving the other.
- **Assuming that air insulates by itself.** It does so only if kept still; in a wide gap, [convection](convection.md) takes over.

## Connections

The page builds on [heat transfer](heat-transfer.md), where conduction is combined with the other mechanisms, and on [heat capacity](heat-capacity.md). Fourier's law is the simplest example of a flux proportional to a gradient, the general pattern studied in [fluxes and forces](../irreversible-thermodynamics/fluxes-and-forces.md), and the entropy that conduction creates is computed in [entropy production](../irreversible-thermodynamics/entropy-production.md).
