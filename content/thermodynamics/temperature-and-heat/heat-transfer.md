---
id: thermodynamics/temperature-and-heat/heat-transfer
title: "Heat transfer"
summary: "The three mechanisms of heat transfer: conduction, convection and radiation."
prerequisites: [thermodynamics/temperature-and-heat/heat]
tags: [thermodynamics, heat-transfer]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.2 \"Heat, Specific Heat, and Heat Transfer\": conduction, convection and radiation."
aliases: [trasmissione del calore, trasferimento di calore]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
[Heat](heat.md) flows from hotter to colder regions by three mechanisms, which often act together.

## The three mechanisms

- **[Conduction](thermal-conduction.md):** energy is passed from molecule to molecule (and, in metals, carried by free electrons) without bulk motion of the material. It dominates in solids. A metal spoon in hot tea warms up along its handle by conduction.
- **[Convection](convection.md):** energy is carried by the bulk motion of a fluid. Warm air rises from a radiator and circulates through the room; a pot of water heated from below stirs itself.
- **[Radiation](thermal-radiation.md):** energy is carried by electromagnetic waves, emitted by every body according to its temperature. It needs no medium: the Sun heats the Earth across empty space.

![The three mechanisms of heat transfer from a hot plate: conduction through the solid, convection in the fluid above, radiation in all directions.](../../../figures/thermodynamics/temperature-and-heat/heat-transfer-modes.svg)

## Rate laws

| Mechanism | Typical law |
|---|---|
| conduction | $P = kA\,\Delta T/d$ (Fourier) |
| convection | $P = hA\,(T_s - T_\infty)$ (Newton's law of cooling) |
| radiation | $P = e\sigma A\,(T^4 - T_\text{env}^4)$ (Stefan–Boltzmann) |

Conduction and convection are roughly proportional to the temperature difference, radiation to the difference of fourth powers: radiation dominates at high temperatures.

## Thermal resistance

For conduction and convection the rate is proportional to $\Delta T$, so a layer can be described by a **thermal resistance** $R_\text{th} = \Delta T/P$, analogous to an electrical resistance with $\Delta T$ playing the role of voltage and $P$ of current. For a slab, $R_\text{th} = d/(kA)$; for a convective surface, $1/(hA)$. Layers in series add their resistances.

**Example.** A double-glazed window: two $4\unit{mm}$ glass panes ($k = 0.8\unit{W/(m\,K)}$) with a $12\unit{mm}$ air gap ($k \approx 0.025$ if the air were still) and convective films on both sides ($h \approx 8\unit{W/(m^2K)}$ each). Per square metre, the resistances are $0.005 + 0.005 + 0.48 + 0.125 + 0.125 \approx 0.74\unit{K/W}$; in practice convection and radiation across the gap lower the gap resistance to about $0.17$ and the total to about $0.43\unit{K/W}$, so a $20\unit{K}$ difference drives about $47\unit{W}$ per square metre. The air gap and the surface films, not the glass, provide almost all the insulation.

## Insulation

Good insulators trap still air or gas in small pockets (wool, foam, fibreglass, down), which suppresses convection while gases conduct poorly. Shiny surfaces reduce radiation. A vacuum flask combines a vacuum (no conduction or convection) with silvered walls (little radiation).
