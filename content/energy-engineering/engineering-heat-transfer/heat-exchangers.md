---
id: energy-engineering/engineering-heat-transfer/heat-exchangers
title: "Heat exchangers"
summary: "Parallel and counter flow, the log mean temperature difference, and the effectiveness-NTU method."
prerequisites: [energy-engineering/engineering-heat-transfer/thermal-resistance-networks, energy-engineering/engineering-heat-transfer/forced-convection-correlations]
tags: [heat-exchanger, lmtd, ntu, counter-flow]
aliases: ["scambiatori di calore", "differenza di temperatura media logaritmica", "metodo efficienza-NTU"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "NTU method"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/NTU_method
    license: CC-BY-SA-4.0
    note: "Checked in words: effectiveness as actual over maximum heat rate, what NTU depends on, and that arrangement does not matter when the capacity ratio is 0."
---

A car radiator, the condenser of a refrigerator and the boiler of a heating system do the same job: they pass heat from one fluid to another without mixing them. The two streams run on opposite sides of a wall, and heat crosses it wherever one side is hotter. A device built for this is a **heat exchanger**. The difficulty is that both temperatures change along the way, so the temperature difference that drives the heat is not a single number. This page finds the right average, and then a method that avoids outlet temperatures altogether.

## Two streams and one wall

Let the hot stream have mass flow rate $\dot m_h$ (in $\mathrm{kg/s}$) and specific heat $c_h$ (in $\mathrm{J/(kg\,K)}$). The product $C_h = \dot m_hc_h$, in $\mathrm{W/K}$, is its **heat capacity rate**: the power needed to change its temperature by one kelvin. Define $C_c$ in the same way for the cold stream. Indices $i$ and $o$ mean inlet and outlet. If no heat is lost to the surroundings, the heat rate $q$ (in $\mathrm{W}$) satisfies

$$
q = C_h\,(T_{h,i} - T_{h,o}) = C_c\,(T_{c,o} - T_{c,i}) .
$$

The stream with the smaller capacity rate has the larger temperature change.

Across a small piece of wall $\dd A$ the heat rate is $\dd q = U\,\Delta T\,\dd A$, where $\Delta T$ is the local difference between the streams and $U$, in $\mathrm{W/(m^2\,K)}$, is the overall coefficient. It collects the two fluid films and the wall as [thermal resistances in series](thermal-resistance-networks.md), and the film coefficients come from [forced convection correlations](forced-convection-correlations.md).

The streams can be arranged in two basic ways. In **parallel flow** both enter at the same end and move together. In **counter flow** they enter at opposite ends and move against each other.

![Temperatures along an exchanger with the same streams, coefficient and area in the two arrangements (the worked example on this page). Arrows show the flow directions. In parallel flow the two curves approach a common temperature. In counter flow the difference stays more even, and the cold stream leaves at 44.6 degrees, hotter than the hot outlet at 40.7 degrees.](../../../figures/energy-engineering/engineering-heat-transfer/exchanger-temperature-profiles.svg)

## The log mean temperature difference

Take counter flow and follow the hot stream from its inlet, end 1, to its outlet, end 2. Over the area $\dd A$ the hot stream cools. The cold stream moves the other way, so its temperature also falls in our direction of travel:

$$
\dd T_h = -\frac{\dd q}{C_h}, \qquad \dd T_c = -\frac{\dd q}{C_c} .
$$

Subtract the two and insert $\dd q = U\,\Delta T\,\dd A$:

$$
\frac{\dd(\Delta T)}{\Delta T} = -U\left(\frac1{C_h} - \frac1{C_c}\right)\dd A .
$$

With $U$, $C_h$ and $C_c$ constant, integrate over the whole area $A$:

$$
\ln\frac{\Delta T_2}{\Delta T_1} = -UA\left(\frac1{C_h} - \frac1{C_c}\right) .
$$

The energy balance gives $1/C_h = (T_{h,i} - T_{h,o})/q$ and $1/C_c = (T_{c,o} - T_{c,i})/q$. Their difference is

$$
\frac{(T_{h,i} - T_{c,o}) - (T_{h,o} - T_{c,i})}{q} = \frac{\Delta T_1 - \Delta T_2}{q} ,
$$

because in counter flow the hot inlet faces the cold outlet. Substitute and solve for $q$:

$$
q = UA\,\Delta T_\text{lm}, \qquad \Delta T_\text{lm} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)} .
$$

