---
id: energy-engineering/fluid-machinery/flow-measurement
title: "Flow measurement"
summary: "Venturi, orifice and Pitot tubes, turbine, ultrasonic and electromagnetic meters, and their errors."
prerequisites: [fluid-dynamics/ideal-fluids/bernoullis-principle, energy-engineering/fluid-machinery/pressure-losses-in-pipes]
tags: [flow-measurement, orifice-plate, venturi, pitot-tube, uncertainty]
aliases: ["misura di portata", "misuratori di portata", "tubo di Pitot"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Orifice plate"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Orifice_plate
    license: CC-BY-SA-4.0
    note: "Checked: discharge coefficient 0.6 to 0.63 for sharp-edged plates, vena contracta just downstream, venturi recovers more pressure and needs less straight pipe."
---

A flow rate cannot be read directly, as a length can. A meter lets the moving fluid produce some other effect and measures that: a pressure difference, the speed of a small rotor, a delay between two sound pulses, a voltage. Each meter is therefore a physical law read backwards. The law tells how the signal depends on the flow, and also where the meter fails, because every law has conditions. Choosing a meter means asking which conditions the pipe, the fluid and the range of flows can satisfy.

## Meters that make a pressure difference

A narrowing in a pipe forces the fluid to speed up, and by [Bernoulli's principle](../../fluid-dynamics/ideal-fluids/bernoullis-principle.md) its pressure falls. A **Venturi tube** does this with a smooth throat and a long conical outlet. An **orifice plate** is simply a plate with a sharp-edged hole, clamped between two flanges.

Let $D$ be the pipe diameter and $d$ the diameter of the throat or bore (both in $\mathrm{m}$), with **diameter ratio** $\beta = d/D$. Call $A_1$ and $A_2$ the two areas, so $A_2/A_1 = \beta^2$. The fluid has constant density $\rho$ (in $\mathrm{kg/m^3}$) and the pipe is horizontal.

1. **Continuity.** The volume flow rate $Q$ (in $\mathrm{m^3/s}$) is the same in both sections: $Q = A_1V_1 = A_2V_2$, so $V_1 = \beta^2V_2$.
2. **Bernoulli.** Without losses, the pressure drop is
   $$
   \Delta p = p_1 - p_2 = \tfrac12\rho\,(V_2^2 - V_1^2) = \tfrac12\rho V_2^2\,(1 - \beta^4) .
   $$
3. **Solve for the flow.** With $V_2 = Q/A_2$,
   $$
   Q_\text{ideal} = \frac{A_2}{\sqrt{1 - \beta^4}}\sqrt{\frac{2\,\Delta p}{\rho}} .
   $$
4. **Correct for reality.** Friction and the true shape of the stream are collected in a measured **discharge coefficient** $C$:
   $$
   Q = \frac{C A_2}{\sqrt{1 - \beta^4}}\sqrt{\frac{2\,\Delta p}{\rho}} .
   $$

For a well-made Venturi tube at high Reynolds number $C$ is close to one, about $0.98$. For a sharp-edged orifice it is only about $0.61$. Friction is not the main reason. The fluid approaches the hole partly from the sides and cannot turn a sharp corner, so the stream goes on narrowing after the plate. Its smallest section, the **vena contracta**, is smaller than the hole, and the formula uses the area of the hole.

![Top: an orifice plate with diameter ratio 0.6, drawn to scale; the stream is narrowest downstream of the plate. Middle: the pressure along the pipe, as a fraction of the measured drop. The two marked levels are calculated, and the curve between them is a sketch. Bottom: flow error caused by a signal error of 0.5% of full scale, for an orifice plate and for a meter whose signal is proportional to the flow.](../../../figures/energy-engineering/fluid-machinery/orifice-flow-and-square-law-error.svg)

### The price in lost pressure

After the vena contracta the stream spreads and mixes, and part of $\Delta p$ is never recovered. Let the vena contracta have the area $mA_1$, so its speed is $V_1/m$, and assume no loss up to that point. The measured drop is $\Delta p = \tfrac12\rho V_1^2(1/m^2 - 1)$. The loss of a sudden expansion is $\tfrac12\rho(V_1/m - V_1)^2$. Their ratio is

$$
\frac{\Delta p_\text{loss}}{\Delta p} = \frac{(1/m - 1)^2}{1/m^2 - 1} = \frac{1 - m}{1 + m} .
$$

For $\beta = 0.6$ the stream shrinks to about $0.64$ of the hole, so $m = 0.64\cdot0.36 = 0.23$ and $63\%$ of the measured drop is lost for good. The gentle outlet cone of a Venturi tube avoids most of this loss.

## Pitot tubes: speed at a point

A **Pitot tube** faces the stream and brings a little fluid to rest. The stagnation pressure exceeds the static pressure $p$ by the dynamic pressure, so the local speed is $v = \sqrt{2(p_0 - p)/\rho}$. This is a speed at one point, not a flow rate. In a pipe the fluid moves faster at the centre than near the wall. With the common approximation $v \propto (1 - r/R)^{1/7}$ for turbulent flow, the centre speed is $1.22$ times the mean, and in laminar flow it is $2$ times. The flow rate requires readings at several radii, or an assumed profile.

## Meters without a constriction

- **Turbine meter.** The stream turns a light bladed rotor. The [velocity triangle](euler-turbomachine-equation.md) for blades that hardly deflect the flow gives a blade speed proportional to the fluid speed. A pickup counts pulses, and $Q = f/K$, where $f$ is the pulse frequency in $\mathrm{Hz}$ and the calibration factor $K$ is in pulses per $\mathrm{m^3}$. Bearing friction spoils the proportionality at low flow.
- **Electromagnetic meter.** Coils create a magnetic field $B$ (in $\mathrm{T}$) across an insulating pipe. The [Lorentz force](../../electromagnetism/magnetostatics/lorentz-force.md) separates the charges carried by the liquid until electrodes at the ends of a diameter show a voltage $U = BDV$, with $V$ the mean speed. The formula is exact for a uniform field and an axisymmetric profile. The liquid must conduct, so tap water works, but oil and gases do not.
- **Transit-time ultrasonic meter.** Two transducers send pulses along a path of length $L$ at an angle $\theta$ to the axis. With $c$ the speed of sound and $V$ the mean speed along the path, the pulse going downstream takes $t_1 = L/(c + V\cos\theta)$ and the one going upstream takes $t_2 = L/(c - V\cos\theta)$. Then
  $$
  \frac{1}{t_1} - \frac{1}{t_2} = \frac{2V\cos\theta}{L}
  \quad\Rightarrow\quad
  V = \frac{L}{2\cos\theta}\,\frac{t_2 - t_1}{t_1t_2} .
  $$
  The speed of sound cancels, which is useful because it changes with temperature. The path average still has to be converted into the average over the section.

None of the last two puts an obstacle in the stream, so their extra pressure loss is small or zero.

## Worked example

The pipe of [pressure losses in pipes](pressure-losses-in-pipes.md) has $D = 100\unit{mm}$ and carries $Q = 12\unit{L/s}$ of water, with $\rho = 998\unit{kg/m^3}$, mean speed $V_1 = 1.53\unit{m/s}$ and dynamic pressure $1165\unit{Pa}$. Fit an orifice plate with $d = 60\unit{mm}$ and $C = 0.61$.

1. **Measured drop.** $\beta^4 = 0.1296$ and $A_2 = 2.827\times10^{-3}\unit{m^2}$. Solving the flow equation for the pressure gives $\Delta p = 21.0\unit{kPa}$.
2. **Pressure lost.** About $63\%$ of it, or $13.2\unit{kPa}$. The power wasted is $13.2\times10^3\cdot0.012 = 158\unit{W}$ for as long as the pipe runs. The plate adds about a quarter to the $50.7\unit{kPa}$ lost in the pipe.
3. **Without the coefficient.** Using $C = 1$ with the same reading would give $19.7\unit{L/s}$, an error of $64\%$.
4. **A quarter of the flow.** At $3\unit{L/s}$ the drop is sixteen times smaller, $1.31\unit{kPa}$. Suppose the pressure transmitter has a full scale of $40\unit{kPa}$ and an error of $0.5\%$ of it, $200\unit{Pa}$. Since $Q \propto \sqrt{\Delta p}$, a small relative error in $\Delta p$ gives half that relative error in $Q$. This is $0.48\%$ at $12\unit{L/s}$, but $7.6\%$ at $3\unit{L/s}$.
5. **Other signals at $12\unit{L/s}$.** An electromagnetic meter with $B = 5\unit{mT}$ would give $U = 0.76\unit{mV}$. An ultrasonic path at $45^\circ$ ($L = 141\unit{mm}$, $c = 1482\unit{m/s}$, uniform profile) has transit times near $95\unit{\mu s}$ that differ by only $139\unit{ns}$.

### Combining the uncertainties

For small independent errors the rule of [error propagation](../../experimental-methods/measurement-and-uncertainty/error-propagation.md) applies to the relative standard uncertainties $u$:

$$
u_Q^2 = u_C^2 + \left(\frac{2}{1 - \beta^4}\right)^2u_d^2 + \left(\frac{2\beta^4}{1 - \beta^4}\right)^2u_D^2 + \tfrac14u_{\Delta p}^2 + \tfrac14u_\rho^2 .
$$

Assume $u_C = 0.5\%$, $u_d = 0.05\%$, $u_D = 0.4\%$, $u_{\Delta p} = 0.5\%$ and $u_\rho = 0.1\%$. Then $u_Q = 0.59\%$, dominated by the coefficient. The bore counts with a factor $2.3$ and the pipe with only $0.3$, so the bore must be measured with much more care.

## Checks, common mistakes and limits

- **Dimensions.** $\sqrt{\Delta p/\rho}$ is a speed, because $\mathrm{Pa/(kg/m^3)} = \mathrm{m^2/s^2}$. Times an area it gives $\mathrm{m^3/s}$.
- **Limiting case.** For $\beta \to 0$ the factor $\sqrt{1 - \beta^4}$ tends to one, and the formula becomes that of a jet leaving a large tank.
- **Averaging the pressure.** In pulsating flow the square root of the mean $\Delta p$ is larger than the mean of the square roots. A slow gauge therefore reads too much flow.
- **Confusing drop and loss.** The measured drop is not the price paid. Only the unrecovered part is.
- **Percent of reading or of full scale.** A constant error is harmless near full scale and serious at low flow. In the figure the square-law meter is better above half scale and worse below it.
- **Ignoring the pipe upstream.** An elbow or valve distorts the profile and adds swirl, for which the tabulated $C$ is not valid. Meters need straight pipe before them, and an orifice plate needs more than a Venturi tube.
- **Wear.** If the sharp edge of an orifice becomes rounded, the stream contracts less, $C$ rises, and the meter reads too low.

For gases the density falls as the pressure falls, and a further expansion factor is needed unless $\Delta p$ is a small part of the absolute pressure. In liquids the throat pressure must stay above the vapour pressure, or [cavitation](pumps-and-cavitation.md) begins. The formula gives a volume flow. To obtain mass, the density must be known, or a meter that senses mass flow must be used.

Flow meters supply the horizontal axis of every measured pump curve and of the efficiency tests of [hydraulic turbines](hydraulic-turbines.md).
