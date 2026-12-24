---
id: thermodynamics/second-law/heat-engines
title: "Heat engines"
summary: "Engines working between reservoirs, with thermal efficiency eta = W/Q_h."
prerequisites: [thermodynamics/first-law/cyclic-processes]
tags: [thermodynamics, heat-engines, efficiency]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, sections \"Heat engines\" and \"More about Heat Engines\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.4 \"Applications of Thermodynamics: Heat Engines, Heat Pumps, and Refrigerators\"."
aliases: [macchine termiche]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Put a pan of water on a flame and the heat only warms the kitchen. Let the steam push a piston first and part of that heat becomes work. A **heat engine** is any device that does this over and over: working in a cycle, it takes heat from a hot body, turns part of it into work and passes the rest on to a colder body. Steam turbines, car engines and jet engines all fit the description. The picture to keep in mind is a stream that divides: heat flows in from the hot side, one branch leaves as work, and the other always continues to the cold side. This page sets up the energy accounts of an engine, defines its efficiency and works through real numbers. Why the second branch can never be closed is the subject of the second law.

## The parts of an engine

Three ingredients appear in every heat engine.

- A **working substance**, usually a gas or steam, which absorbs heat, expands, pushes on something and is then brought back to its initial state.
- A **hot reservoir** at absolute temperature $T_h$, which supplies heat.
- A **cold reservoir** at $T_c < T_h$, which receives the heat that is not converted.

Temperatures are in kelvins. A **reservoir** is a body so large that giving or taking heat does not change its temperature noticeably: the sea, the atmosphere, a furnace kept steady by burning fuel. It is an idealization. The combustion gases in a real boiler cool as they give up heat, so a real engine takes in much of its heat below the peak temperature of the flame.

Why a cycle? A single expansion can turn heat into work, but it ends with the gas spread out and the piston at the end of its travel. To go on running, the engine must bring the gas back to where it began, and the return trip costs work. An engine gains only if the gas is compressed at a lower pressure than the one at which it expanded, which in practice means cooling it first. On the $p$–$V$ diagram the net work is the area enclosed by the cycle, traversed clockwise.

![Energy flow in a heat engine: heat $Q_h$ from the hot reservoir is split into work $W$ and rejected heat $Q_c$.](../../../figures/thermodynamics/second-law/heat-engine-diagram.svg)

## Energy balance and thermal efficiency

Use three positive quantities, all in joules and all per cycle: $Q_h$, the heat taken from the hot reservoir; $Q_c$, the heat given to the cold one; and $W$, the net work done by the engine. After a cycle the working substance is back in its initial state, so its internal energy has not changed, $\Delta U = 0$. The net heat it absorbed is $Q_h - Q_c$, and the [first law for a cycle](../first-law/cyclic-processes.md) says that this equals the net work:

$$
W = Q_h - Q_c .
$$

The **thermal efficiency** $\eta$ is what we want (work) divided by what we pay for (heat from the hot side):

$$
\eta = \frac{W}{Q_h} = \frac{Q_h - Q_c}{Q_h} = 1 - \frac{Q_c}{Q_h} .
$$

It is a ratio of two energies, so it is a pure number, between $0$ and $1$. For an engine running steadily, dividing each energy by the duration of a cycle gives the same relations between powers: $\dot W = \dot Q_h - \dot Q_c$ and $\eta = \dot W/\dot Q_h$.

