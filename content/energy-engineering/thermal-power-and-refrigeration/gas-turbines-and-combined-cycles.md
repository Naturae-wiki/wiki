---
id: energy-engineering/thermal-power-and-refrigeration/gas-turbines-and-combined-cycles
title: "Gas turbines and combined cycles"
summary: "Real Brayton cycles with component losses, the best pressure ratio, regeneration, and heat recovery in a steam cycle."
prerequisites: [thermodynamics/second-law/stirling-and-brayton-cycles, energy-engineering/thermal-power-and-refrigeration/rankine-cycle]
tags: [gas-turbine, brayton-cycle, combined-cycle, heat-recovery]
aliases: ["turbine a gas", "cicli combinati", "ciclo combinato gas-vapore"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Combined cycle power plant"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Combined_cycle_power_plant
    license: CC-BY-SA-4.0
    note: "Checked: exhaust at 450 to 650 °C, simple cycle about 43 % and combined up to 64 %, example set of 270 MW gas and 130 MW steam, boilers with two pressure levels."
---

A gas turbine takes in air, compresses it, heats it by burning fuel in it, and lets it expand through a turbine. Two facts shape its design. First, the compressor consumes a large share of what the turbine produces, so small losses in either machine cost much of the output. Second, the exhaust is still very hot. That heat can warm the air before the burner, or it can raise steam for a second engine. The second choice gives the **combined cycle**, one of the most efficient ways known to turn the heat of a fuel into work on a large scale.

## The cycle with real components

The ideal [Brayton cycle](../../thermodynamics/second-law/stirling-and-brayton-cycles.md) has states 1 (compressor inlet), 2 (compressor outlet), 3 (turbine inlet) and 4 (turbine outlet). Model the working fluid as air with constant specific heat $c_p$ (in $\mathrm{J/(kg\,K)}$) and ratio $\gamma$, and neglect the mass of the fuel. All works and heats below are positive magnitudes per kilogram of air. Define

- the **pressure ratio** $r_p = p_2/p_1$;
- the exponent $k = (\gamma - 1)/\gamma$, which is $2/7$ for $\gamma = 1.4$;
- the **isentropic efficiencies** $\eta_c$ and $\eta_t$, which compare the real compressor and turbine with reversible adiabatic ones between the same pressures;
- the relative pressure loss $\delta$ of the combustor, so the turbine expands from $(1 - \delta)p_2$ to $p_1$.

A reversible compression would reach $T_1r_p^k$. The real one needs more work by the factor $1/\eta_c$, and the turbine gives less by the factor $\eta_t$:

$$
T_2 = T_1 + \frac{T_1\,(r_p^k - 1)}{\eta_c}, \qquad
T_4 = T_3 - \eta_t T_3\left\{1 - \left[(1 - \delta)\,r_p\right]^{-k}\right\} .
$$

By the [first law](../../thermodynamics/first-law/first-law-of-thermodynamics.md) for steady flow, the works are $w_c = c_p(T_2 - T_1)$ and $w_t = c_p(T_3 - T_4)$, and the heat supplied is $q = c_p(T_3 - T_2)$. The net work is $w = w_t - w_c$ and the efficiency is $\eta_g = w/q$.

## The best pressure ratio

There are two different optima, one for work and one for efficiency.

**Greatest work per kilogram.** Set $\delta = 0$ and call $a = r_p^k$. Then

$$
\frac{w}{c_p} = \eta_tT_3\left(1 - \frac1a\right) - \frac{T_1}{\eta_c}(a - 1) .
$$

The derivative with respect to $a$ is $\eta_tT_3/a^2 - T_1/\eta_c$. It vanishes at $a^2 = \eta_c\eta_tT_3/T_1$, so

$$
r_{p,w} = \left(\eta_c\eta_t\,\frac{T_3}{T_1}\right)^{1/(2k)} .
$$

The second derivative is negative, so this is a maximum. It sets the size of the machine: more work per kilogram means less air to handle.

**Greatest efficiency.** With losses, $\eta_g$ also has a maximum, at a higher ratio. Near $r_{p,w}$ the work hardly changes with $r_p$, while the heat required keeps falling because the air leaves the compressor hotter. The figure shows the result for $T_1 = 300\unit{K}$, $\eta_c = \eta_t = 0.88$ and $\delta = 0.04$. For $T_3 = 1300\unit{K}$ the best ratio is about $18$, with an efficiency of $35.5\%$. For $1600\unit{K}$ it is about $31$, with $41.8\%$. A hotter turbine inlet is the main route to better gas turbines, and [creep](../../materials-engineering/mechanical-behaviour/creep-of-materials.md) of the blades sets the limit. This is why blades are made of superalloys and cooled with air taken from the compressor.

![Top: efficiency of a gas turbine with component losses against pressure ratio, for three turbine inlet temperatures. The upper left curve adds a regenerator to the 1600 K case and ends where the exhaust is no hotter than the compressed air. The dot is the worked example. Bottom: heat recovery in the example, with the temperatures of gas and water against the heat exchanged per kilogram of gas; the gas leaves at 174 °C.](../../../figures/energy-engineering/thermal-power-and-refrigeration/gas-turbine-efficiency-and-heat-recovery.svg)

## Regeneration

If $T_4 > T_2$, a [heat exchanger](../engineering-heat-transfer/heat-exchangers.md) can pass heat from the exhaust to the compressed air. Its **effectiveness** $\varepsilon$ is the fraction of the possible temperature rise that it achieves. The air enters the burner at $T_2 + \varepsilon(T_4 - T_2)$, so

$$
q = c_p\left[T_3 - T_2 - \varepsilon(T_4 - T_2)\right] .
$$

The work does not change, apart from extra pressure losses neglected here. At $r_p = 8$ and $T_3 = 1600\unit{K}$, the temperatures are $T_2 = 577\unit{K}$ and $T_4 = 978\unit{K}$. With $\varepsilon = 0.8$ the efficiency rises from $33.7\%$ to $49.1\%$. The gain shrinks as $r_p$ grows, and at $r_p = 21.9$ it is zero, because then $T_4 = T_2$. A regenerator therefore suits small machines with low pressure ratios. In large ones it would be bulky, and there is a better use for the exhaust.

## The combined cycle

Let the exhaust pass through a **heat recovery steam generator**, a boiler without a flame, that feeds a [Rankine cycle](rankine-cycle.md) of efficiency $\eta_s$. The gas turbine rejects the heat $(1 - \eta_g)q$. If a fraction $\varphi$ of it reaches the water, the steam cycle adds the work $\eta_s\varphi(1 - \eta_g)q$. Dividing the total work by $q$,

$$
\eta_{cc} = \eta_g + \varphi\,\eta_s\,(1 - \eta_g) .
$$

What limits $\varphi$? The gas cools along an almost straight line on a graph of temperature against heat, but water boils at constant temperature. The two lines come closest where boiling begins, at the **pinch point**. The gas there must be a few kelvin hotter than the water, or the boiler would need infinite area. This condition fixes how much steam can be made, and hence the temperature at which the gas leaves.

## Worked example

Take the gas turbine above with $T_1 = 300\unit{K}$, $T_3 = 1600\unit{K}$, $r_p = 20$ and $c_p = 1.005\unit{kJ/(kg\,K)}$.

1. **Compressor.** $20^{2/7} = 2.354$, so $T_2 = 300 + 300\cdot1.354/0.88 = 761\unit{K}$ and $w_c = 464\unit{kJ/kg}$.
2. **Turbine.** The expansion ratio is $19.2$. $T_4 = 797\unit{K}$, or $524\unit{^\circ C}$, and $w_t = 807\unit{kJ/kg}$. The compressor absorbs $57\%$ of it.
3. **Efficiency.** $w = 343\unit{kJ/kg}$ and $q = 843\unit{kJ/kg}$, so $\eta_g = 40.7\%$. Without the pressure loss it would be $41.5\%$.
4. **Steam made.** Choose steam at $6\unit{MPa}$ and $480\unit{^\circ C}$ ($h = 3375\unit{kJ/kg}$). Water boils at $275.6\unit{^\circ C}$, with $h = 1214\unit{kJ/kg}$ as saturated liquid. With a pinch of $10\unit{K}$ the gas there is at $285.6\unit{^\circ C}$. The balance above the pinch is $m_s(3375 - 1214) = 1.005\,(524.1 - 285.6)$, so $m_s = 0.111\unit{kg}$ of steam per kilogram of gas.
5. **Stack.** Feedwater arrives with $h = 199\unit{kJ/kg}$ after a condenser at $10\unit{kPa}$. Warming it to saturation cools the gas by another $0.111\,(1214 - 199)/1.005 = 112\unit{K}$, to $174\unit{^\circ C}$. The heat recovered is $352$ of the $500\unit{kJ/kg}$ rejected, so $\varphi = 0.705$.
6. **Steam cycle.** With isentropic efficiencies of $87\%$ for the turbine and $80\%$ for the pump, each kilogram of steam gives $1050\unit{kJ}$ net, and $\eta_s = 33.1\%$. This is $116\unit{kJ}$ per kilogram of gas.
7. **Total.** $(343 + 116)/843 = 54.5\%$. The formula agrees: $0.407 + 0.705\cdot0.331\cdot0.593 = 0.545$.

A plant of $300\unit{MW}$ would need $653\unit{kg/s}$ of air. The gas turbine gives $224\unit{MW}$ and the steam turbine $76\unit{MW}$, a quarter of the total.

The stack is still at $174\unit{^\circ C}$. Large plants recover more by boiling water at two or three pressures. If the gas left at $100\unit{^\circ C}$ and $\eta_s$ stayed the same, $\eta_{cc}$ would reach $57\%$. This estimate is optimistic, since the extra heat arrives at a lower temperature. Hotter turbine inlets, reheat and higher component efficiencies take the best plants above $60\%$.

## Checks, common mistakes and limits

- **Limiting cases.** For $r_p = 1$ and $\delta = 0$ there is no work. For $\varphi = 0$ the combined formula returns $\eta_g$. For $\varphi = 1$ it becomes $1 - (1 - \eta_g)(1 - \eta_s)$, the result for two engines in series.
- **Adding the efficiencies.** $\eta_g + \eta_s$ is wrong, because the steam cycle receives only rejected heat, not fuel heat.
- **Best gas turbine, best plant?** The pressure ratio with the greatest $\eta_g$ is not the best one for a combined cycle. A lower ratio leaves a hotter exhaust, which helps the steam cycle.
- **Ambient temperature.** On a hot day the air is less dense, so less mass enters, and the compressor needs more work per kilogram. Power and efficiency both fall.
- **Constant $c_p$.** The specific heat of air grows with temperature, and combustion gases differ from air. The numbers here show trends and orders of magnitude, not guaranteed performance. Blade cooling also lowers the real efficiency.

The heat $q$ comes from [combustion](combustion.md) with much more air than the fuel needs, which keeps $T_3$ within the limits of the blades. The same core, with the useful output taken as a fast jet, is the [jet engine](../../aerospace-engineering/propulsion/jet-engines.md).
