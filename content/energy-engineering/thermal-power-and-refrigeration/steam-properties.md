---
id: energy-engineering/thermal-power-and-refrigeration/steam-properties
title: Properties of steam
summary: Saturated and superheated steam, quality, steam tables, and the enthalpy-entropy diagram.
prerequisites: [thermodynamics/thermodynamic-phase-transitions/phase-diagrams, thermodynamics/thermodynamic-potentials/enthalpy]
tags: [steam, phase-change, thermodynamic-properties, enthalpy-entropy-diagram]
aliases: [proprietà del vapore d'acqua, titolo del vapore, diagramma di Mollier]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Vapor quality
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Vapor_quality
    license: CC-BY-SA-4.0
    note: "Checked: quality as the vapour mass fraction of a saturated mixture, its use for h, s, v and u, and that it has no meaning for compressed liquid or superheated vapour."
---

Heat water in a cylinder under a piston that keeps the pressure constant. First the liquid warms. Then it starts to boil, and while it boils the temperature stays fixed: the heat turns liquid into vapour instead. When the last drop has gone, the temperature rises again. These three stages, liquid, boiling mixture and dry vapour, need three different ways of fixing the state of the water. An engineer who designs a boiler or a turbine must know which stage the water is in, and then find its volume, energy and entropy. Near boiling the ideal gas law can be badly wrong, so the values come from measured data, collected in **steam tables** or in software.

## The regions and their names

At each pressure $P$ between the triple-point pressure (about $0.6\unit{kPa}$) and the critical pressure, water boils at one temperature, the **saturation temperature** $T_\text{sat}(P)$. This is the vaporisation curve of the [phase diagram](../../thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md). The names of the states follow from it.

- **Compressed** (or subcooled) **liquid**: $T < T_\text{sat}(P)$.
- **Saturated liquid**: at $T_\text{sat}$, about to boil. Its properties carry the subscript $f$.
- **Wet steam**: saturated liquid and saturated vapour together, both at $T_\text{sat}$.
- **Saturated vapour**, or dry saturated steam: at $T_\text{sat}$, with no liquid left. Its properties carry the subscript $g$.
- **Superheated steam**: $T > T_\text{sat}(P)$. The difference $T - T_\text{sat}$ is the degree of superheat.

The properties used are the specific volume $v$ (in $\mathrm{m^3/kg}$), the specific [enthalpy](../../thermodynamics/thermodynamic-potentials/enthalpy.md) $h = u + Pv$ (in $\mathrm{kJ/kg}$), with $u$ the specific internal energy, and the specific [entropy](../../thermodynamics/second-law/entropy.md) $s$ (in $\mathrm{kJ/(kg\,K)}$). The change from liquid to vapour is written $h_{fg} = h_g - h_f$, and in the same way for the other properties. At constant pressure, $h_{fg}$ is the heat needed to evaporate one kilogram: the [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md).

As the pressure rises, liquid and vapour become more alike. At the **critical point**, about $22.06\unit{MPa}$ and $374\unit{^\circ C}$ for water, they become identical, and $h_{fg}$ falls to zero. Above the critical pressure there is no boiling at a fixed temperature.

## Quality

In a single-phase region, pressure and temperature fix the state. In wet steam they do not, because each one determines the other: at $1\unit{MPa}$ the mixture is at $179.9\unit{^\circ C}$ whether it is nearly all liquid or nearly all vapour. A second, independent property is needed. The usual choice is the **quality** $x$, the fraction of the mass that is vapour:

$$
x = \frac{m_g}{m_f + m_g} .
$$

It has no units, and runs from $0$ (saturated liquid) to $1$ (saturated vapour). The remainder $1 - x$ is the moisture fraction.

To find the enthalpy of the mixture, add those of the two parts. With total mass $m = m_f + m_g$,

$$
m\,h = m_f h_f + m_g h_g .
$$

Divide by $m$, and use $m_g/m = x$ and $m_f/m = 1 - x$:

$$
h = (1 - x)\,h_f + x\,h_g = h_f + x\,h_{fg} .
$$

Volume, internal energy and entropy also add over the two parts, so

$$
v = v_f + x\,v_{fg}, \qquad u = u_f + x\,u_{fg}, \qquad s = s_f + x\,s_{fg} .
$$

Read backwards, any one of these gives the quality, for example $x = (s - s_f)/s_{fg}$.

There is also a link between two columns of the table. For a pure substance, a reversible change satisfies $\dd h = T\dd s + v\dd P$. During boiling at constant pressure $\dd P = 0$ and $T = T_\text{sat}$ is constant. Integrating from saturated liquid to saturated vapour gives

$$
h_{fg} = T_\text{sat}\,s_{fg},
$$

with $T_\text{sat}$ in kelvin. The units agree: $\mathrm{K}$ times $\mathrm{kJ/(kg\,K)}$ is $\mathrm{kJ/kg}$. This is a quick test of a table.

## Reading steam tables

A saturation table has one row for each pressure (or temperature). These rows are computed with the IAPWS-IF97 formulation:

| $P$ (MPa) | $T_\text{sat}$ (°C) | $v_f$ (m³/kg) | $v_g$ (m³/kg) | $h_f$ (kJ/kg) | $h_{fg}$ (kJ/kg) | $h_g$ (kJ/kg) | $s_f$ (kJ/(kg K)) | $s_{fg}$ (kJ/(kg K)) |
|---|---|---|---|---|---|---|---|---|
| 0.01 | 45.81 | 0.001010 | 14.671 | 191.8 | 2392.1 | 2583.9 | 0.6492 | 7.4997 |
| 0.1 | 99.61 | 0.001043 | 1.6940 | 417.4 | 2257.5 | 2674.9 | 1.3026 | 6.0562 |
| 1 | 179.89 | 0.001127 | 0.19435 | 762.7 | 2014.4 | 2777.1 | 2.1384 | 4.4465 |
| 10 | 311.00 | 0.001453 | 0.01803 | 1407.9 | 1317.6 | 2725.5 | 3.3603 | 2.2556 |

Test the row at $1\unit{MPa}$: $T_\text{sat}\,s_{fg} = 453.04 \times 4.4465 = 2014.4\unit{kJ/kg}$, which is $h_{fg}$.

A superheated table has two entries, pressure and temperature. At $1\unit{MPa}$ it gives $h = 3051.7\unit{kJ/kg}$ at $300\unit{^\circ C}$ and $3264.4\unit{kJ/kg}$ at $400\unit{^\circ C}$. For $350\unit{^\circ C}$, interpolate linearly: the midpoint is $3158.1\unit{kJ/kg}$, while direct calculation gives $3158.2\unit{kJ/kg}$.

To choose the table, compare the known property with the saturation values at the given pressure. If $h < h_f$ the water is compressed liquid; if $h_f \le h \le h_g$ it is saturated or wet; if $h > h_g$ it is superheated. The same test works with $s$ or $v$.

Compressed liquid is often missing from short tables. Liquid water is nearly incompressible, so its properties depend mainly on temperature, and

$$
h(P, T) \approx h_f(T) + v_f(T)\,\bigl[P - P_\text{sat}(T)\bigr] .
$$

At $20\unit{^\circ C}$ and $3\unit{MPa}$ this gives $83.9 + 3.0 = 86.9\unit{kJ/kg}$, against an accurate value of $86.7\unit{kJ/kg}$.

## The enthalpy-entropy diagram

The diagram of $h$ against $s$, named after Mollier, shows all these states at once. Its value comes from what steady-flow devices do. If changes of kinetic and potential energy are negligible, an adiabatic turbine delivers per kilogram the drop in $h$, which is a vertical distance on the diagram. If the turbine is also reversible, $s$ is constant and the process is a vertical line. An adiabatic throttle valve does no work, so it leaves $h$ unchanged: its end states lie at the same height.

![Enthalpy-entropy diagram of water. The thick curve is the saturation line, with liquid to the left of the critical point and vapour to the right. Thin solid lines have constant pressure, the dashed line constant temperature, and dotted lines constant quality. The arrow from A to B is the reversible adiabatic expansion of the worked example.](../../../figures/energy-engineering/thermal-power-and-refrigeration/steam-enthalpy-entropy-diagram.svg)

The slope of a constant-pressure line follows from $\dd h = T\dd s + v\dd P$ with $\dd P = 0$: it is $T$, in kelvin. In the wet region the temperature is fixed along such a line, so the line is straight. In the superheated region $T$ rises and the line bends upwards. The $400\unit{^\circ C}$ line becomes nearly horizontal on the right, at low pressure. There steam approaches an ideal gas, whose enthalpy depends on temperature alone.

## Worked examples

**Expansion in a turbine.** Steam at $3\unit{MPa}$ and $400\unit{^\circ C}$ (state A) has $h_A = 3231.6\unit{kJ/kg}$ and $s_A = 6.9233\unit{kJ/(kg\,K)}$. It expands reversibly and adiabatically to $0.01\unit{MPa}$ (state B). At that pressure $s_f < s_A < s_g$, so B is wet steam:

$$
x_B = \frac{6.9233 - 0.6492}{7.4997} = 0.837, \qquad
h_B = 191.8 + 0.8366 \times 2392.1 = 2193.0\unit{kJ/kg} .
$$

The work delivered is $h_A - h_B = 1038.6\unit{kJ/kg}$. The outlet steam carries $16.3\%$ of its mass as liquid. Droplets at this level can erode turbine blades, one reason for the changes made to the basic [Rankine cycle](rankine-cycle.md).

**Measuring quality.** A thermometer and a pressure gauge in a pipe of wet steam cannot give $x$. A throttling calorimeter can: a small sample passes through a valve and becomes superheated. Suppose the pipe is at $1\unit{MPa}$ and the sample leaves at $0.1\unit{MPa}$ and $110\unit{^\circ C}$, where the superheated table gives $h = 2696.3\unit{kJ/kg}$. Since $h$ is unchanged,

$$
x = \frac{2696.3 - 762.7}{2014.4} = 0.960 .
$$

The method has a limit. If the sample leaves wet, its pressure and temperature again fail to fix its state. Here the outlet enthalpy must exceed $2674.9\unit{kJ/kg}$, which requires $x > 0.949$ in the pipe.

## Common mistakes and limits

- **Quality is a mass fraction, not a volume fraction.** At $1\unit{MPa}$ and $x = 0.10$, the vapour is a tenth of the mass but fills about $95\%$ of the volume.
- **Quality belongs to saturated mixtures.** If the formula gives $x > 1$ or $x < 0$, the state is not wet: go to the superheated or compressed-liquid data.
- **The ideal gas law is not a general substitute.** With $R = 0.4615\unit{kJ/(kg\,K)}$, it overestimates $v_g$ by $0.3\%$ at $0.01\unit{MPa}$, but by about $50\%$ at $10\unit{MPa}$.
- **Zero is a convention.** Steam tables usually set $u$ and $s$ of the saturated liquid to zero at the triple point. Other sources may use another zero, so do not mix absolute values from different tables. Differences between two states do not depend on the choice.
- **Tables describe equilibrium.** Steam that expands very fast can stay dry for a short time below $T_\text{sat}$, and the tables do not describe that state.

The same method, with other numbers, serves the refrigerants of [vapour-compression refrigeration](vapour-compression-refrigeration.md). The behaviour of water vapour mixed with air is treated in [psychrometrics](psychrometrics.md). How $T_\text{sat}$ changes with pressure is explained by the [Clausius-Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md).
