---
id: thermodynamics/temperature-and-heat/heat-capacity
title: "Heat capacity"
summary: "Heat capacity, specific heat and molar heat, and how they depend on the process."
prerequisites: [thermodynamics/temperature-and-heat/heat]
tags: [thermodynamics, heat-capacity, specific-heat]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 11.2 \"Heat, Specific Heat, and Heat Transfer\": heat capacity, specific heat, table of values."
  - title: "Table of specific heat capacities"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Table_of_specific_heat_capacities"
    license: "CC-BY-SA-4.0"
    note: "Specific and molar heat capacities of lead, copper, aluminium, iron, diamond, water and air."
aliases: [capacità termica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A metal pan on a stove is too hot to touch within a minute, while the same mass of water on the same flame is barely warm. Both receive energy at the same rate; they differ in how much energy each kelvin costs. **Heat capacity** is that price: the heat needed per unit rise in temperature. A useful picture is a set of buckets of different widths. Pour the same amount of water into each and the level rises a lot in the narrow one and little in the wide one, with heat playing the part of the water and temperature that of the level. The picture has one flaw, important enough to have its own section below: the width of the bucket depends on the process.

## Definitions

If a body absorbs a small amount of [heat](heat.md) $\delta Q$ and its temperature rises by $\dd T$, its **heat capacity** in that process is

$$
C = \frac{\delta Q}{\dd T}, \qquad [C] = \mathrm{J/K}.
$$

It is an extensive quantity: two identical bodies together need twice the heat. To describe the material rather than the object, divide by the amount of matter:

- the **specific heat capacity**, or specific heat, $c = C/m$, in $\mathrm{J/(kg\,K)}$, where $m$ is the mass;
- the **molar heat capacity** $C_m = C/n$, in $\mathrm{J/(mol\,K)}$, where $n$ is the amount of substance.

They are related by $C_m = Mc$, with $M$ the molar mass in $\mathrm{kg/mol}$. Adding up the small steps from an initial temperature $T_1$ to a final one $T_2$ gives the heat for a finite change,

$$
Q = m\int_{T_1}^{T_2} c(T)\,\dd T \approx mc\,\Delta T ,
$$

where the last form holds when $c$ is nearly constant over the range and no phase change occurs in it. For liquid water between $0$ and $100^\circ\mathrm{C}$ the variation is about one per cent, so the simple form is very good. Since only a temperature difference enters, kelvins and degrees Celsius give the same result.

## Typical values and an example

| Substance | $c$ ($\mathrm{J/(kg\,K)}$) |
|---|---|
| water | $4186$ |
| ice | $2090$ |
| air ($c_p$) | $1005$ |
| aluminium | $900$ |
| iron | $450$ |
| copper | $385$ |
| lead | $129$ |

These are rounded values at constant pressure, near room temperature (near the melting point for ice). Water stands out. A large specific heat lets seas store summer warmth and release it in winter, which moderates coastal climates, and it makes water a good coolant.

**Worked example.** A $2.0\unit{kW}$ kettle heats $1.5\unit{kg}$ of water from $20$ to $100^\circ\mathrm{C}$. The heat needed is

$$
Q = 1.5\times 4186\times 80 = 5.02\times10^5\unit{J},
$$

and at $2.0\times10^3\unit{J/s}$ the time is $5.02\times10^5/2.0\times10^3 = 251\unit{s}$, a little over four minutes. A real kettle takes somewhat longer, since it must also warm its own body and loses heat to the room. The same energy given to $1.5\unit{kg}$ of copper would raise its temperature by $5.02\times10^5/(1.5\times385) \approx 870\unit{K}$.

## Constant volume and constant pressure

Heat depends on the path, so heat capacity does too. The [first law](../first-law/first-law-of-thermodynamics.md) for a fluid that can only do expansion work is $\delta Q = \dd U + p\,\dd V$, where $U$ is the internal energy, $p$ the pressure and $V$ the volume.

**At constant volume**, $\dd V = 0$ and all the heat goes into internal energy:

$$
C_V = \left(\frac{\delta Q}{\dd T}\right)_V = \left(\frac{\partial U}{\partial T}\right)_V .
$$

**At constant pressure**, $p\,\dd V = \dd(pV)$, so $\delta Q = \dd(U + pV) = \dd H$, where $H = U + pV$ is the [enthalpy](../thermodynamic-potentials/enthalpy.md):

$$
C_p = \left(\frac{\delta Q}{\dd T}\right)_p = \left(\frac{\partial H}{\partial T}\right)_p .
$$

A substance that expands on heating spends part of the heat pushing back its surroundings, which makes $C_p$ larger. For one mole of an ideal gas the difference is exactly $R$, as shown in [specific heats of gases](../first-law/specific-heats-of-gases.md). For solids at room temperature it is small, about $0.7\unit{J/(mol\,K)}$ or three per cent for copper, so tables often quote one value without saying which.

Other processes give other values, some of them odd. In an adiabatic process the temperature changes with no heat, so $C = 0$; in an isothermal one heat flows with no change of temperature, so $C$ is infinite.

## The Dulong–Petit law

Per kilogram, the metals in the table look unrelated. Per mole, they fall into line:

- lead: $129\times0.2072 = 26.7\unit{J/(mol\,K)}$;
- copper: $385\times0.06355 = 24.5\unit{J/(mol\,K)}$;
- aluminium: $900\times0.02698 = 24.3\unit{J/(mol\,K)}$.

This is the **Dulong–Petit law**: near room temperature many solid elements have $C_m \approx 3R = 24.9\unit{J/(mol\,K)}$. The reason is that heat capacity counts atoms, or rather the ways in which they can store energy. Each atom in a crystal vibrates in three directions, and each direction has a kinetic and a potential energy term. By [equipartition](../kinetic-theory-of-gases/equipartition-of-energy.md) each of the six terms holds on average $\tfrac12k_\text{B}T$, with $k_\text{B}$ the Boltzmann constant. For the $N_\text{A}$ atoms in a mole,

$$
U = 6\times\tfrac12 N_\text{A}k_\text{B}T = 3RT \quad\Rightarrow\quad C_V = 3R .
$$

A kilogram of lead simply has fewer atoms than a kilogram of aluminium, hence its small specific heat. The measured value for lead slightly exceeds $3R$ mainly because it is measured at constant pressure, not constant volume.

## Why heat capacities fall at low temperature

Diamond breaks the rule badly: its molar heat capacity at $25^\circ\mathrm{C}$ is only $6.1\unit{J/(mol\,K)}$. Cooled far enough, every solid does the same. Einstein explained this in 1907 by treating each atom as a quantum oscillator of angular frequency $\omega$, which can exchange energy only in steps of $\hbar\omega$. The average thermal energy of such an oscillator is $\hbar\omega/(e^{\hbar\omega/k_\text{B}T} - 1)$. With $\theta = \hbar\omega/k_\text{B}$, a temperature that characterises the solid, and $3N_\text{A}$ oscillators per mole,

$$
U = \frac{3R\,\theta}{e^{\theta/T} - 1} .
$$

Differentiating with respect to $T$, and writing $x = \theta/T$,

$$
C_V = 3R\,\frac{x^2e^{x}}{(e^{x} - 1)^2} .
$$

![Molar heat capacity against temperature in the Einstein model for lead ($\theta = 80$ K, solid), copper ($\theta = 240$ K, dashed) and diamond ($\theta = 1320$ K, dotted). The curves are a model, not data: each $\theta$ is an illustrative value chosen to suit the solid. All climb towards $3R$. The markers are measured constant-pressure values at 25 °C: circle for lead, square for copper, triangle for diamond.](../../../figures/thermodynamics/temperature-and-heat/molar-heat-capacity-solids.svg)

**Check of the limits.** When $T \gg \theta$, $x$ is small, $e^x - 1 \approx x$ and $C_V \to 3R$: the classical law returns. When $T \ll \theta$, $C_V \approx 3R\,x^2e^{-x} \to 0$: a typical thermal energy is too small to pay for even one step, and the vibrations are *frozen out*. Lead has heavy atoms and weak bonds, so slow vibrations and a small $\theta$; diamond, with light atoms and stiff bonds, is the opposite, and room temperature is cold for it.

Real crystals approach zero more slowly than Einstein's exponential. Debye (1912) replaced the single frequency with the full range of sound waves in the crystal and found $C_V \propto T^3$ at low temperature, as observed in insulators; metals have an additional term, proportional to $T$, from their [free electrons](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md). A vanishing heat capacity is also what the [third law](../thermodynamic-potentials/third-law.md) requires.

## Common mistakes

- **Confusing the object with the material.** $C$ belongs to a body, $c$ to a substance. A bathtub of water and a cup of water share the same $c$.
- **Using $Q = mc\,\Delta T$ across a phase change.** The [latent heat](latent-heat.md) must be added separately.
- **Quoting a gas value without the process.** For air $c_p$ is $40\%$ larger than $c_V$.
- **Reading "capacity" as a limit.** It is not a maximum amount of heat a body can hold, but a rate: joules per kelvin.

## Connections

The page builds on [heat](heat.md). [Calorimetry](calorimetry.md) uses $Q = mc\,\Delta T$ to measure unknown specific heats, and heat capacity per unit volume decides how quickly a temperature change spreads by [thermal conduction](thermal-conduction.md). Relations between $C_p$, $C_V$ and other measurable properties are derived in [response functions](../thermodynamic-potentials/response-functions.md).
