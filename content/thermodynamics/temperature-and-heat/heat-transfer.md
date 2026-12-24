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
  - title: "Heat transfer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Heat_transfer"
    license: "CC-BY-SA-4.0"
    note: "The three mechanisms and the Biot number."
aliases: [trasmissione del calore, trasferimento di calore]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A mug of coffee on a table cools in three ways at once. Energy passes through the wall of the mug and into the table by contact. The air beside it warms up, rises and carries energy away. And the mug glows, in infrared light the eye cannot see, sending energy straight across the room. These are the three mechanisms of **heat transfer**: conduction, convection and radiation. Thermodynamics says that [heat](heat.md) flows from hot to cold, but not how fast. Heat transfer is about the rate, and the most useful picture is an electric circuit: a temperature difference drives a flow of energy through a set of resistances, and usually one of them decides the outcome. This page compares the mechanisms and shows how to combine them; each has its own page for the details.

## The three mechanisms

- **[Conduction](thermal-conduction.md)** passes energy from particle to particle, through collisions, lattice vibrations and, in metals, moving electrons. The material itself does not travel. It is the only one of the three that works inside an opaque solid.
- **[Convection](convection.md)** carries energy with a moving fluid. The motion may be driven by buoyancy, as over a radiator, or by a fan, a pump or the wind.
- **[Radiation](thermal-radiation.md)** carries energy by electromagnetic waves, emitted by every body according to its temperature. It needs no medium, which is how sunlight reaches the Earth.

![The three mechanisms acting on a hot plate: conduction down through the solid below it (straight arrows), convection in the fluid rising above it (curved arrows), and radiation leaving in all directions (wavy lines).](../../../figures/thermodynamics/temperature-and-heat/heat-transfer-modes.svg)

Convection is not independent of conduction. Right at a surface the fluid is at rest, so the energy first crosses a thin layer by conduction, and only then is it swept away. Stirring helps by making that layer thinner.

## Rate laws

Let $P$ be the rate of heat flow, in watts, through or from an area $A$. The three standard laws are

| Mechanism | Rate | Name |
|---|---|---|
| conduction through a slab | $P = kA\,\Delta T/d$ | Fourier's law |
| convection from a surface | $P = hA\,(T_s - T_\infty)$ | Newton's law of cooling |
| net radiation to large surroundings | $P = e\sigma A\,(T_s^4 - T_\text{env}^4)$ | Stefan–Boltzmann law |

Here $k$ is the thermal conductivity of the slab, in $\mathrm{W/(m\,K)}$, and $d$ its thickness; $h$ is the heat transfer coefficient, in $\mathrm{W/(m^2\,K)}$; $T_s$ is the temperature of the surface, $T_\infty$ that of the fluid far away and $T_\text{env}$ that of the surroundings; $e$, between $0$ and $1$, is the emissivity; and $\sigma = 5.670\times10^{-8}\unit{W/(m^2\,K^4)}$. In the last law the temperatures must be in kelvin; in the first two only differences appear.

The three have different standings. Conductivity is a property of the material. The coefficient $h$ is not: it sums up the flow of the fluid and depends on its speed and on the shape of the surface, so in practice it is often known only within some tens of per cent.

## Radiation as a coefficient

Radiation looks different because of its fourth powers, but it can be put in the same form as convection. Factorising a difference of squares twice,

$$
T_s^4 - T_\text{env}^4 = (T_s^2 + T_\text{env}^2)(T_s + T_\text{env})(T_s - T_\text{env}),
$$

so $P = h_\text{rad}A\,(T_s - T_\text{env})$ exactly, with

$$
h_\text{rad} = e\sigma\,(T_s + T_\text{env})(T_s^2 + T_\text{env}^2) .
$$

This coefficient depends strongly on temperature. When the two temperatures are close, both to some value $T$, it reduces to $h_\text{rad} \approx 4e\sigma T^3$. For $e = 0.9$ at $293\unit{K}$ that is $5.1\unit{W/(m^2\,K)}$, about the same as natural convection in air. So even at room temperature, radiation is not negligible beside still air: it accounts for a good part of the heat given off by a painted "radiator" or by a person.

![Radiative coefficient of a surface with emissivity 0.9 in surroundings at 293 K (rising curve), compared with convection in gentle air, h = 10 (dashed), and in forced air, h = 50 (dotted), both in W/(m² K). Radiation takes over above about 430 K in the first case and 870 K in the second.](../../../figures/thermodynamics/temperature-and-heat/radiation-versus-convection.svg)

