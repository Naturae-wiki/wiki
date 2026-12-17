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
aliases: [calorimetria]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Calorimetry** measures heat by measuring temperature changes in a known body, usually water, inside an insulated container (a **calorimeter**).

## Principle

In an isolated calorimeter no heat leaves or enters, so the heats exchanged among its contents sum to zero:

$$
\sum_i Q_i = \sum_i m_ic_i\,(T_f - T_i) = 0
$$

where $T_f$ is the common final temperature. Heats gained are positive, heats lost negative.

## Method of mixtures

Mix a body of mass $m_1$, specific heat $c_1$ and temperature $T_1$ with water of mass $m_2$ at $T_2$. Without phase changes,

$$
T_f = \frac{m_1c_1T_1 + m_2c_2T_2}{m_1c_1 + m_2c_2}
$$

the heat-capacity-weighted average of the initial temperatures.

**Example: measuring a specific heat.** A $0.200\unit{kg}$ piece of metal at $100.0^\circ\mathrm{C}$ is dropped into $0.300\unit{kg}$ of water at $20.0^\circ\mathrm{C}$. The final temperature is $25.0^\circ\mathrm{C}$. Then

$$
0.200\,c\,(25.0 - 100.0) + 0.300\cdot4186\cdot(25.0 - 20.0) = 0 \quad\Rightarrow\quad c \approx 419\unit{J/(kg\,K)}
$$

close to the value for iron ($450$) or steel.

## Water equivalent

The container, stirrer and thermometer also absorb heat. Their heat capacity is often expressed as an equivalent mass of water, the **water equivalent** $m_\text{eq}$, found by a calibration experiment and added to $m_2$.

## Including phase changes

If ice melts or water boils, the [latent heat](latent-heat.md) must be included. **Example.** Dropping $50\unit{g}$ of ice at $0^\circ\mathrm{C}$ into $200\unit{g}$ of water at $40^\circ\mathrm{C}$. Melting needs $0.050\cdot334\,000 = 16.7\unit{kJ}$; cooling the water to $0^\circ\mathrm{C}$ would release $0.200\cdot4186\cdot40 = 33.5\unit{kJ}$, so all the ice melts. Then $16.7 + 0.050\cdot4186\,T_f = 0.200\cdot4186\,(40 - T_f)$ gives $T_f \approx 16.0^\circ\mathrm{C}$.

## Other calorimeters

- **Bomb calorimeters** burn a sample in oxygen at constant volume to measure the energy content of fuels and foods.
- **Differential scanning calorimeters** compare a sample with a reference while heating both, to detect phase transitions and measure heat capacities as functions of temperature.
- **Electrical calorimetry** supplies a known heat with a resistor, $Q = VIt$, and measures the temperature rise; it is how heat capacities are measured precisely.
