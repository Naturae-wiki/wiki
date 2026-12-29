---
id: energy-engineering/thermal-power-and-refrigeration/internal-combustion-engines
title: Internal combustion engines
summary: "Four-stroke spark and compression ignition engines: mean effective pressure, efficiencies, knock and turbocharging."
prerequisites: [energy-engineering/thermal-power-and-refrigeration/combustion, thermodynamics/second-law/otto-cycle, thermodynamics/second-law/diesel-cycle]
tags: [engines, mean-effective-pressure, knock, turbocharging]
aliases: [motori a combustione interna, motori alternativi, pressione media effettiva]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Mean effective pressure"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mean_effective_pressure
    license: CC-BY-SA-4.0
    note: "Checked, mean effective pressure only: independent of displacement, torque per displacement, brake and indicated values, pumping part, 1.3 MPa typical maximum for unboosted petrol cars."
---

A piston engine is an air pump with a fire inside. In each cycle it draws in some air, burns fuel in it, lets the hot gas push the piston, and throws the gas out. Two questions then describe almost everything about its performance. How much air can it take in per cycle? And how much of the energy of the fuel burned in that air becomes work? The ideal [Otto](../../thermodynamics/second-law/otto-cycle.md) and [Diesel](../../thermodynamics/second-law/diesel-cycle.md) cycles answer part of the second question. This page adds the quantities used to describe real engines, and the two things that limit them: friction and breathing on one side, knock on the other.

## Two ways of lighting the fire

A **four-stroke** engine needs two turns of the crankshaft per cycle: intake, compression, power, exhaust. The two main families differ in how burning starts and how the load is controlled.

| | Spark ignition (petrol) | Compression ignition (diesel) |
|---|---|---|
| Compressed gas | air and fuel, usually premixed | air, sometimes with recirculated exhaust |
| Start of burning | spark, then a travelling flame | fuel injected into hot air ignites by itself |
| Load control | amount of mixture, often by a throttle | amount of fuel, with little throttling |
| Air-fuel ratio | near the chemically correct value | excess of air |
| Limit on compression | knock | peak pressure, friction, heat loss |

The chemically correct, or stoichiometric, ratio is explained in [combustion](combustion.md). For petrol it is about $14.7\unit{kg}$ of air per kilogram of fuel. Exhaust treatment with a three-way catalyst requires the mixture to stay close to it. A diesel cannot use all its air, because fuel and air must mix during the burning; with too little spare air it makes soot.

## Mean effective pressure

The torque of an engine depends on its size, so torque alone says little about how well the engine is used. Divide the work per cycle by the volume swept by the pistons, and the size drops out.

Let $V_d$ be the total **swept volume** in $\mathrm{m^3}$, and $W_b$ the work delivered at the shaft per cycle in joules. The **brake mean effective pressure** is

$$
p_\text{me} = \frac{W_b}{V_d} .
$$

It is a pressure, because $\mathrm{J/m^3} = \mathrm{N/m^2}$. It is the constant pressure which, acting on the piston during the power stroke alone, would do the same work. It is not the average of the real pressure over time.

Let $n$ be the shaft speed in revolutions per second and $M$ the mean torque in $\mathrm{N\,m}$. In a four-stroke engine there are $n/2$ cycles per second, so the power is

$$
P_b = p_\text{me}\,V_d\,\frac n2 .
$$

The same power is $P_b = 2\pi n M$. Equate the two and cancel $n$:

$$
p_\text{me} = \frac{4\pi M}{V_d} .
$$

Torque and mean effective pressure are therefore the same information; power also needs speed. In a two-stroke engine each turn is a cycle, and $4\pi$ becomes $2\pi$.

The work done by the gas on the piston is larger than $W_b$. It is the area of the pressure-volume loop, called the **indicated** work, and dividing it by $V_d$ gives the indicated mean effective pressure. The difference is lost to friction and to driving auxiliaries. The ratio $\eta_m = W_b/W_i$ is the **mechanical efficiency**.

![Computed pressure-volume diagrams of a spark-ignition engine with compression ratio 10, for a simplified model without heat loss. Top: at full load the dashed rectangle has the same area as the shaded loop, and its height, 12.2 bar, is the mean effective pressure of that loop. Bottom: at part load, on logarithmic scales, the throttle holds the intake at 0.45 bar. The dashed pumping loop costs 0.60 bar, against 5.6 bar gained in the upper loop.](../../../figures/energy-engineering/thermal-power-and-refrigeration/indicator-diagrams-and-mep.svg)

The lower diagram shows why petrol engines are less efficient at low load. The throttle makes the piston draw against a partial vacuum, and in the figure the pumping work takes $11\%$ of the work of the main loop. Friction, which changes little with load, also weighs more when the output is small.

## What fixes the output

Three ratios connect the fuel to the shaft.

- The **brake efficiency** $\eta_b = P_b/(\dot m_f H)$, where $\dot m_f$ is the fuel flow in $\mathrm{kg/s}$ and $H$ the lower heating value in $\mathrm{J/kg}$. It is the product of $\eta_m$ and the indicated efficiency $\eta_i$.
- The **volumetric efficiency** $\eta_v = m_a/(\rho_a V_d)$: the mass of air $m_a$ taken in per cycle, divided by the mass that would fill the swept volume at the density $\rho_a$ of the air outside the cylinder.
- The **air-fuel ratio** $\alpha = m_a/m_f$, by mass.

