---
id: experimental-methods/classical-laboratory/thermodynamics-experiments
title: Thermodynamics experiments
summary: Typical laboratory measurements in thermodynamics such as calorimetry and heat transfer.
prerequisites: []
tags: [laboratory, measurement, calorimetry, specific-heat, latent-heat, thermal-conductivity, uncertainty]
aliases: [esperienze di laboratorio di termodinamica, misure calorimetriche, metodo delle mescolanze]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: "Specific heat capacity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Specific_heat_capacity"
    license: "CC-BY-SA-4.0"
    note: "Specific heat of liquid water, about 4184 J/(kg K) at 20 °C."
  - title: "Enthalpy of fusion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Enthalpy_of_fusion"
    license: "CC-BY-SA-4.0"
    note: "Latent heat of fusion of water ice, 333.55 J/g."
  - title: "Newton's law of cooling"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Newton%27s_law_of_cooling"
    license: "CC-BY-SA-4.0"
    note: "Loss rate proportional to the temperature difference; valid for small differences; exponential decay with time constant mc/(hA)."
  - title: "Thermal conductivity and resistivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermal_conductivity_and_resistivity"
    license: "CC-BY-SA-4.0"
    note: "Conductivity of copper (384 W/(m K)); steady-state versus transient methods of measurement."
  - title: "Calorimeter"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Calorimeter"
    license: "CC-BY-SA-4.0"
    note: "Coffee-cup calorimeter; electrical (Joule) calibration with a heater of known voltage and current."
---

Heat cannot be seen or weighed. In the laboratory it is always measured indirectly: a known amount of energy is put into a body, electrically or by contact with another body, and a thermometer records how much the temperature changes. The classic thermodynamics experiments of a first course, measuring a specific heat, a latent heat, a thermal conductivity, are all variations on that idea. What makes them hard, and instructive, is that heat leaks. A calorimeter is never perfectly insulated, so part of the energy put in leaves through the walls while the measurement is running. Most of the craft of these experiments lies in making that leak small, measuring how large it still is, and correcting for it.

## The energy balance

Every calorimetric measurement rests on conservation of energy, the [first law of thermodynamics](../../thermodynamics/first-law/first-law-of-thermodynamics.md) applied to the calorimeter and its contents at constant pressure. If an energy $Q$ enters a system of total [heat capacity](../../thermodynamics/temperature-and-heat/heat-capacity.md) $C$ (in $\mathrm{J/K}$) and nothing changes phase, its temperature rises by

$$
\Delta T=\frac{Q}{C},\qquad C=\sum_i m_ic_i ,
$$

where the sum runs over everything that warms up: the liquid of mass $m$ and specific heat $c$, the can, the stirrer, the thermometer. The part of $C$ that belongs to the apparatus is usually found once by a calibration and then treated as a constant, sometimes quoted as a "water equivalent", the mass of water with the same heat capacity. The [method of mixtures](../../thermodynamics/temperature-and-heat/calorimetry.md), in which a hot body is dropped into cooler water, is the same balance with two bodies exchanging heat: the sum of all the heats gained and lost is zero.

## Electrical heating

The most accurate way to supply a known heat is a resistor immersed in the sample. A heater carrying a current $I$ at a voltage $V$ for a time $t$ delivers

$$
Q=VIt ,
$$

so the experiment reduces to three electrical readings, a clock and a thermometer. Voltage and current can be read to a fraction of a percent with ordinary meters, which is better than any thermal standard a student laboratory has. The same arrangement, run with a sample of known heat capacity such as pure water, calibrates the apparatus; run with an unknown liquid or a metal block drilled to take the heater, it measures that sample's specific heat. The heater power should be chosen so that the total temperature rise is a few kelvin to perhaps ten: large enough to read precisely, small enough that losses stay modest and $c$ hardly varies over the range.

## Correcting for heat loss