This is the **log mean temperature difference** (LMTD). In parallel flow the sign of $\dd T_c$ is reversed and the bracket becomes $1/C_h + 1/C_c$, but the same steps lead to the same formula. The end differences are then $\Delta T_1 = T_{h,i} - T_{c,i}$ and $\Delta T_2 = T_{h,o} - T_{c,o}$.

When $\Delta T_1 = \Delta T_2$ the formula reads $0/0$. In counter flow this happens for $C_h = C_c$: the difference is then the same everywhere, and $\Delta T_\text{lm}$ equals that constant value.

## Effectiveness and NTU

The LMTD is convenient when all four temperatures are known and the area is wanted. If instead the exchanger is given and the outlet temperatures are unknown, the formula needs iteration. The **effectiveness-NTU method** avoids it.

First ask for the largest possible heat rate. No stream can change temperature by more than $T_{h,i} - T_{c,i}$. Only the stream with the smaller capacity rate, $C_\text{min}$, could do so without breaking the energy balance, unless the two rates are equal. So

$$
q_\text{max} = C_\text{min}\,(T_{h,i} - T_{c,i}), \qquad \varepsilon = \frac{q}{q_\text{max}} ,
$$

where $\varepsilon$, between 0 and 1, is the **effectiveness**. Two more dimensionless numbers describe the exchanger: the **number of transfer units** and the capacity ratio,

$$
\mathrm{NTU} = \frac{UA}{C_\text{min}}, \qquad C_r = \frac{C_\text{min}}{C_\text{max}} .
$$

Suppose that the hot stream has the smaller rate; the opposite case gives the same result. In counter flow, measured in units of $T_{h,i} - T_{c,i}$, the hot stream cools by $\varepsilon$ and the cold one warms by $C_r\varepsilon$. The end differences are therefore $\Delta T_2 = 1 - \varepsilon$ and $\Delta T_1 = 1 - C_r\varepsilon$. The integrated equation of the previous section becomes

$$
\frac{1 - \varepsilon}{1 - C_r\varepsilon} = X, \qquad X = e^{-\mathrm{NTU}(1 - C_r)} .
$$

Solving for $\varepsilon$ gives the counter-flow result. For parallel flow the end differences are $1$ and $1 - \varepsilon - C_r\varepsilon$, and the exponent contains $1 + C_r$. Hence

$$
\varepsilon_\text{counter} = \frac{1 - e^{-\mathrm{NTU}(1 - C_r)}}{1 - C_r\,e^{-\mathrm{NTU}(1 - C_r)}}, \qquad
\varepsilon_\text{parallel} = \frac{1 - e^{-\mathrm{NTU}(1 + C_r)}}{1 + C_r} .
$$

For $C_r = 1$ the first becomes $0/0$, and its limit is $\mathrm{NTU}/(1 + \mathrm{NTU})$.

![Effectiveness against NTU. The two dots mark the worked example. Counter-flow curves tend to 1, while parallel-flow curves level off at $1/(1 + C_r)$. When one capacity rate is effectively infinite, $C_r = 0$, the arrangement does not matter.](../../../figures/energy-engineering/engineering-heat-transfer/effectiveness-ntu-curves.svg)

## Worked example

Hot water at $80\,^\circ\mathrm{C}$ and $0.50\unit{kg/s}$ heats cold water at $20\,^\circ\mathrm{C}$ and $0.80\unit{kg/s}$. The area is $A = 3.0\unit{m^2}$, $U = 1000\unit{W/(m^2\,K)}$ and $c = 4180\unit{J/(kg\,K)}$ for both.

The capacity rates are $C_h = 2090\unit{W/K}$ and $C_c = 3344\unit{W/K}$, so $C_\text{min} = C_h$ and $C_r = 0.625$. Then $\mathrm{NTU} = 3000/2090 = 1.435$ and $q_\text{max} = 2090\cdot60 = 125.4\unit{kW}$. In counter flow $X = e^{-1.435\cdot0.375} = 0.584$, and

