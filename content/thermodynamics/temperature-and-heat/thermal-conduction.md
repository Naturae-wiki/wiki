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
aliases: [conduzione termica, conduzione del calore]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Conduction** is the transfer of heat through a material without bulk motion, by collisions between neighbouring molecules and, in metals, by free electrons.

## Fourier's law

The heat flux (power per unit area) is proportional to the temperature gradient:

$$
\vec q = -k\,\nabla T
$$

with $k$ the **thermal conductivity**, in $\mathrm{W/(m\,K)}$. The minus sign says heat flows down the gradient, from hot to cold.

## Slab

For a slab of area $A$ and thickness $d$ with faces at $T_1 > T_2$, in steady state the gradient is uniform and

$$
P = \frac{kA\,(T_1 - T_2)}{d}
$$

![Steady conduction through a slab: the temperature falls linearly across it and the heat current is proportional to $kA/d$.](../../../figures/thermodynamics/temperature-and-heat/slab-conduction.svg)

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
| air (still) | $0.025$ |

Metals are good conductors of heat for the same reason they conduct electricity: free electrons (Wiedemann–Franz law, $k/\sigma \propto T$).

**Example.** A brick wall $0.20\unit{m}$ thick and $10\unit{m^2}$ in area with $\Delta T = 15\unit{K}$: $P = 0.6\cdot10\cdot15/0.20 = 450\unit{W}$. Adding $5\unit{cm}$ of foam ($R = 0.05/(0.03\cdot10) = 0.17\unit{K/W}$, compared with $0.033\unit{K/W}$ for the brick) cuts the loss to about $75\unit{W}$.

## Composite walls

In steady state the same power flows through layers in series. Each layer has a thermal resistance $R_i = d_i/(k_iA)$, and $P = \Delta T/\sum_i R_i$ ([heat transfer](heat-transfer.md)).

## Cylindrical and spherical geometry

For a pipe of length $L$ with insulation from radius $r_1$ to $r_2$:

$$
P = \frac{2\pi kL\,(T_1 - T_2)}{\ln(r_2/r_1)}
$$

obtained by applying Fourier's law to each thin cylindrical shell carrying the same power.

## The heat equation

When temperatures change in time, energy conservation, $\rho c\,\partial T/\partial t = -\nabla\cdot\vec q$, combined with Fourier's law gives the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md)

$$
\frac{\partial T}{\partial t} = D\,\nabla^2 T, \qquad D = \frac{k}{\rho c}
$$

with $D$ the **thermal diffusivity**. A temperature change penetrates a distance of order $\sqrt{Dt}$ in time $t$. For soil, $D \approx 5\times10^{-7}\unit{m^2/s}$: daily temperature swings reach only about $20\unit{cm}$ down, yearly ones a few metres, which is why cellars stay cool in summer.
