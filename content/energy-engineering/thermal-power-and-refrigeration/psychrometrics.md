---
id: energy-engineering/thermal-power-and-refrigeration/psychrometrics
title: Psychrometrics and air conditioning
summary: "Moist air: humidity ratio, relative humidity, dew point and wet bulb, and the loads of cooling and drying air."
prerequisites: [energy-engineering/thermal-power-and-refrigeration/steam-properties, general-chemistry/chemical-reactions/gas-stoichiometry]
tags: [moist-air, humidity, air-conditioning, dew-point]
aliases: [psicrometria, aria umida, diagramma psicrometrico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Psychrometrics"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Psychrometrics
    license: CC-BY-SA-4.0
    note: "Checked: definitions of humidity ratio, relative humidity, dew point and wet bulb; wet bulb near adiabatic saturation for water in air; chart valid at one pressure; heating is horizontal."
---

A cold bottle taken into a warm room becomes wet on the outside. The water comes from the air, which always carries some vapour, and which can hold less of it when it is cold. An air conditioner works on the same principle whether one wants it or not: when it cools damp air below a certain temperature, water runs down its coil, and removing that water takes a large part of the energy. **Psychrometrics** is the study of moist air. Its central idea is to treat air as a mixture of two parts, a fixed amount of dry air and a variable amount of water, and to count everything per kilogram of the part that does not change.

## Four ways to describe humidity

At ordinary pressures dry air and water vapour behave almost as ideal gases. By [Dalton's law](../../general-chemistry/chemical-reactions/gas-stoichiometry.md) the total pressure is $P = P_a + P_v$, with $P_v$ the partial pressure of the vapour. Let $T$ be the ordinary, or **dry-bulb**, temperature. The vapour pressure at equilibrium with liquid water, $P_\text{sat}(T)$, is read from [steam tables](steam-properties.md) and rises steeply with $T$.

**Relative humidity** compares the vapour present with the most that can stay at that temperature in equilibrium with liquid water:

$$
\varphi = \frac{P_v}{P_\text{sat}(T)} .
$$

**Humidity ratio** is the mass of vapour per kilogram of dry air, $w = m_v/m_a$. For ideal gases in the same volume and at the same temperature, $m = PVM/(RT)$, so volume and temperature cancel and only the molar masses $M$ remain:

$$
w = \frac{M_v P_v}{M_a P_a} = 0.622\,\frac{P_v}{P - P_v} ,
$$

since $18.015/28.965 = 0.622$. It is a pure number, usually quoted in grams per kilogram of dry air.

**Dew point** $T_d$ is the temperature at which the air becomes saturated when cooled at constant pressure and constant $w$. Then $P_v$ does not change either, so $P_\text{sat}(T_d) = P_v$. Any surface colder than $T_d$ gets wet.

**Wet-bulb temperature** is what a thermometer shows when its bulb is wrapped in wet cloth and air blows over it. Evaporation cools the cloth until the heat arriving from the air balances the heat of evaporation. The drier the air, the lower the reading. In saturated air, dry bulb, wet bulb and dew point are equal; otherwise $T_d < T_{wb} < T$.

With $P$ and $T$ known, any one of the four fixes the other three.

## Enthalpy of moist air

The [enthalpy](../../thermodynamics/thermodynamic-potentials/enthalpy.md) is the sum over the two parts, again per kilogram of dry air. Take zero for dry air and for liquid water at $0\unit{^\circ C}$, and let $t$ be the temperature in degrees Celsius. Then

$$
h = 1.006\,t + w\,(2501 + 1.86\,t) \quad \text{in } \mathrm{kJ/kg} .
$$

Here $1.006$ and $1.86\unit{kJ/(kg\,K)}$ are the specific heats of dry air and of vapour at constant pressure, and $2501\unit{kJ/kg}$ is the heat needed to evaporate water at $0\unit{^\circ C}$. The first term is mostly what a thermometer feels, the second mostly what it does not.

### Wet bulb and humidity

A measured wet bulb gives $w$ through an energy balance. Let air at $T_1$, $w_1$ flow over water in an insulated duct long enough to leave saturated at $T^*$, with humidity ratio $w^*$, and let the water added be at $T^*$ too. Each kilogram of dry air picks up $w^* - w_1$ of water, with enthalpy $h_f^* = 4.186\,t^*$. With no heat and no work exchanged,

$$
h_1 + (w^* - w_1)\,h_f^* = h^* .
$$

Insert the formula for $h$ and solve for $w_1$:

$$
w_1 = \frac{1.006\,(t^* - t_1) + w^*\,(2501 + 1.86\,t^* - 4.186\,t^*)}{2501 + 1.86\,t_1 - 4.186\,t^*} .
$$

$T^*$ is the *temperature of adiabatic saturation*. A wet thermometer is not in equilibrium in this way: its reading depends on the rates of heat and mass transfer. For water in well-moving air the two rates happen to be related so that $T_{wb} \approx T^*$. For other liquids in air this is generally not true.

**Example.** A thermometer reads $25.0\unit{^\circ C}$ and a wet one $17.9\unit{^\circ C}$, at $101.325\unit{kPa}$. From tables $P_\text{sat}(17.9\unit{^\circ C}) = 2.05\unit{kPa}$, so $w^* = 0.01285$, and

$$
w_1 = \frac{1.006 \times (-7.1) + 0.01285 \times 2459}{2473} = 0.0099 .
$$

Then $P_v = P w_1/(0.622 + w_1) = 1.59\unit{kPa}$, and with $P_\text{sat}(25\unit{^\circ C}) = 3.17\unit{kPa}$ the relative humidity is $50\%$.

## The chart

At a fixed total pressure, two quantities fix the state, so moist air can be drawn on a plane: $T$ across, $w$ upwards. The boundary curve is saturated air, $\varphi = 1$.

![Psychrometric chart at 101.325 kPa. The thick curve is saturated air, thin curves have constant relative humidity, and dotted lines have constant wet-bulb temperature: 10, 15, 20 and 25 °C from left to right. Outdoor air at A is cooled and dried to B, then reheated to C. Point D, found by moving left from A at constant humidity ratio, gives the dew point of A.](../../../figures/energy-engineering/thermal-power-and-refrigeration/psychrometric-chart.svg)

Typical processes are simple moves.

- **Heating, or cooling above the dew point:** horizontal, since no water is added or lost. The relative humidity still changes. Outdoor air at $0\unit{^\circ C}$ and $80\%$, heated to $20\unit{^\circ C}$, is at only $21\%$. This is why heated rooms are dry in winter.
- **Cooling below the dew point:** down and to the left, with water condensing.
- **Evaporating water into the air** with no other heat supply: up and to the left, almost along a line of constant wet bulb. This *evaporative cooling* works well in dry climates and poorly in damp ones, since the wet bulb is its limit.
- **Mixing two streams:** the mixture lies on (very nearly) the straight line between them, nearer to the larger flow of dry air.

## Worked example: cooling and drying

An air conditioner takes in $1.00\unit{m^3/s}$ of outdoor air at $32\unit{^\circ C}$ and $\varphi = 60\%$ (A). It leaves the coil at $13\unit{^\circ C}$ and $95\%$ (B). The total pressure is $101.325\unit{kPa}$.

**States.** With $P_\text{sat} = 4.759\unit{kPa}$ at $32\unit{^\circ C}$ and $1.498\unit{kPa}$ at $13\unit{^\circ C}$:

| | $P_v$ (kPa) | $w$ (g/kg) | $h$ (kJ/kg) |
|---|---|---|---|
| A | 2.855 | 18.04 | 78.38 |
| B | 1.423 | 8.86 | 35.45 |

The dew point of A is $23.3\unit{^\circ C}$, well above $13\unit{^\circ C}$, so water must condense.

**Dry air flow.** For dry air $R_a = 0.287\unit{kJ/(kg\,K)}$, and its partial pressure is $101.325 - 2.855 = 98.47\unit{kPa}$. The volume per kilogram of dry air is $0.287 \times 305.15/98.47 = 0.889\unit{m^3/kg}$, so $\dot m_a = 1.124\unit{kg/s}$. This is the same before and after the coil; the volume flow is not.

**Water removed.** $\dot m_a(w_A - w_B) = 1.124 \times 9.18 = 10.3\unit{g/s}$, or $37\unit{kg}$ per hour.

**Cooling load.** The condensate leaves at about $13\unit{^\circ C}$ with $h_f = 54.4\unit{kJ/kg}$. The energy balance gives the heat to be removed:

$$
\dot Q = \dot m_a\bigl[(h_A - h_B) - (w_A - w_B)\,h_f\bigr] = 1.124\,(42.92 - 0.50) = 47.7\unit{kW} .
$$

**Sensible and latent parts.** Lowering the temperature alone, at constant $w_A$, would take $22.2\unit{kW}$: the **sensible** load. The rest, $25.5\unit{kW}$, is the **latent** load of drying. More than half of the effort goes into water. As a check, $10.3\unit{g/s}$ times $2470\unit{kJ/kg}$, the heat of evaporation at $13\unit{^\circ C}$, is $25.5\unit{kW}$.

**Reheating.** Air at $13\unit{^\circ C}$ may be too cold to supply directly. Heating it to $20\unit{^\circ C}$ (C) takes $8.0\unit{kW}$ and brings $\varphi$ down to $61\%$. Cooling and then heating the same air is wasteful if the heat is bought. It can instead come from the condenser of the [refrigerating machine](vapour-compression-refrigeration.md), which has to get rid of heat anyway.

## Common mistakes and limits

- **Judging how much water is in the air from $\varphi$ alone.** At $0\unit{^\circ C}$ and $80\%$ air holds $3.0\unit{g/kg}$; at $35\unit{^\circ C}$ and $20\%$ it holds $7.0\unit{g/kg}$, more than twice as much.
- **Counting per kilogram of moist air.** Use $\dot m_a$, which is conserved.
- **Leaving out the latent load.** In the example the machine would be less than half the size needed.
- **Cooling to dry when the coil is above the dew point.** The relative humidity then rises and no water leaves.
- **Using a sea-level chart on a mountain.** $P$ appears in $w$, so each chart holds for one pressure.
- **Saying that warm air "holds" water like a sponge.** The limit is $P_\text{sat}(T)$ of water itself and would be nearly the same with no air present. "Hold" is only a shorthand.

The formulas treat both gases as ideal and neglect the slight effect of air on $P_\text{sat}$. The errors are below about one per cent in ordinary air conditioning. The steep rise of $P_\text{sat}$ with temperature, on which everything here depends, is derived in the [Clausius-Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md).