$$
\varepsilon = \frac{1 - 0.584}{1 - 0.625\cdot0.584} = 0.655 .
$$

| | Counter flow | Parallel flow |
|---|---|---|
| Effectiveness | $0.655$ | $0.556$ |
| Heat rate $q$ | $82.2\unit{kW}$ | $69.7\unit{kW}$ |
| Hot outlet | $40.7\,^\circ\mathrm{C}$ | $46.7\,^\circ\mathrm{C}$ |
| Cold outlet | $44.6\,^\circ\mathrm{C}$ | $40.8\,^\circ\mathrm{C}$ |
| End differences | $35.4$ and $20.7\unit{K}$ | $60.0$ and $5.8\unit{K}$ |
| $\Delta T_\text{lm}$ | $27.4\unit{K}$ | $23.2\unit{K}$ |

The two methods agree: $UA\,\Delta T_\text{lm} = 3000\cdot27.4 = 82.2\unit{kW}$. With the same hardware, counter flow transfers $18\%$ more heat.

Now suppose that the hot water must leave at $40\,^\circ\mathrm{C}$. This requires $\varepsilon = 40/60 = 0.667$ and $q = 83.6\unit{kW}$, and the cold water leaves at $45\,^\circ\mathrm{C}$. In counter flow the end differences are $35$ and $20\unit{K}$, so $\Delta T_\text{lm} = 26.8\unit{K}$ and $A = 83\,600/(1000\cdot26.8) = 3.12\unit{m^2}$. In parallel flow no area is enough, because $\varepsilon$ cannot exceed $1/(1 + 0.625) = 0.615$. The outlets would have to cross, $40\,^\circ\mathrm{C}$ on the hot side against $45\,^\circ\mathrm{C}$ on the cold side.

## Checks, mistakes and connections

- **Dimensions.** $UA$ and $C_\text{min}$ are both in $\mathrm{W/K}$, so $\mathrm{NTU}$ is a pure number.
- **Small exchanger.** For $\mathrm{NTU} \to 0$ both formulas give $\varepsilon \approx \mathrm{NTU}$, so $q \approx UA\,(T_{h,i} - T_{c,i})$: the streams hardly change temperature, and the arrangement is irrelevant.
- **Phase change.** A pure fluid that [boils or condenses](boiling-and-condensation.md) at constant pressure keeps its temperature, as if its capacity rate were infinite. Then $C_r = 0$ and $\varepsilon = 1 - e^{-\mathrm{NTU}}$ in every arrangement.
- **The arithmetic mean.** Averaging the end differences overestimates the heat rate whenever they are unequal. In the parallel-flow case it gives $32.9\unit{K}$ instead of $23.2\unit{K}$.
- **Wrong pairs.** $\Delta T_1$ and $\Delta T_2$ belong to the two ends of the device. In counter flow the hot inlet is paired with the cold *outlet*.
- **Effectiveness is not energy efficiency.** An exchanger with $\varepsilon = 0.655$ does not waste the other $34.5\%$. That heat stays in the hot stream.

The derivation assumes steady flow, constant $U$ and specific heats, no heat loss and no conduction along the wall. Real units often have crossed streams or several passes; they need their own $\varepsilon$ formulas or a correction factor on the counter-flow LMTD. Deposits also build up on the wall. In the example, a fouling resistance of $2\times10^{-4}\unit{m^2\,K/W}$ lowers $U$ from $1000$ to $833\unit{W/(m^2\,K)}$, but the counter-flow heat rate falls by only $8\%$, because the temperature difference partly compensates.

More area always costs something. Longer or narrower channels raise the [pressure losses](../fluid-machinery/pressure-losses-in-pipes.md), and the pumping power sets a practical limit. Heat exchangers also link the cycles of [refrigerators and heat pumps](../../thermodynamics/second-law/refrigerators-and-heat-pumps.md) to their surroundings, where the temperature differences they need reduce the performance of the cycle.
