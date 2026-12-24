---
id: experimental-methods/instrumentation/cryogenics
title: "Cryogenics"
summary: "Techniques for reaching and maintaining very low temperatures using cryogenic liquids and refrigerators."
prerequisites: []
tags: [experimental-methods, instrumentation, cryogenics, low-temperature, liquid-helium, liquid-nitrogen, refrigeration]
aliases: [criogenia, tecniche criogeniche, basse temperature]
references:
  - title: "Cryogenics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cryogenics"
    license: "CC-BY-SA-4.0"
    note: "120 K threshold of the 1971 IIR congress, normal boiling points of cryogenic fluids, Gifford-McMahon, pulse tube and Stirling cryocoolers."
  - title: "Liquid helium"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Liquid_helium"
    license: "CC-BY-SA-4.0"
    note: "Boiling points of helium-4 and helium-3, density of the liquid, 2.17 K transition, first liquefaction by Kamerlingh Onnes on 10 July 1908."
  - title: "Helium"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Helium"
    license: "CC-BY-SA-4.0"
    note: "Infobox: boiling point 4.222 K, heat of vaporization 0.0829 kJ/mol; thermal conductivity of helium II; Joule-Thomson inversion temperature."
  - title: "Nitrogen"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nitrogen"
    license: "CC-BY-SA-4.0"
    note: "Infobox: boiling point 77.355 K, liquid density 0.808 g/cm³, heat of vaporization 5.57 kJ/mol."
  - title: "Liquid nitrogen"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Liquid_nitrogen"
    license: "CC-BY-SA-4.0"
    note: "First liquefaction by Wróblewski and Olszewski in 1883, liquid-to-gas expansion ratio 1:694."
  - title: "Dilution refrigerator"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dilution_refrigerator"
    license: "CC-BY-SA-4.0"
    note: "Proposal by H. London, first device in Leiden in 1964, phase separation below about 0.87 K, 6.6 % helium-3 in the dilute phase, base near 2 mK."
  - title: "Magnetic refrigeration"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Magnetic_refrigeration"
    license: "CC-BY-SA-4.0"
    note: "Debye 1926, Giauque 1927, Giauque and MacDougall 1933 at 0.25 K; pumped helium heat sinks near 1.2 K and 0.3 K; nuclear demagnetization to 1 µK."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Much of modern physics happens in the cold. Superconducting magnets, sensitive radiation detectors, quantum devices and the study of superfluids all need temperatures of a few kelvin or far less. **Cryogenics** is the craft of getting there and staying there. Two problems run through it. The first is how to remove heat from something that is already colder than everything around it, which the second law says costs work. The second is how to stop heat from leaking back in, because at low temperature even a trickle of heat is a large load. The picture to keep in mind is a ladder: each technique starts from the coldest temperature the previous one can hold, and pushes further down.

## Cryogenic liquids

By a convention adopted at a 1971 congress of the International Institute of Refrigeration, the cryogenic range begins below about $120\unit{K}$. In practice the workhorses are two liquefied gases, which absorb heat by boiling at a fixed temperature (see *[latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md)*):

| Liquid | Normal boiling point | Latent heat | Density | Heat absorbed per litre |
|---|---|---|---|---|
| nitrogen | $77.36\unit{K}$ | $199\unit{kJ/kg}$ | $808\unit{kg/m^3}$ | $161\unit{kJ}$ |
| helium-4 | $4.22\unit{K}$ | $20.7\unit{kJ/kg}$ | $125\unit{kg/m^3}$ | $2.6\unit{kJ}$ |

The latent heats follow from the molar heats of vaporization, $5.57\unit{kJ/mol}$ for nitrogen and $0.0829\unit{kJ/mol}$ for helium, divided by the molar masses. Liquid nitrogen is cheap and is used to precool apparatus and to cool radiation shields. Liquid helium is the only liquid that reaches the range of a few kelvin, and a litre of it absorbs about sixty times less heat than a litre of nitrogen. The rarer isotope helium-3 boils at $3.19\unit{K}$.

Nitrogen was first liquefied by Zygmunt Wróblewski and Karol Olszewski in Kraków in 1883; James Dewar, who first liquefied hydrogen, gave his name to the vacuum-insulated flask still used to store cryogens. Helium was liquefied by Heike Kamerlingh Onnes in Leiden on 10 July 1908.

## How heat is pumped out of a cold body

