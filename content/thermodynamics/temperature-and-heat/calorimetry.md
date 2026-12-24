---
id: thermodynamics/temperature-and-heat/calorimetry
title: "Calorimetry"
summary: "Measuring heat exchanges and specific heats with the method of mixtures."
prerequisites: [thermodynamics/temperature-and-heat/heat-capacity]
tags: [thermodynamics, heat, measurement]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.2 \"Heat, Specific Heat, and Heat Transfer\": calorimetry and the method of mixtures."
  - title: "Calorimetry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Calorimetry"
    license: "CC-BY-SA-4.0"
    note: "Lavoisier and Laplace ice calorimeter (1782), constant-volume and constant-pressure calorimetry."
aliases: [calorimetria]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
There is no meter that reads heat directly. What a thermometer shows is temperature, and heat has to be inferred from what it does to something well known, usually a measured mass of water. **Calorimetry** is this kind of bookkeeping. Put a hot body and a cold one together inside a container that lets no energy out, wait until they agree on a temperature, and whatever one has lost the other must have gained. If everything about the water is known, the energy ledger has a single unknown left, which may be a specific heat, a latent heat or the energy released in a reaction. This page sets up the ledger, solves it in two cases, and shows how the leaks in a real instrument are handled.

## The energy balance

A **calorimeter** is an insulated container in which bodies exchange [heat](heat.md) with each other but not with the outside. Let body $i$ have mass $m_i$ (in $\mathrm{kg}$), specific heat $c_i$ (in $\mathrm{J/(kg\,K)}$) and initial temperature $T_i$, and let $T_f$ be the final common temperature.

The balance follows from the [first law](../first-law/first-law-of-thermodynamics.md). At constant atmospheric pressure the heat absorbed by each body equals the change of its [enthalpy](../thermodynamic-potentials/enthalpy.md), $Q_i = \Delta H_i$. The contents taken together receive no heat from outside, so their total enthalpy does not change, and

$$
\sum_i Q_i = 0 .
$$

When no body changes phase and the specific heats are roughly constant, $Q_i = m_ic_i\,(T_f - T_i)$, giving the working equation

$$
\sum_i m_ic_i\,(T_f - T_i) = 0 .
$$

Each term carries its own sign: positive for the bodies that warm up, negative for those that cool down. There is no need to decide in advance which is which, as long as every difference is written as final minus initial.

## The method of mixtures

Take two bodies, with [heat capacities](heat-capacity.md) $C_1 = m_1c_1$ and $C_2 = m_2c_2$. The balance is

$$
C_1(T_f - T_1) + C_2(T_f - T_2) = 0 .
$$

Collecting the terms in $T_f$ gives $(C_1 + C_2)\,T_f = C_1T_1 + C_2T_2$, so

$$
T_f = \frac{m_1c_1T_1 + m_2c_2T_2}{m_1c_1 + m_2c_2} .
$$

The final temperature is an average of the initial ones, weighted by heat capacity. If the two capacities are equal it is the ordinary mean; if one is far larger, $T_f$ stays close to the temperature of that body. It always lies between $T_1$ and $T_2$, which is a quick test for any numerical answer.

**Worked example: an unknown specific heat.** A $0.200\unit{kg}$ piece of metal is taken from boiling water at $100.0^\circ\mathrm{C}$ and dropped into $0.300\unit{kg}$ of water at $20.0^\circ\mathrm{C}$. The temperature settles at $25.0^\circ\mathrm{C}$. The water has gained

$$
Q = 0.300\times 4186\times 5.0 = 6.28\times10^{3}\unit{J},
$$

and the metal has lost the same amount in cooling by $75.0\unit{K}$, so

$$
c = \frac{6.28\times10^{3}\unit{J}}{0.200\unit{kg}\times 75.0\unit{K}} = 419\unit{J/(kg\,K)} .
$$

The left part of the figure is a graph of this calculation: each body's temperature is drawn against the heat that has passed between them. The slope of each line is the reciprocal of a heat capacity, steep for the metal and shallow for the water, and equilibrium is the point where the lines meet.

![Temperatures of the hot body (solid) and the cold body (dashed) against the heat passed between them. Left: 0.200 kg of metal at 100 °C in 0.300 kg of water at 20 °C; they meet at 25 °C after 6.3 kJ. Right: 50 g of ice at 0 °C in 200 g of water at 40 °C; the lower line stays flat while the ice melts, and they meet at 16 °C after 20 kJ.](../../../figures/thermodynamics/temperature-and-heat/method-of-mixtures.svg)

## Including a phase change

If something melts or boils, its heat has a second part, the [latent heat](latent-heat.md) $mL$, absorbed at constant temperature. The final state is then not known in advance: the ice may melt completely or only in part. The safe procedure is to compare energies first and solve for a temperature afterwards.

