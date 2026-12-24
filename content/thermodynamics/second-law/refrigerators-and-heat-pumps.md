---
id: thermodynamics/second-law/refrigerators-and-heat-pumps
title: "Refrigerators and heat pumps"
summary: "Reversed cycles and their coefficients of performance."
prerequisites: [thermodynamics/second-law/heat-engines]
tags: [thermodynamics, refrigerators, heat-pumps]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.4 \"Applications of Thermodynamics: Heat Engines, Heat Pumps, and Refrigerators\": coefficients of performance."
  - title: "Coefficient of performance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coefficient_of_performance"
    license: "CC-BY-SA-4.0"
    note: "Heating coefficient one greater than cooling; about 4.5 for the best ground-source units between 0 and 35 °C."
aliases: [frigoriferi e pompe di calore, macchine frigorifere, pompa di calore]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Put your hand behind a running refrigerator and you feel warm air. That warmth was, in part, inside the food. A **refrigerator** is a heat engine run backwards: instead of letting heat fall from hot to cold and collecting work, it spends work to lift heat from cold to hot. A **heat pump** is the same machine bought for its other end. It cools the garden, which nobody notices, and warms the house. The picture to keep in mind is a water pump: it does not make water, it moves water uphill, and the higher the hill, the more work each litre costs. In the same way these machines do not make heat from work alone. They move heat that already exists, and the cost grows with the difference of temperature.

## Energy balance

The machine works in a cycle between a cold body at absolute temperature $T_c$ and a hot one at $T_h > T_c$, in kelvins. Per cycle it takes heat $Q_c$ from the cold body, receives work $W$ and delivers heat $Q_h$ to the hot body. All three are positive amounts in joules. After a cycle the working fluid is back in its initial state, so its internal energy is unchanged and the first law gives

$$
Q_h = Q_c + W .
$$

![Energy flow in a refrigerator: work $W$ moves heat $Q_c$ out of the cold reservoir and delivers $Q_h = Q_c + W$ to the hot one.](../../../figures/thermodynamics/second-law/refrigerator-diagram.svg)

The hot side always receives more than the cold side gives. The work does not disappear; it arrives as heat along with the rest.

## Coefficients of performance

As for any machine, the figure of merit is what you want divided by what you pay for. What you pay for is $W$. What you want depends on the purpose.

- **Refrigerator or air conditioner**, where the aim is to cool:

$$
K_\text{R} = \frac{Q_c}{W} .
$$

- **Heat pump**, where the aim is to warm:

$$
K_\text{HP} = \frac{Q_h}{W} = \frac{Q_c + W}{W} = K_\text{R} + 1 .
$$

Both are ratios of energies, hence pure numbers, called **coefficients of performance** and often written COP. They are not efficiencies: they can be, and usually are, larger than 1. A heat pump with $K_\text{HP} = 4$ delivers $4\unit{kJ}$ to a house for each kilojoule of electricity, of which $3\unit{kJ}$ come from the outdoor air. No energy is created. An ordinary electric heater turns work into heat directly, with $Q_c = 0$ and $K_\text{HP} = 1$, and that is the least a heat pump can do as long as it extracts any heat at all.

## The best possible performance

The [Clausius statement](clausius-statement.md) says that $W$ cannot be zero. How small can it be? Apply the [Clausius inequality](clausius-inequality.md) to the working fluid, which absorbs $Q_c$ at $T_c$ and $-Q_h$ at $T_h$:

$$
\frac{Q_c}{T_c} - \frac{Q_h}{T_h} \le 0 \quad\Rightarrow\quad \frac{Q_h}{Q_c} \ge \frac{T_h}{T_c} .
$$

Since $W = Q_h - Q_c$, dividing by $Q_c$ gives $W/Q_c = Q_h/Q_c - 1 \ge (T_h - T_c)/T_c$. Taking the reciprocal, and then adding 1 for the heat pump,

$$
K_\text{R} \le \frac{T_c}{T_h - T_c}, \qquad K_\text{HP} \le \frac{T_h}{T_h - T_c} .
$$

Equality belongs to a reversible machine, such as a [Carnot cycle](carnot-cycle.md) run backwards. For a reversible machine $K_\text{HP}$ is just the reciprocal of the efficiency $1 - T_c/T_h$ of the same machine used as an engine: a poor pair of temperatures for an engine is an excellent one for a heat pump.

**Limiting cases.** When $T_c \to T_h$ both limits grow without bound, because moving heat across no difference costs nothing. When $T_c \to 0$, $K_\text{R} \to 0$: cooling something near absolute zero takes enormous work per joule removed. That is one of the difficulties of [cryogenics](../../experimental-methods/instrumentation/cryogenics.md).