Every cooling method removes entropy from the cold stage and dumps it, with the heat, at a higher temperature. A *[refrigerator](../../thermodynamics/second-law/refrigerators-and-heat-pumps.md)* that extracts heat $Q_c$ at $T_c$ and rejects heat at $T_h$ needs at least the work

$$
W_\text{min} = Q_c\,\frac{T_h - T_c}{T_c},
$$

the inverse of the Carnot coefficient of performance $K_\text{R,max} = T_c/(T_h - T_c)$. With $T_h = 300\unit{K}$, removing $1\unit{W}$ at $77\unit{K}$ costs at least $2.9\unit{W}$ of work, and removing $1\unit{W}$ at $4.2\unit{K}$ costs at least $70\unit{W}$. Real machines, with friction, imperfect regenerators and heat exchangers, need more. This is the first reason a cryostat is built to keep heat out rather than to pump it out quickly.

The physical mechanisms used are few:

- **Expansion with work.** A gas that pushes a piston, or the gas in a resonant tube, cools as it expands. Closed-cycle cryocoolers of the Stirling, Gifford–McMahon and pulse-tube types work this way, using helium gas and a regenerator that stores the cold between half-cycles (the *[Stirling cycle](../../thermodynamics/second-law/stirling-and-brayton-cycles.md)* is the ideal version).
- **Throttling.** A real gas forced through a valve keeps its enthalpy, and cools if it starts below its inversion temperature (*[Joule–Thomson effect](../../thermodynamics/thermodynamic-potentials/joule-thomson-effect.md)*). For nitrogen the inversion temperature at low pressure is about $621\unit{K}$, so throttling from room temperature works; for helium it is only about $40\unit{K}$, so helium must be precooled before a throttling stage can liquefy it.
- **Evaporation.** Pumping the vapour off a liquid makes the liquid boil and carries away its latent heat.
- **Demagnetization.** A magnetic material's spins are aligned by a field while in contact with a heat sink; the contact is broken and the field slowly reduced, and the spins absorb entropy from the lattice.

## Evaporation and its limit

Pumping on liquid helium lowers its temperature, but not indefinitely. By the *[Clausius–Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md)*, with an ideal vapour and a latent heat $L$ per mole treated as constant, the vapour pressure falls as

$$
p(T) \approx p_0 \exp\!\left[-\frac{L}{R}\left(\frac{1}{T} - \frac{1}{T_0}\right)\right],
$$

where $(T_0, p_0)$ is a known point such as the normal boiling point and $R$ is the gas constant. A pump moves a fixed volume of gas per second, so the number of molecules it removes, and hence the cooling power, is proportional to $p$ and collapses exponentially as $T$ drops. For helium-4, $L/R \approx 10\unit{K}$; going from $4.22\unit{K}$ to $1.2\unit{K}$ lowers the vapour pressure by a factor $e^{-10(1/1.2 - 1/4.22)} \approx 2.6\times10^{-3}$, from one atmosphere to a few hundred pascal in this rough model. Below about $1\unit{K}$ the vapour is too thin to carry away useful heat. In practice pumped helium-4 baths sit near $1.2\unit{K}$ and pumped helium-3, whose vapour pressure is higher at the same temperature, near $0.3\unit{K}$.

The **dilution refrigerator**, proposed by Heinz London in the early 1950s and first built in Leiden in 1964, gets around this limit. Below about $0.87\unit{K}$ a mixture of helium-3 and helium-4 separates into a concentrated phase, nearly pure helium-3, and a dilute phase that keeps about $6.6\,\%$ helium-3 even as the temperature approaches zero. Moving helium-3 atoms from the concentrated to the dilute phase absorbs heat, like evaporation into a "vapour" whose density does not vanish. Continuous circulation gives base temperatures of a few millikelvin, around $2\unit{mK}$ in practice. Below that, adiabatic demagnetization of nuclear spins, starting from $10$–$100\unit{mK}$, reaches the microkelvin range. Electronic demagnetization of a paramagnetic salt was proposed by Peter Debye (1926) and William Giauque (1927) and first reached $0.25\unit{K}$ in 1933.

![Logarithmic ladder of low temperatures: room temperature and the boiling points of liquid nitrogen and liquid helium-4 marked on the axis, with bars for the ranges covered by pumped helium-4, pumped helium-3, the dilution refrigerator, salt demagnetization and nuclear demagnetization](../../../figures/experimental-methods/instrumentation/cryogenic-temperature-ladder.svg)

