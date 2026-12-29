---
id: aerospace-engineering/propulsion/jet-engines
title: "Jet engines"
summary: "Thrust from momentum change, turbojets and turbofans, bypass ratio, propulsive and thermal efficiency."
prerequisites: [energy-engineering/thermal-power-and-refrigeration/gas-turbines-and-combined-cycles, mechanics/newtonian-dynamics/momentum]
tags: [jet-engines, turbofan, propulsion, propulsive-efficiency]
aliases: [motore a reazione, turboreattore, turbofan]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Propulsive efficiency
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Propulsive_efficiency
    license: CC-BY-SA-4.0
    note: "Checked in words: overall efficiency as product of cycle and propulsive efficiency, always below one, and the gain from accelerating much air by a small amount."
---
A jet engine takes in air, adds energy to it and throws it out backwards faster than it came in. The engine pushes the air backwards, so the air pushes the engine forwards. The same push can be made in two ways: give a large increase of speed to a little air, or a small increase to a lot of air. The second needs less energy. This single fact explains why airliners have engines with a wide fan at the front, most of whose air never passes through a flame.

## Thrust from momentum change

Look at the engine from the aircraft. Air arrives at the flight speed $V$ with mass flow $\dot m$, in $\mathrm{kg/s}$, and leaves at the jet speed $v_e$, both measured relative to the engine. Fuel is added at the rate $\dot m_f$. In each second the momentum of the stream changes from $\dot mV$ to $(\dot m + \dot m_f)v_e$. The rate of change of [momentum](../../mechanics/newtonian-dynamics/momentum.md) equals the force on the gas, and the opposite force acts on the engine.

If the pressure $p_e$ in the exit area $A_e$ differs from the pressure $p_a$ of the surrounding air, that difference pushes too. The **net thrust**, in $\mathrm{N}$, is

$$
F = (\dot m + \dot m_f)\,v_e - \dot mV + (p_e - p_a)A_e .
$$

The fuel flow is usually a few percent of the air flow through the combustor or less, and many subsonic nozzles expand the gas nearly to $p_a$. The rest of this page therefore uses

$$
F = \dot m\,(v_e - V) .
$$

The term $\dot mV$ is called **ram drag**: air that was at rest in the atmosphere must first be taken along by the engine. At rest on the runway it is zero.

## Turbojet and turbofan

The **core** of the engine is a [gas turbine](../../energy-engineering/thermal-power-and-refrigeration/gas-turbines-and-combined-cycles.md) working on the [Brayton cycle](../../thermodynamics/second-law/stirling-and-brayton-cycles.md). A compressor raises the pressure of the air, fuel burns in it at nearly constant pressure, and the hot gas expands through a turbine that drives the compressor through a shaft. Hot gas at a given pressure ratio yields more work than cold gas absorbs, so after the turbine some pressure is left.

- In a **turbojet** all this remaining energy accelerates the core gas in the nozzle. The jet is thin and very fast.
- In a **turbofan** further turbine stages take out much of the remaining energy and drive a fan. The fan moves a second, unheated stream round the core. The **bypass ratio** $B$ is the mass flow round the core divided by the mass flow $\dot m_c$ through it, so the total is $\dot m = (1 + B)\,\dot m_c$.

![Section through a turbofan with separate jets, as a scheme and not to scale. All the air passes the fan. A small part goes through the compressor, the combustor and the turbine, which drives the compressor and the fan. The larger part flows round the core in the bypass duct.](../../../figures/aerospace-engineering/propulsion/turbofan-layout.svg)

## Three efficiencies

**Thermal efficiency.** Fuel with heating value $H$, in $\mathrm{J/kg}$, releases heat at the rate $\dot m_fH$. The useful product of the engine as a heat engine is the increase of kinetic energy of the stream:

$$
P = \tfrac12\dot m\,(v_e^2 - V^2), \qquad \eta_\text{th} = \frac{P}{\dot m_fH} .
$$

**Propulsive efficiency.** The thrust does work on the aircraft at the rate $FV$. Divide by $P$ and factor the difference of squares:

$$
\eta_\text{p} = \frac{FV}{P} = \frac{\dot m\,(v_e - V)\,V}{\tfrac12\dot m\,(v_e - V)(v_e + V)} = \frac{2}{1 + v_e/V} .
$$

The missing power is easy to locate. Subtracting,

$$
P - FV = \tfrac12\dot m\,(v_e - V)\left[(v_e + V) - 2V\right] = \tfrac12\dot m\,(v_e - V)^2 ,
$$

which is the kinetic energy of the jet seen from the ground, where the air was at rest. A fast jet leaves a lot of moving air behind.

**Overall efficiency.** The product compares useful work with the heat of the fuel:

$$
\eta_o = \frac{FV}{\dot m_fH} = \eta_\text{th}\,\eta_\text{p} .
$$

It fixes the **thrust-specific fuel consumption**, the fuel flow per unit thrust: $\dot m_f/F = V/(\eta_oH)$.

## Why bypass helps

Keep the core and its power $P$ fixed and spread that power over more air. From the definition of $P$, if both streams leave at the same speed,

$$
v_e = \sqrt{V^2 + \frac{2P}{(1 + B)\,\dot m_c}}, \qquad F = \eta_\text{p}\,\frac PV .
$$