## Worked example: heating a house

A house loses $6.0\unit{kW}$ when it is $0^\circ\mathrm{C}$ outside. The heat is delivered by floor heating with water at $35^\circ\mathrm{C}$. So $T_c = 273.15\unit{K}$, $T_h = 308.15\unit{K}$, and

$$
K_\text{HP,max} = \frac{308.15}{35} = 8.8 .
$$

| Heating system | $K_\text{HP}$ | Electrical power |
|---|---|---|
| electric heater | $1$ | $6.0\unit{kW}$ |
| real heat pump | $4$ | $1.5\unit{kW}$ |
| reversible limit | $8.8$ | $0.68\unit{kW}$ |

With old radiators that need water at $55^\circ\mathrm{C}$, the limit falls to $328.15/55 = 6.0$, and a real machine falls in proportion.

![Heat delivered per unit of work by a heat pump against the outdoor temperature. Thick lines: the reversible limit for delivery at 35 °C (solid) and at 55 °C (dashed). Thin lines: machines that reach 45 % of the limit. Performance drops as it gets colder outside and as the heat is delivered hotter. The dotted line is an electric heater.](../../../figures/thermodynamics/second-law/heat-pump-performance.svg)

The figure shows the awkward side of heat pumps: they do worst on the coldest days, when most heat is needed. It also shows the remedy. Low delivery temperatures, meaning large floor or wall surfaces, help all year. So does taking heat from the ground, which stays warmer than the air in winter. The thin lines assume that a machine reaches 45 % of its limit, a reasonable round figure for illustration; tests of the best ground-source units, between $0^\circ\mathrm{C}$ and $35^\circ\mathrm{C}$, give about $4.5$.

## Inside a refrigerator

Most refrigerators and heat pumps use **vapour compression**. A fluid that boils at a convenient temperature circulates in a closed loop through four parts.

1. **Evaporator**, in the cold compartment. The liquid boils at low pressure and at a temperature below that of the food, absorbing its [latent heat](../temperature-and-heat/latent-heat.md): this is $Q_c$.
2. **Compressor.** It draws in the vapour and raises its pressure and temperature. This is where the work $W$ enters.
3. **Condenser**, the coil at the back. The vapour, now hotter than the room, gives up heat and turns to liquid: this is $Q_h$.
4. **Expansion valve.** The liquid passes through a narrow opening to low pressure. Part of it flashes into vapour, the mixture becomes cold, and it returns to the evaporator.

The trick is that boiling temperature rises with pressure. The same fluid can boil at $-20^\circ\mathrm{C}$ on the low-pressure side and condense at $40^\circ\mathrm{C}$ on the high-pressure side.

These two temperatures explain much of the gap between ideal and real machines. A refrigerator at $5^\circ\mathrm{C}$ in a room at $25^\circ\mathrm{C}$ has a limit of $278.15/20 = 13.9$. But heat flows only across a difference of temperature, so the coils must be colder than the food and hotter than the room. Between $-20^\circ\mathrm{C}$ and $40^\circ\mathrm{C}$ the limit is only $253.15/60 = 4.2$. Friction, and the valve, where pressure is thrown away without doing work, take a further share. Larger coils reduce the difference and save energy; dust on them does the opposite.

## Common mistakes

- **Calling $K = 4$ an efficiency of 400 % that beats the first law.** The extra energy comes from the outdoors.
- **"There is no heat in cold air."** Air at $-10^\circ\mathrm{C}$ is at $263\unit{K}$. A refrigerant boiling at $-20^\circ\mathrm{C}$ finds it warm.
- **Cooling a room by opening the refrigerator.** The room receives $Q_h$ and gives $Q_c$: it warms by $W$.
- **Mixing up the two coefficients.** They differ by exactly 1, which matters when they are small.
- **Using Celsius temperatures** in the numerator. In the *difference* $T_h - T_c$ either scale will do.
- **Comparing electricity with fuel joule for joule.** If a power station makes electricity with efficiency $0.40$, a heat pump with $K_\text{HP} = 4$ gives $0.40\times4 = 1.6\unit{J}$ of heat per joule of fuel burned there. A good boiler, burning the fuel in the house, gives about 1.

## Connections

This page builds on [heat engines](heat-engines.md). The fact that heat never climbs without payment is raised to a law in the [Clausius statement](clausius-statement.md). Expansion through a valve is studied in the [Joule–Thomson effect](../thermodynamic-potentials/joule-thomson-effect.md), and the boiling and condensing of the fluid in [phase diagrams](../thermodynamic-phase-transitions/phase-diagrams.md).