The figure shows the ladder: nine decades of temperature, each technique taking over near the base of the one before. The *[third law](../../thermodynamics/thermodynamic-potentials/third-law.md)* says the ladder has no last rung at absolute zero.

## Keeping it cold

Heat reaches a cold stage in three ways, and a cryostat is designed against each. **Conduction** through supports, pipes and wires is reduced by long, thin parts of materials with low *[thermal conductivity](../../thermodynamics/temperature-and-heat/thermal-conduction.md)*, such as thin-walled stainless steel. **Gas conduction and convection** are removed by surrounding the cold parts with vacuum, as in the Dewar flask. **Radiation** remains, and follows the Stefan–Boltzmann law (see *[thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md)*). For two large facing surfaces, or closely nested ones of nearly equal area $A$, with emissivities $\varepsilon_1$ and $\varepsilon_2$, the net power is

$$
P = \varepsilon_\text{eff}\,\sigma A\left(T_1^4 - T_2^4\right), \qquad \frac{1}{\varepsilon_\text{eff}} = \frac{1}{\varepsilon_1} + \frac{1}{\varepsilon_2} - 1 .
$$

The fourth power is why helium cryostats put a shield cooled by liquid nitrogen, or by the first stage of a cryocooler, between room temperature and the helium vessel, and wrap it in many layers of reflective foil (multilayer insulation).

## Worked example: a helium bath

A helium vessel of surface $A = 0.5\unit{m^2}$ at $4.2\unit{K}$ faces a surrounding wall, both of polished metal with $\varepsilon = 0.05$, so $\varepsilon_\text{eff} = 1/(20 + 20 - 1) = 0.0256$.

- If the wall is at $300\unit{K}$: $P = 0.0256 \times 5.67\times10^{-8} \times 0.5 \times (300^4 - 4.2^4)\unit{W} \approx 5.9\unit{W}$.
- If a shield at $77\unit{K}$ is placed in between: $P \approx 0.0256 \times 5.67\times10^{-8}\times 0.5\times 77^4\unit{W} \approx 0.026\unit{W}$, about $230$ times less.

Each watt boils helium at $1\unit{W} / (2.59\times10^6\unit{J/m^3}) = 3.9\times10^{-7}\unit{m^3/s}$, that is $1.39$ litres per hour. Without the shield the vessel loses $8.2\unit{L/h}$; with it, $0.036\unit{L/h}$ from radiation. The shield itself now absorbs about $5.9\unit{W}$, which boils only $0.13\unit{L/h}$ of nitrogen, because nitrogen absorbs sixty times more heat per litre and costs far less.

**Check.** Units: watts divided by joules per cubic metre give cubic metres per second, a volume rate. Limits: if the shield were at the helium temperature, the radiative load would vanish; since $(300/77)^4 \approx 230$, the ratio of the two loads is just the ratio of the fourth powers, as it must be when the cold side's own emission is negligible.

## Common mistakes

- **Treating helium like nitrogen.** A heat leak that is trivial for a nitrogen bath empties a helium bath quickly; budgets are counted in milliwatts below $4\unit{K}$.
- **Forgetting the work cost.** A cryocooler's electrical input is many times its cooling power at the cold stage: the Carnot bound alone is a factor of $70$ at $4.2\unit{K}$, before any real loss.
- **Assuming the sample is at the bath temperature.** Contact resistances, wiring heat and poor *[thermometry](../../thermodynamics/temperature-and-heat/thermometry.md)* at the sample can leave it much warmer than the refrigerator's reading.
- **Ignoring the gases in air.** Oxygen boils at $90.2\unit{K}$, above liquid nitrogen's temperature, so air condenses on cold surfaces; and nitrogen expands about $694$-fold on evaporating at room temperature, which matters in any closed vessel.
- **Thinking superfluid helium is a poor conductor.** Below $2.17\unit{K}$ helium-4 becomes superfluid and conducts heat several hundred times better than copper, so its bath stops boiling visibly.

## Connections

Cryogenics rests on thermodynamics: the *[latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md)* of boiling liquids, the Carnot limit for refrigerators, the *[Joule–Thomson effect](../../thermodynamics/thermodynamic-potentials/joule-thomson-effect.md)*, and the *[phase diagrams](../../thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md)* of helium. It depends on *Vacuum technology* for insulation, and it serves the rest of the laboratory: cooled sensors (see *Sensors and transducers*) and amplifiers have lower thermal noise, which the page *Noise in measurements* treats.