While the sample is warmer than the room it loses heat. For small temperature differences the loss rate is proportional to the excess temperature, which is [Newton's law of cooling](../../thermodynamics/temperature-and-heat/convection.md). With a heater of power $P$ the energy balance becomes

$$
C\,\frac{\dd T}{\dd t}=P-kC\,(T-T_\text{room}),
$$

where $k$ (in $\mathrm{s^{-1}}$) collects the area and the heat-transfer coefficient of the walls divided by $C$; its inverse $1/k$ is the cooling time constant. Integrating from switch-on, when $T=T_\text{room}$, to switch-off at time $t$:

$$
\frac{Pt}{C}=\Delta T_\text{read}+k\int_0^{t}(T-T_\text{room})\,\dd t' .
$$

This is exact within Newton's law, and it says what to do. The temperature rise that would have occurred with no loss, $Pt/C$, is the rise actually read plus a **cooling correction**: $k$ times the area under the curve of excess temperature. The area comes from the temperature readings taken every half minute during heating. The constant $k$ comes from the same run: after switch-off the excess temperature decays as $e^{-kt}$, so a plot of $\ln(T-T_\text{room})$ against time is a straight line of slope $-k$ (panel b of the figure). Equivalently, $k$ is the cooling rate just after switch-off divided by the excess temperature at that moment.

The formula also explains an old trick. If the sample starts below room temperature by roughly as much as it will end above it, the integral is close to zero: the heat gained from the room in the first half cancels most of the heat lost in the second.

![(a) Simulated temperature of a water calorimeter heated at 12 W for 600 s, then left to cool, with the no-loss line; the 0.58 K gap at switch-off is the cooling correction. (b) After switch-off the logarithm of the excess temperature falls on a straight line whose slope gives the cooling constant k](../../../figures/experimental-methods/classical-laboratory/electrical-calorimetry-cooling-correction.svg)

## Latent heat and thermal conductivity

**Latent heat of fusion.** Ice cubes at $0^\circ\mathrm{C}$ of total mass $m_\text{i}$ are dropped into warm water in a calorimeter. The water and can cool from $T_1$ to $T_f$ and give up $(m_\text{w}c_\text{w}+C_\text{can})(T_1-T_f)$; this melts the ice, $m_\text{i}L$, and then warms the melt water from $0^\circ\mathrm{C}$ to $T_f$, $m_\text{i}c_\text{w}T_f$. Equating the two gives the [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md) $L$. The ice must be dried on paper first: water clinging to it brings mass that does not need to melt. The mass of ice is found afterwards, by weighing the calorimeter again.

**Thermal conductivity of a good conductor.** A metal bar, heated at one end and cooled at the other by a steady flow of water, is wrapped in insulation so that heat flows along it and not out of its sides. Once the readings stop changing, two thermometers a distance $\Delta x$ apart on the bar give the temperature gradient, and the cooling water, warming by $\Delta T_\text{w}$ at a mass flow rate $\dot m$, gives the heat current $P=\dot m\,c_\text{w}\Delta T_\text{w}$. [Fourier's law](../../thermodynamics/temperature-and-heat/thermal-conduction.md) for a bar of cross-section $A$ then gives

$$
k_\text{th}=\frac{P\,\Delta x}{A\,\Delta T_\text{bar}} .
$$

A poor conductor such as glass or cork is measured as a thin, wide disc instead: in a long bar of it, the heat current would be so small that losses through the sides would swamp it. Methods of this kind, which wait for a steady temperature profile, are slow but simple to analyse; transient methods, which follow the approach to the steady state, are faster but need more analysis.

## Worked examples

**Specific heat of water, with the cooling correction.** A can of heat capacity $45\unit{J/K}$ holds $0.200\unit{kg}$ of water. A heater at $6.00\unit{V}$ and $2.00\unit{A}$ runs for $600\unit{s}$, so $Q=7200\unit{J}$. The temperature rises from $20.00$ to $27.58^\circ\mathrm{C}$, $\Delta T_\text{read}=7.58\unit{K}$. Ignoring losses, $c=(7200/7.58-45)/0.200\approx4520\unit{J/(kg\,K)}$, 8% too high. Just after switch-off the water cools at $0.114\unit{K/min}$ while $7.58\unit{K}$ above the room, so $k=0.114/(60\times7.58)\approx2.5\times10^{-4}\unit{s^{-1}}$. The area under the excess-temperature curve during heating is $2330\unit{K\,s}$, so the correction is $2.5\times10^{-4}\times2330\approx0.58\unit{K}$. With $\Delta T=8.17\unit{K}$, $c=(7200/8.17-45)/0.200\approx4180\unit{J/(kg\,K)}$, in agreement with the accepted $4184\unit{J/(kg\,K)}$ near room temperature. (These readings are simulated with Newton's law, as in the figure.)

**Latent heat of fusion.** $0.050\unit{kg}$ of ice at $0^\circ\mathrm{C}$ goes into $0.300\unit{kg}$ of water at $30.0^\circ\mathrm{C}$ in a can of $60\unit{J/K}$; the final temperature is $14.9^\circ\mathrm{C}$. The heat given up is $(0.300\times4184+60)\times15.1\approx19\,860\unit{J}$, of which $0.050\times4184\times14.9\approx3120\unit{J}$ warms the melt water. So $L\approx(19\,860-3120)/0.050\approx3.35\times10^5\unit{J/kg}$, against the accepted $3.34\times10^5\unit{J/kg}$. An error of $0.1\unit{K}$ in $T_f$ alone shifts $L$ by about $3\times10^3\unit{J/kg}$, about 1%.

**Conductivity of copper.** Cooling water flowing at $2.00\unit{g/s}$ warms by $1.50\unit{K}$, so $P=0.00200\times4184\times1.50\approx12.6\unit{W}$. The bar has radius $2.0\unit{cm}$, so $A=1.26\times10^{-3}\unit{m^2}$, and for copper, with $k_\text{th}\approx384\unit{W/(m\,K)}$, the two thermometers $10.0\unit{cm}$ apart should differ by $P\Delta x/(k_\text{th}A)\approx2.6\unit{K}$. That small difference is why the thermometers must be read to a few hundredths of a kelvin.

## Checks

- **Dimensions.** $VIt$ is $\mathrm{V\,A\,s}=\mathrm{J}$; $Q/(m\,\Delta T)$ is $\mathrm{J/(kg\,K)}$; $k\int(T-T_\text{room})\,\dd t$ is $\mathrm{s^{-1}\,K\,s}=\mathrm{K}$; $P\Delta x/(A\Delta T)$ is $\mathrm{W\,m/(m^2\,K)}=\mathrm{W/(m\,K)}$.
- **Limits.** For perfect insulation, $k\to0$, the correction vanishes and $\Delta T_\text{read}=Pt/C$. For a heating time much shorter than $1/k$ the curve is nearly a straight line and the correction is about $\tfrac12 k\,t\,\Delta T_\text{read}$: here $\tfrac12\times2.5\times10^{-4}\times600\times7.58\approx0.57\unit{K}$, close to the exact $0.58\unit{K}$.
- **Consistency.** A calibration with water followed by a measurement on another liquid in the same can should reproduce the accepted value of water first; if it does not, the error is in the apparatus, not in the sample.

## Common mistakes

- **Forgetting the container.** The can, stirrer and thermometer have a heat capacity that can be a tenth or more of the water's.
- **Not stirring.** Without stirring the thermometer reads the temperature near itself, not the mean temperature of the liquid.
- **Reading the final temperature too early or too late.** The maximum of the curve is not the "no-loss" temperature; the correction should be computed, not guessed.
- **Wet ice** in the latent-heat experiment, which makes $L$ come out low.
- **Using Newton's law far from room temperature,** where radiation and natural convection make the loss rate grow faster than the excess temperature (see [heat transfer](../../thermodynamics/temperature-and-heat/heat-transfer.md) and [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md)).
- **Reading a thermal-conductivity apparatus before it reaches steady state;** with a copper bar this can take many minutes.

## Connections

These experiments put into practice [calorimetry](../../thermodynamics/temperature-and-heat/calorimetry.md), [heat capacity](../../thermodynamics/temperature-and-heat/heat-capacity.md), [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md) and [thermal conduction](../../thermodynamics/temperature-and-heat/thermal-conduction.md), and they rely on good [thermometry](../../thermodynamics/temperature-and-heat/thermometry.md). Their data are treated like those of the *Mechanics experiments*: independent random errors add in quadrature, as the [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md) justifies, and a systematic error, such as an uncorrected heat loss, is removed only by changing or modelling the method. The cooling correction is an early example of a general habit of experimental physics: when an unwanted effect cannot be eliminated, measure it in the same run and subtract it.
