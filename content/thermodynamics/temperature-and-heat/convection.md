---
id: thermodynamics/temperature-and-heat/convection
title: "Convection"
summary: "Heat transport by fluid motion, natural and forced convection and Newton's law of cooling."
prerequisites: [thermodynamics/temperature-and-heat/heat-transfer]
tags: [thermodynamics, heat-transfer, fluids]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.2 \"Heat, Specific Heat, and Heat Transfer\": convection."
aliases: [convezione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Convection** is heat transfer by the bulk motion of a fluid: hot fluid moves away, carrying its internal energy, and colder fluid takes its place.

## Natural and forced convection

- **Natural (free) convection:** the flow is driven by buoyancy. Fluid heated from below expands, becomes less dense and rises; colder, denser fluid sinks. Examples: air over a radiator, the circulation in a pot of water, the atmosphere, the Earth's mantle, the outer layers of the Sun.
- **Forced convection:** the flow is driven by a fan, a pump or wind. Blowing on soup cools it faster.

## Newton's law of cooling

The heat flow from a surface at temperature $T_s$ into a fluid at temperature $T_\infty$ is approximately

$$
P = hA\,(T_s - T_\infty)
$$

with $h$ the **heat transfer coefficient**, in $\mathrm{W/(m^2K)}$. It is not a material constant: it depends on the fluid, its speed and the geometry. Indicative values: still air $5$ – $10$; moving air $10$ – $100$; flowing water $500$ – $10\,000$; boiling water up to $10^5$.

## Cooling of a body

A body with heat capacity $C$ and uniform temperature $T$ in surroundings at $T_\infty$ loses heat at the rate $C\,\dd T/\dd t = -hA(T - T_\infty)$. The solution is an exponential decay:

$$
T(t) = T_\infty + (T_0 - T_\infty)\,e^{-t/\tau}, \qquad \tau = \frac{C}{hA}
$$

**Example.** A cup of coffee cools from $80$ to $60^\circ\mathrm{C}$ in $10\unit{min}$ in a room at $20^\circ\mathrm{C}$. Then $e^{-10/\tau} = 40/60$, $\tau \approx 24.7\unit{min}$, and reaching $40^\circ\mathrm{C}$ takes $\tau\ln(60/20) \approx 27\unit{min}$ in total.

![Newton's law of cooling: the temperature difference from the surroundings decays exponentially with time constant $\tau = C/(hA)$.](../../../figures/thermodynamics/temperature-and-heat/newton-cooling.svg)

## Onset of convection

A fluid layer heated from below does not convect until the temperature difference is large enough: buoyancy must overcome viscosity and thermal diffusion. The control parameter is the Rayleigh number; above a critical value of about $1708$ for a layer between rigid plates, regular convection rolls or hexagonal cells appear (Rayleigh–Bénard convection). The simplified [Lorenz equations](../../mechanics/nonlinear-dynamics-and-chaos/lorenz-system.md) were derived from this problem.

## Effects

Convection makes the atmosphere well mixed up to about $10\unit{km}$, drives sea breezes (land warms faster than sea by day, and the air above it rises), and limits the effectiveness of insulators: still air is a good insulator only if trapped in small pockets that prevent it from circulating.