Two limits are worth checking. If $Q_c = Q_h$, no work is done and $\eta = 0$: heat simply leaks from hot to cold. If $Q_c = 0$, then $\eta = 1$. The first law has no objection to that second case, but the [Kelvin–Planck statement](kelvin-planck-statement.md) of the second law excludes it. [Carnot's theorem](carnot-theorem.md) goes further and gives the ceiling, $\eta \le 1 - T_c/T_h$.

## Worked examples

**A power plant.** A plant delivers $500\unit{MW}$ with $\eta = 0.38$. The heat it needs from its fuel is

$$
\dot Q_h = \frac{\dot W}{\eta} = \frac{500\unit{MW}}{0.38} = 1316\unit{MW},
$$

and it must get rid of $\dot Q_c = 1316 - 500 = 816\unit{MW}$, more than it sells. Suppose a river carries this away, with $40\unit{m^3}$ of water, or $4.0\times10^4\unit{kg}$, passing each second. With the specific heat of water, $4186\unit{J/(kg\,K)}$, the water warms by

$$
\Delta T = \frac{8.16\times10^8}{4.0\times10^4 \times 4186} = 4.9\unit{K} .
$$

That is enough to harm river life, which is one reason why plants use cooling towers.

**A car.** At a steady $100\unit{km/h}$ a car needs, say, $20\unit{kW}$ from an engine with $\eta = 0.30$. The fuel must release $20/0.30 = 66.7\unit{kW}$. Petrol yields about $32\unit{MJ}$ per litre, so in an hour the engine burns $66.7\times10^3 \times 3600/(32\times10^6) = 7.5$ litres: a familiar consumption for $100\unit{km}$. The other $46.7\unit{kW}$ leaves through the exhaust and the radiator.

## Typical efficiencies

| Engine | $\eta$ |
|---|---|
| steam engine (19th century) | $5$ – $15\,\%$ |
| petrol car engine | $25$ – $35\,\%$ |
| diesel engine | $35$ – $45\,\%$ |
| coal power plant | about $40\,\%$ |
| combined-cycle gas plant | about $60\,\%$ |

These are rounded, typical values; individual machines vary. Among engines of one kind, those that receive their heat hotter tend to do better. Between kinds other losses matter too: burning petrol is far hotter than the steam in a power plant, yet the petrol engine is less efficient.

In an **external-combustion** engine, such as a steam turbine, the working fluid is heated through a wall, so the wall material limits $T_h$. In an **internal-combustion** engine the fuel burns inside the working fluid, which can be briefly much hotter than the metal around it. Idealized versions are treated in the pages on the [Otto](otto-cycle.md), [Diesel](diesel-cycle.md), and [Stirling and Brayton](stirling-and-brayton-cycles.md) cycles.

## Engines in series

The last row of the table comes from a simple idea: use the waste heat of one engine to feed another. Let engine 1 have efficiency $\eta_1$ and take in $Q$. It does work $\eta_1Q$ and rejects $(1 - \eta_1)Q$. If all of that enters engine 2, of efficiency $\eta_2$, the second does work $\eta_2(1 - \eta_1)Q$. The overall efficiency is the total work divided by $Q$:

$$
\eta = \eta_1 + \eta_2(1 - \eta_1) = \eta_1 + \eta_2 - \eta_1\eta_2 .
$$

![Energy flow in two engines in series, with band widths to scale: of 100 J of fuel heat a gas turbine turns 40 J into work, and its hot exhaust feeds a steam cycle that extracts another 21 J, leaving 39 J of waste heat.](../../../figures/thermodynamics/second-law/combined-cycle-energy-flow.svg)

With a gas turbine at $\eta_1 = 0.40$ and a steam cycle at $\eta_2 = 0.35$, the overall value is $0.40 + 0.35\times0.60 = 0.61$. Note that the efficiencies do not add: the second engine sees only what the first leaves. As a check, with $\eta_2 = 0$ the formula returns $\eta_1$, and the total can never exceed $1$.

## Common mistakes

- **Dividing by the wrong heat.** The efficiency is $W/Q_h$, not $W/Q_c$ and not $W/(Q_h - Q_c)$, which always equals $1$.
- **Blaming all the rejected heat on friction.** Friction makes things worse, but even a perfect, frictionless engine between two reservoirs rejects heat.
- **Calling an electric motor a heat engine.** It converts electrical work into mechanical work, takes in no heat, and is not subject to the same limit.
- **Reading efficiency as power.** An engine can be very efficient and very weak; $\eta$ says nothing about how fast the work is delivered.

## Connections

This page builds on [cyclic processes](../first-law/cyclic-processes.md). The ideal engine between two reservoirs is the [Carnot cycle](carnot-cycle.md). Run an engine backwards and it becomes a [refrigerator or heat pump](refrigerators-and-heat-pumps.md).