As $B$ grows, $v_e$ falls towards $V$, $\eta_\text{p}$ rises towards 1, and the thrust rises towards the limit $P/V$. Both panels of the figure show this. The gain is large at first and then small.

![Ideal effect of the bypass ratio, without losses in the fan. Left: propulsive efficiency falls as the jet becomes faster than the aircraft; the marks show a core of fixed power with bypass ratios 0, 5 and 10 at 250 m/s. Right: thrust of the same core against bypass ratio, approaching the dashed limit of power divided by flight speed.](../../../figures/aerospace-engineering/propulsion/propulsive-efficiency-and-bypass.svg)

Equal speeds are the best choice for a perfect fan. For one stream, $\dd F = \dot m\,\dd v$ and $\dd P = \dot mv\,\dd v$, so one extra watt gives a thrust $\dd F/\dd P = 1/v$. If one stream were slower, moving power to it would increase the total. With real losses only a fraction $\eta_\text{b}$ of the power taken from the core reaches the bypass stream. The balance is then $\eta_\text{b}/v_\text{b} = 1/v_\text{c}$, so the bypass jet should be slower than the core jet by the factor $\eta_\text{b}$.

## Worked example

A core takes $\dot m_c = 50\unit{kg/s}$ at $V = 250\unit{m/s}$. Used as a turbojet it gives $v_e = 900\unit{m/s}$. Take $\eta_\text{th} = 0.45$ and $H = 43\unit{MJ/kg}$.

**Power and fuel.** $P = \tfrac12\cdot50\,(900^2 - 250^2) = 18.7\unit{MW}$. The heat needed is $18.7/0.45 = 41.5\unit{MW}$, so $\dot m_f = 0.966\unit{kg/s}$, which is $1.9\,\%$ of the core air. Neglecting it was reasonable.

**Turbojet.** $F = 50\,(900 - 250) = 32.5\unit{kN}$.

**Turbofan with $B = 10$.** The same power is spread over $550\unit{kg/s}$:

$$
v_e = \sqrt{250^2 + \frac{2\times18.69\times10^6}{550}} = 361\unit{m/s}, \qquad F = 550\times111.2 = 61.2\unit{kN} .
$$

| | turbojet | ideal turbofan, $B = 10$ |
|---|---|---|
| jet speed | $900\unit{m/s}$ | $361\unit{m/s}$ |
| thrust | $32.5\unit{kN}$ | $61.2\unit{kN}$ |
| $\eta_\text{p}$ | $0.435$ | $0.818$ |
| $\eta_o$ | $0.196$ | $0.368$ |
| power left in the air | $10.6\unit{MW}$ | $3.4\unit{MW}$ |
| fuel per thrust | $29.7\unit{g/(kN\,s)}$ | $15.8\unit{g/(kN\,s)}$ |

The same fuel flow gives $88\,\%$ more thrust. With $\eta_\text{b} = 0.85$ the best speeds are $403\unit{m/s}$ for the core jet and $343\unit{m/s}$ for the bypass jet, and the thrust is $54.1\unit{kN}$. The losses cost $12\,\%$ of the ideal thrust, but the advantage over the turbojet stays large.

**Balance check.** For the turbojet, $FV = 32\,500\times250 = 8.1\unit{MW}$, and $8.1 + 10.6 = 18.7\unit{MW}$, equal to $P$.

## Checks, mistakes and limits

- **Dimensions.** $\dot mv$ is $\mathrm{(kg/s)(m/s)} = \mathrm N$, a force, and $FV$ is a power.
- **Limit $v_e \to V$.** The propulsive efficiency tends to 1, but at fixed mass flow the thrust tends to zero. Perfect efficiency would need an infinite stream of air.
- **Aircraft at rest.** For $V = 0$ thrust is large but does no work on the aircraft, so $\eta_\text{p} = 0$. The efficiency then says nothing about take-off performance.
- **"The jet pushes against the air behind."** The force arises inside the engine, as pressure on its blades and walls. A rocket works in a vacuum.
- **"A faster jet is a better jet."** It gives more thrust per kilogram of air, but less thrust per watt.
- **Using ground speed.** $V$ is the speed relative to the air.
- **Mixing up the efficiencies.** Higher pressure and temperature in the core mostly improve $\eta_\text{th}$. A higher bypass ratio mostly improves $\eta_\text{p}$.
- **Why not $B = 100$?** A larger fan is heavier, its casing adds drag, and its tips move faster unless it turns more slowly, which often calls for a gearbox. Such costs grow while the gain shrinks. At supersonic speeds a wide fan has high drag and a slow jet cannot give thrust, so low bypass ratios are used there.

## Connections

The open [propeller](../flight-mechanics/propellers.md) carries the same idea further, with a very large air flow and a small speed increase. The work exchanged in each fan, compressor and turbine stage follows from the [Euler turbomachine equation](../../energy-engineering/fluid-machinery/euler-turbomachine-equation.md). The overall efficiency enters directly the [Breguet range equation](../flight-mechanics/breguet-range-equation.md). [Rocket engines](rocket-engines.md) carry their own oxidiser and have no ram drag.
