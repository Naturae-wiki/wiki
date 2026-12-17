---
id: thermodynamics/second-law/refrigerators-and-heat-pumps
title: "Refrigerators and heat pumps"
summary: "Reversed cycles and their coefficients of performance."
prerequisites: [thermodynamics/second-law/heat-engines]
tags: [thermodynamics, refrigerators, heat-pumps]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.4 \"Applications of Thermodynamics: Heat Engines, Heat Pumps, and Refrigerators\": coefficients of performance."
aliases: [frigoriferi e pompe di calore, macchine frigorifere, pompa di calore]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **refrigerator** or a **heat pump** is a heat engine run backwards: work is used to move heat from a cold body to a hot one, against its natural direction of flow.

## Energy balance

Per cycle, the device absorbs heat $Q_c$ from the cold reservoir, receives work $W$, and delivers heat $Q_h$ to the hot reservoir:

$$
Q_h = Q_c + W
$$

![Energy flow in a refrigerator: work $W$ moves heat $Q_c$ out of the cold reservoir and delivers $Q_h = Q_c + W$ to the hot one.](../../../figures/thermodynamics/second-law/refrigerator-diagram.svg)

## Coefficients of performance

What counts as useful output depends on the purpose:

- **refrigerator** or air conditioner (cool the cold side):

$$
K_\text{R} = \frac{Q_c}{W}
$$

- **heat pump** (warm the hot side):

$$
K_\text{HP} = \frac{Q_h}{W} = K_\text{R} + 1
$$

Both can be larger than 1. A heat pump with $K_\text{HP} = 4$ delivers $4\unit{kJ}$ of heat to a house for each kilojoule of electricity: three of them are taken from the cold outdoor air. This is why heat pumps are far more efficient than electric heaters, which have $K = 1$.

## Limits

The [Clausius statement](clausius-statement.md) says $W$ cannot be zero. The maximum performance is that of a reversed Carnot cycle:

$$
K_\text{R,max} = \frac{T_c}{T_h - T_c}, \qquad K_\text{HP,max} = \frac{T_h}{T_h - T_c}
$$

**Example.** A heat pump between outdoor air at $0^\circ\mathrm{C}$ ($273\unit{K}$) and indoor radiators at $35^\circ\mathrm{C}$ ($308\unit{K}$) has $K_\text{HP,max} = 308/35 \approx 8.8$; real devices achieve about $3$ – $4$. The performance drops as the temperature difference grows, so heat pumps work best with low-temperature floor heating and mild climates.

## How a refrigerator works

In a vapour-compression refrigerator a refrigerant circulates in a closed loop. It evaporates at low pressure inside the cold compartment, absorbing latent heat; a compressor raises its pressure and temperature; it condenses in the coil at the back, releasing heat to the room; it then passes through an expansion valve, where its pressure and temperature drop, and returns to the evaporator.