The work per cycle is $W_b = \eta_b\,m_f H$. Substitute $m_f = m_a/\alpha$ and $m_a = \eta_v\rho_aV_d$, then divide by $V_d$:

$$
p_\text{me} = \eta_b\,\eta_v\,\frac{\rho_a H}{\alpha} .
$$

The swept volume has cancelled. To get more torque from a given size, one can convert better, breathe better, or start with denser air. The last is by far the largest lever, and it is what a turbocharger pulls.

## Worked example

A four-cylinder petrol engine with $V_d = 2.0\unit{L}$ gives $170\unit{N\,m}$ at $4000$ revolutions per minute while burning $4.75\unit{g/s}$ of petrol, with $H = 44\unit{MJ/kg}$ and $\alpha = 14.7$. The air outside is at $100\unit{kPa}$ and $25\unit{^\circ C}$, so $\rho_a = 1.169\unit{kg/m^3}$.

- **Power:** $n = 66.7\unit{s^{-1}}$ and $P_b = 2\pi \times 66.7 \times 170 = 71.2\unit{kW}$.
- **Mean effective pressure:** $4\pi \times 170/0.0020 = 1.07\unit{MPa}$, or $10.7\unit{bar}$.
- **Efficiency:** the fuel supplies $0.00475 \times 44\times10^6 = 209\unit{kW}$, so $\eta_b = 71.2/209 = 0.341$. Expressed as fuel per unit of work, this is $240\unit{g/kWh}$.
- **Breathing:** the air flow is $14.7 \times 4.75 = 69.8\unit{g/s}$. The pistons sweep $0.0020 \times 33.3 = 0.0667\unit{m^3/s}$, which could hold $77.9\unit{g/s}$. So $\eta_v = 0.896$.
- **Check:** $\rho_aH/\alpha = 3.50\unit{MJ/m^3}$, and $0.341 \times 0.896 \times 3.50 = 1.07\unit{MPa}$, as before.

If the mechanical efficiency is $0.87$, the indicated efficiency is $0.341/0.87 = 0.392$. An ideal Otto cycle with compression ratio $r = 10$ and $\gamma = 1.3$, a fair value for hot gas, gives $1 - 10^{-0.3} = 0.499$. Heat lost to the walls, the finite time of burning and pumping account for much of the gap.

## Knock

After the spark, a flame crosses the chamber in a few milliseconds or less. The unburned mixture ahead of it, the **end gas**, is squeezed by the burned gas and heats up. If it stays hot for long enough it ignites by itself, almost at once. The pressure jump rings through the cylinder and can damage the piston. This is **knock**. It is a race between the flame and the chemical delay of the end gas, and that delay shortens steeply as temperature rises.

The starting temperature matters more than it seems. For compression with exponent $1.3$, $T_2 = T_1r^{0.3}$, and with $r = 10$ every kelvin at the intake becomes about two kelvins at the end:

- intake at $298\unit{K}$: $T_2 = 595\unit{K}$;
- intake at $323\unit{K}$: $T_2 = 645\unit{K}$.

Further compression by the flame comes on top. Against knock one can use fuel with a higher octane number, a lower $r$, a compact chamber that the flame crosses quickly, cooler intake air, or a later spark. The later spark lowers the peak pressure but also the efficiency.

## Turbocharging

Hot exhaust still has pressure and energy to give. A **turbocharger** expands it in a small turbine, which drives a compressor in the intake. The figure of interest is the density of the air delivered, not its pressure, because compression also heats it.

Let the pressure ratio be $\pi_c = 2.0$ and the isentropic efficiency of the compressor $\eta_c = 0.75$. With $\gamma = 1.4$ for cold air, starting from $T_1 = 298\unit{K}$,

$$
T_2 = T_1\left[1 + \frac{\pi_c^{(\gamma-1)/\gamma} - 1}{\eta_c}\right] = 298\left[1 + \frac{1.219 - 1}{0.75}\right] = 385\unit{K} .
$$

The density rises by $2.0 \times 298/385 = 1.55$, not by $2$. An **intercooler** that brings the air back to $323\unit{K}$, if its pressure drop is neglected, raises the gain to $1.85$. If the efficiencies and $\alpha$ stayed the same, the torque of the example would go from $170$ to about $314\unit{N\,m}$. The compressor needs $c_p(T_2 - T_1) = 1005 \times 87.1 = 87.5\unit{kJ}$ per kilogram of air, only $2.9\%$ of the $2990\unit{kJ}$ released by the fuel burned with it.

The intercooler also protects against knock. Without it, air at $385\unit{K}$ would reach about $770\unit{K}$ at the end of compression, with $r = 10$. Boosted petrol engines may still need a lower $r$ or a later spark. In a diesel there is no premixed end gas to knock, so boost is limited mainly by the stresses and temperatures the parts can stand.

## Common mistakes and limits

- **Using $n$ instead of $n/2$.** A four-stroke cycle takes two turns. The error doubles the power.
- **Comparing engines by torque without the size.** Compare mean effective pressures.
- **Expecting maximum torque, power and efficiency at the same speed.** Power is torque times speed, so it keeps rising after the torque has begun to fall, as long as the fall is slower than the rise in speed.
- **Taking octane number for energy content.** It measures resistance to knock.
- **Forgetting which heating value is used.** Efficiencies based on the higher heating value are lower numbers for the same engine.

The same balance between compression work and useful work, in steady flow instead of cycles, governs [gas turbines](gas-turbines-and-combined-cycles.md).