The figure shows where each mechanism wins. In gentle air with $h = 10$, radiation overtakes convection at a surface temperature of about $430\unit{K}$; with a fan giving $h = 50$, not until about $870\unit{K}$. At $1000\unit{K}$ the radiative coefficient is $72$, and a furnace wall loses about seven times more by radiation than to gentle air.

## Thermal resistance

Whenever $P$ is proportional to a temperature difference, define the **thermal resistance**

$$
R_\text{th} = \frac{\Delta T}{P}, \qquad [R_\text{th}] = \mathrm{K/W} .
$$

It is the thermal version of electrical resistance, with $\Delta T$ in place of voltage and $P$ in place of current. From the rate laws, a slab has $R_\text{th} = d/(kA)$ and a surface has $R_\text{th} = 1/(hA)$, where $h$ may include radiation.

**In series.** In the steady state no energy piles up, so the same $P$ crosses each layer in turn. The temperature drops add up, $\Delta T = PR_1 + PR_2 + \dots$, hence $R = R_1 + R_2 + \dots$

**In parallel.** Convection and radiation from the same surface, with air and surroundings at the same temperature, act side by side across one $\Delta T$. Their flows add, $P = \Delta T/R_1 + \Delta T/R_2$, hence $1/R = 1/R_1 + 1/R_2$. In terms of coefficients this just says $h = h_\text{conv} + h_\text{rad}$.

In series the *largest* resistance controls the flow; in parallel the *smallest* does. Finding that one is usually the most useful step in a heat-transfer problem.

## Worked example: a double-glazed window

Take one square metre of window: two panes of glass $4\unit{mm}$ thick, with $k = 0.8\unit{W/(m\,K)}$, separated by $12\unit{mm}$ of air. The room is at $20^\circ\mathrm{C}$ and the outside at $0^\circ\mathrm{C}$. On each outer face take $h = 8\unit{W/(m^2\,K)}$, convection and radiation together.

- Each surface film: $1/8 = 0.125\unit{K/W}$.
- Each pane: $0.004/0.8 = 0.005\unit{K/W}$.
- The gap has two paths in parallel. Still air conducts with a coefficient $0.025/0.012 = 2.1\unit{W/(m^2\,K)}$, and the gap is narrow enough for convection to be weak. Radiation between two facing panes of emissivity $e = 0.84$ at about $283\unit{K}$ has the coefficient $4\sigma T^3/(2/e - 1) = 3.7\unit{W/(m^2\,K)}$. Together they make $5.8$, so $R = 1/5.8 = 0.172\unit{K/W}$.

The total is $0.125 + 0.005 + 0.172 + 0.005 + 0.125 = 0.432\unit{K/W}$, and

$$
P = \frac{20\unit{K}}{0.432\unit{K/W}} \approx 46\unit{W} .
$$

A single pane has only $0.255\unit{K/W}$ and loses $78\unit{W}$. The glass itself contributes almost nothing in either case; the gap and the films do the insulating.

The example also shows where to improve. Almost two thirds of the heat crossing the gap is radiation, so a low-emissivity coating on one inner face, with $e = 0.05$, cuts that path from $3.7$ to about $0.25\unit{W/(m^2\,K)}$. The gap resistance rises to $0.43\unit{K/W}$ and the loss falls to $29\unit{W}$, with no change that the eye would notice.

**Check.** The drops across the layers must add up to $20\unit{K}$. With $46.3\unit{W}$ they are $5.8$, $0.2$, $8.0$, $0.2$ and $5.8\unit{K}$, as they should.

## Limits of the model and common mistakes

- **Steady state only.** Resistances describe a flow that has settled. While a body is warming or cooling, its [heat capacity](heat-capacity.md) matters too. If its internal resistance is much smaller than that of its surface (a small *Biot number*), its temperature is nearly uniform and decays exponentially, as shown in [convection](convection.md).
- **Celsius in the radiation law.** The fourth powers need absolute temperatures.
- **"Insulation means thick walls."** It means high resistance. Wool, foam and down work by trapping still air, which conducts poorly and, in small pockets, cannot circulate.
- **Blocking one path only.** A vacuum flask needs its vacuum against conduction and convection and its silvered walls against radiation. Either alone leaves a way out.

## Connections

This page builds on [heat](heat.md) and leads to the three detailed pages on [thermal conduction](thermal-conduction.md), [convection](convection.md) and [thermal radiation](thermal-radiation.md). On a planetary scale, radiation is the only one of the three that crosses empty space, which is why it alone sets [the Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md).
