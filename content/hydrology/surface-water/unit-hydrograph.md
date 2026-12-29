---
id: hydrology/surface-water/unit-hydrograph
title: "Unit hydrograph"
summary: "Linear response of a basin to rainfall excess, deriving and applying the unit hydrograph, and synthetic unit hydrographs."
prerequisites: [hydrology/surface-water/hydrographs-and-baseflow]
tags: [hydrology, unit-hydrograph, convolution, rainfall-runoff, linear-systems]
aliases: [idrogramma unitario, idrogramma unitario istantaneo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "National Engineering Handbook, Part 630, Chapter 16: Hydrographs"
    author: "USDA Natural Resources Conservation Service"
    url: "https://directives.nrcs.usda.gov/sites/default/files2/1720461096/Chapter%2016%20-%20Hydrographs.pdf"
    license: "public-domain"
    note: "Definition, linearity caveat, triangular unit hydrograph (37.5% before the peak, base 2.67 Tp, factor 484 and range 100-600), lag 0.6 Tc, limit on the duration."
  - title: "Hydrograph"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydrograph"
    license: "CC-BY-SA-4.0"
    note: "Section on the unit hydrograph: definition, dependence on duration, assumptions of linearity, time invariance and uniform rain."
  - title: "Runoff model (reservoir)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Runoff_model_(reservoir)"
    license: "CC-BY-SA-4.0"
    note: "Instantaneous unit hydrograph of a linear reservoir; a non-linear reservoir has no usable unit hydrograph."
---

Suppose that you know how a river responds when one centimetre of water runs off its basin in one hour. What happens if two centimetres run off? A reasonable guess is the same curve, twice as high. And if a second centimetre follows an hour later? The same curve again, shifted by an hour and added to the first. With these two guesses, a single measured response is enough to predict the flood from any storm. That single response is the **unit hydrograph**, and the guesses are its hypotheses.

## Definition and hypotheses

**Rainfall excess**, or effective rainfall, is the part of the rain that becomes direct runoff; the rest infiltrates, is intercepted or evaporates. The **unit hydrograph of duration $D$** is the direct-runoff hydrograph produced by one unit of excess depth (here 1 cm), falling at a uniform rate during the time $D$ and uniformly over the basin. [Baseflow](hydrographs-and-baseflow.md) is excluded and must be separated first.

The method assumes that the basin is

1. **linear**: discharge is proportional to the excess depth, and the effects of different bursts add up;
2. **time-invariant**: the same excess gives the same response in any season and state of the ground;
3. **uniformly covered** by the excess rain.

None is strictly true. They are good approximations for many basins of moderate size, and the reasons why they fail are discussed at the end.

Volume fixes the scale. If the ordinates $u_1, u_2, \dots$ (m³/s per cm) are spaced by $\Delta t$ and the basin has area $A$, then

$$
\Delta t \sum_j u_j = A \times 1\ \text{cm} .
$$

For $A = 36$ km² and $\Delta t = 1$ h, the right side is $3.6\times10^{5}$ m³, so the hourly ordinates must sum to $3.6\times10^5/3600 = 100$ m³/s. This is the first check to make on any unit hydrograph.

## From one burst to a whole storm

Divide the storm into intervals of length $\Delta t = D$, with excess depths $P_1, P_2, \dots$ in centimetres. By proportionality, burst $m$ alone produces $P_m$ times the unit hydrograph. By time invariance, its response is delayed by $m-1$ intervals, so at the end of interval $n$ it contributes $P_m\,u_{n-m+1}$. By superposition, the direct runoff is the sum:

$$
Q_n = \sum_{m=1}^{n} P_m\, u_{n-m+1} ,
$$

where the $P$ and $u$ beyond their last value are zero. This is a discrete [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md): in the language of signals the basin is a [linear time-invariant system](../../signals-and-systems/linear-systems/linear-time-invariant-systems.md).

**Example.** A basin of 36 km² has the 1-hour unit hydrograph

$$
u = 10,\ 30,\ 25,\ 15,\ 10,\ 6,\ 3,\ 1 \quad \text{m}^3/\text{s per cm}
$$

at hours 1 to 8. The sum is 100, as required. A storm leaves an excess of 0.5, 2.0 and 1.0 cm in three successive hours. At hour 4, for instance,

$$
Q_4 = 0.5 \times 15 + 2.0 \times 25 + 1.0 \times 30 = 87.5\ \text{m}^3/\text{s} .
$$

The complete series for hours 1 to 10 is 5, 35, 82.5, 87.5, 60, 38, 23.5, 12.5, 5 and 1 m³/s. The ordinates sum to 350 m³/s, which times 3600 s is $1.26\times10^6$ m³, equal to 3.5 cm over 36 km². Baseflow must be added to obtain the river's total flow.

![The example: each burst of excess rain produces a scaled and delayed copy of the unit hydrograph (coloured lines), and the direct runoff (dark line) is their sum.](../../../figures/hydrology/surface-water/unit-hydrograph-superposition.svg)

## Obtaining a unit hydrograph from records

The simplest case is an isolated storm of nearly uniform intensity. Separate the baseflow, compute the volume of direct runoff, convert it to a depth over the basin, and divide every ordinate by that depth. The duration $D$ is that of the *excess* rain, not of all the rain.

For a complex storm the convolution has to be inverted. With $M$ rainfall pulses and $J$ unknown ordinates there are $M + J - 1$ equations, more than the unknowns if $M > 1$. In matrix form $\mathbf Q = \mathbf P\,\mathbf u$, and [least squares](../../experimental-methods/statistics-for-physics/least-squares-fitting.md) gives

$$
\mathbf u = (\mathbf P^{\mathsf T}\mathbf P)^{-1}\,\mathbf P^{\mathsf T}\,\mathbf Q .
$$

Applied to the error-free example it returns the original ordinates. With real data, small errors in rain and flow can produce oscillating or negative ordinates. Constraints ($u_j \ge 0$, fixed volume) and averaging over several storms are the usual cures.

**Changing the duration.** A unit hydrograph is valid only for its own $D$. To pass from 1 h to 2 h, add the 1-hour curve to itself delayed by one hour: this is the response to 2 cm in 2 h, so halve it. For the example the result is 5, 20, 27.5, 20, 12.5, 8, 4.5, 2 and 0.5, again with sum 100. The peak drops from 30 to 27.5, since the same centimetre arrives more slowly. For arbitrary durations one uses the **S-curve**, the response $S(t)$ to endless excess at the rate of 1 cm per $D$. Subtracting a copy delayed by $D'$ leaves a burst of length $D'$ and depth $D'/D$, hence

$$
u_{D'}(t) = \frac{D}{D'}\,\bigl[S(t) - S(t-D')\bigr] .
$$

As $D' \to 0$ this tends to the **instantaneous unit hydrograph**, $D\,\dd S/\dd t$. For a basin acting as one linear reservoir with constant $K$, it is the exponential $(A \times 1\ \text{cm}/K)\,e^{-t/K}$.

## Synthetic unit hydrographs

Most small basins have no gauge. A **synthetic** unit hydrograph takes its shape from experience elsewhere and its scale from the map. A widely used one, due to the US Soil Conservation Service, is a triangle in which 37.5% of the volume passes before the peak.

Let $T_p$ be the time to peak, $T_b$ the base and $q_p$ the peak.

1. The rising part has area $q_p T_p/2$ and the whole triangle $q_p T_b/2$. Their ratio is $T_p/T_b = 0.375$, so $T_b = 2.67\,T_p$.
2. The whole volume is $V = \tfrac12 q_p T_b$, so $q_p = 2V/(2.67\,T_p) = 0.75\,V/T_p$.
3. With $A$ in km², $V = 10^4 A$ m³ for 1 cm; with $T_p$ in hours, dividing by 3600 s gives

$$
q_p = 2.08\,\frac{A}{T_p} \quad [\text{m}^3/\text{s per cm}] .
$$

In US units the same constant is the well-known 484. It is not universal: the handbook quotes values from about 600 in steep terrain to 100 or less in flat, swampy country.

The time to peak is $T_p = D/2 + L$, where the lag $L$ is measured from the centre of the excess. An average relation is $L = 0.6\,T_c$, with $T_c$ the **time of concentration**, the travel time from the hydraulically farthest point to the outlet. The duration should not exceed about $0.25\,T_p$.

**Example.** Another basin of 36 km² has $T_c = 7$ h. With $D = 1$ h, $T_p = 0.5 + 4.2 = 4.7$ h, $q_p = 2.08 \times 36/4.7 = 15.9$ m³/s per cm and $T_b = 12.5$ h. Check: $\tfrac12 \times 15.9 \times 12.5 \times 3600 \approx 3.6\times10^5$ m³, which is 1 cm over 36 km².

## Limits and common mistakes

- **Large floods are not just scaled small ones.** Deeper water usually flows faster, so a unit hydrograph derived from minor storms may give too low and too late a peak for an extreme one. When water spreads over a floodplain the error can have the opposite sign.
- **Total rain in place of excess.** The method transforms excess into flow. Estimating the excess, from [infiltration](infiltration.md) and wetness, is often the larger uncertainty.
- **Large basins.** Rain is rarely uniform over them. They are divided into sub-basins whose hydrographs are combined by [flood routing](flood-routing.md).
- **Mixed durations.** Hourly rain needs the 1-hour curve.

The method is used to turn [design storms](../water-cycle/areal-precipitation-and-design-storms.md) into design floods.