**Worked example.** Drop $50\unit{g}$ of ice at $0^\circ\mathrm{C}$ into $200\unit{g}$ of water at $40^\circ\mathrm{C}$, with $L_f = 334\unit{kJ/kg}$.

1. *Heat needed to melt all the ice:* $0.050\times334 = 16.7\unit{kJ}$.
2. *Heat the water can give in cooling to* $0^\circ\mathrm{C}$: $0.200\times4.186\times40 = 33.5\unit{kJ}$. This is more, so all the ice melts and $T_f$ is above $0^\circ\mathrm{C}$.
3. *Balance*, now including the warming of the $50\unit{g}$ of meltwater, with temperatures in degrees Celsius:

$$
16.7 + 0.050\times4.186\,T_f = 0.200\times4.186\,(40 - T_f) .
$$

Hence $T_f = (33.5 - 16.7)/(0.250\times4.186) = 16.0^\circ\mathrm{C}$.

**Check.** The water gives up $0.200\times4.186\times24.0 = 20.1\unit{kJ}$; the ice takes $16.7\unit{kJ}$ to melt and $3.4\unit{kJ}$ to warm up, the same total.

Had there been $150\unit{g}$ of ice, melting it all would have required $50.1\unit{kJ}$, more than the water can supply. The final state would then be ice and water together at $0^\circ\mathrm{C}$, with only $33.5/334 = 0.100\unit{kg}$ melted. Putting these numbers blindly into the balance equation would give a negative temperature, a sign that the assumed final state was wrong.

## The calorimeter itself

The cup, stirrer and thermometer also warm up. Their combined heat capacity is often given as the mass of water that would absorb as much heat, the **water equivalent** $m_\text{eq}$, which is simply added to the mass of water. It is found by a calibration run, for instance by mixing known amounts of hot and cold water.

The correction can matter. In the metal example, suppose the calorimeter has $m_\text{eq} = 20\unit{g}$. The heat received becomes $0.320\times4186\times5.0 = 6.70\unit{kJ}$ and the specific heat $447\unit{J/(kg\,K)}$ instead of $419$. The first value matched no common metal very well; the corrected one is close to the $450$ of iron. Neglecting the cup made the result $6\%$ too small.

Thermometer readings limit the precision too. The water warms by only $5.0\unit{K}$, so an error of $0.1\unit{K}$ in the final temperature changes the result by about $2\%$. A larger sample or less water would give a larger rise and a better measurement.

Finally, no insulation is perfect. Heat leaks at a rate roughly proportional to the temperature difference from the room, so experimenters record the temperature before and after mixing and extrapolate to the moment of mixing. Another remedy is to start slightly below room temperature and finish as far above it, so that the gains and losses nearly cancel.

## Kinds of calorimeter

- **Ice calorimeter.** Lavoisier and Laplace, in 1782, measured heat by the mass of ice it melted, comparing burning carbon with the breathing of a guinea pig. The temperature never changes, so only a balance is needed.
- **Bomb calorimeter.** A sample burns in oxygen inside a rigid steel vessel surrounded by water. The volume is fixed, so the heat released gives the change of [internal energy](../first-law/internal-energy.md), not of enthalpy; the two differ by $\Delta(pV)$. This is the standard method for the energy content of fuels and foods.
- **Electrical calorimeter.** A resistor carrying a current $I$ at a voltage $V$ for a time $t$ supplies a known energy $VIt$. This replaces the reference mass of water by accurate electrical measurements.
- **Differential scanning calorimeter.** A sample and a reference are warmed at the same rate, and the difference in the power they need is recorded. Phase transitions appear as peaks, and the areas of the peaks give latent heats.

## Common mistakes

- **Writing all differences as positive and also setting the sum to zero.** Either keep the signs, or write "heat lost = heat gained" with positive quantities on both sides, but do not mix the two.
- **Assuming that all the ice melts.** Compare the energies first.
- **Forgetting that meltwater must be warmed** from $0^\circ\mathrm{C}$ to the final temperature.
- **Reading the thermometer too early.** The method assumes a uniform final temperature, so the contents must be stirred.
- **Mixing grams with values per kilogram.**

## Connections

Calorimetry rests on [heat capacity](heat-capacity.md) and on energy conservation. It supplies most of the numbers used elsewhere: specific heats, the values quoted in [latent heat](latent-heat.md), and reaction enthalpies. Although the energy of the contents is conserved, mixing hot and cold is irreversible, and the entropy it creates is worked out in [entropy change in irreversible processes](../second-law/entropy-change-in-irreversible-processes.md).
