---
id: hydrology/surface-water/hydrographs-and-baseflow
title: "Streamflow hydrographs and baseflow"
summary: "Shape of the storm hydrograph, lag time, recession curves and separating quickflow from baseflow."
prerequisites: [hydrology/surface-water/runoff-generation, hydrology/surface-water/drainage-basins]
tags: [hydrology, hydrograph, baseflow, recession, linear-reservoir]
aliases: [idrogramma di piena, deflusso di base, curva di esaurimento]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Hydrograph"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydrograph"
    license: "CC-BY-SA-4.0"
    note: "Parts of the hydrograph, definitions of lag time, time to peak and time of concentration, arbitrariness of baseflow separation."
  - title: "Baseflow"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Baseflow"
    license: "CC-BY-SA-4.0"
    note: "Definition and origin of baseflow, geology, tracers, recession curve, effects of forest, cities and agriculture."
  - title: "Runoff model (reservoir)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Runoff_model_(reservoir)"
    license: "CC-BY-SA-4.0"
    note: "Linear reservoir: outflow proportional to storage, exponential recession, reaction factor increasing with storage in the non-linear case."
---

A river does not stop when the rain stops. After a storm it rises within hours, falls again over the next day or so, and then goes on flowing for weeks under a clear sky, a little less each day. The quick rise and fall is water that reached the channel by fast routes. The long tail is the slow emptying of stores under the ground. A graph of flow against time records both, and much of practical hydrology consists in reading that graph.

## The parts of a storm hydrograph

A **hydrograph** is the graph of the discharge $Q$ (m³/s) through a river section against time. For a single storm it shows:

- the **approach segment**, the flow before the storm;
- the **rising limb**, as water from an ever larger part of the [basin](drainage-basins.md) arrives;
- the **peak**;
- the **falling** or **recession limb**, during which the basin releases what it has stored.

Rain is drawn above it as bars, a graph called a **hyetograph**. The delay between the two is described by several times, and definitions vary between authors. Here the **lag time** runs from the maximum rainfall to the peak discharge, and the **time to peak** from the start of the rain to the peak. Others measure the lag from the centre of the rainfall excess, so a quoted lag needs its definition.

A steep, narrow hydrograph, often called *flashy*, points to a small, steep, compact, paved or impermeable basin. A low, broad one points to storage: permeable soils, lakes, wetlands, or a long channel network. The [routes taken by the water](runoff-generation.md) matter as much as the distance.

## Recession: a store that empties

**Baseflow** is the part of streamflow sustained between rain events by delayed pathways, chiefly the drainage of groundwater and moist soil near the valley. Its decline has a simple first model.

Let $S$ (m³) be the water stored above the level of the stream. Assume that

1. there is no recharge, evaporation or pumping during the recession;
2. outflow is proportional to storage, $S = K\,Q$, with a constant $K$ that has the dimension of time. This is a **linear reservoir**.

Conservation of mass says that storage falls at the rate of the outflow, $\dd S/\dd t = -Q$. Substituting $S = KQ$:

$$
K\,\frac{\dd Q}{\dd t} = -Q
\quad\Rightarrow\quad
\frac{\dd Q}{Q} = -\frac{\dd t}{K}
\quad\Rightarrow\quad
Q(t) = Q_0\,e^{-t/K} .
$$

On a logarithmic discharge axis the recession is a straight line; in natural logarithms its slope is $-1/K$. The volume still to drain at any moment is the integral of the future flow, $\int_t^\infty Q\,\dd t' = K\,Q(t) = S(t)$, as it must be.

The constant $K$ reflects how easily the store drains: it is large where the ground holds much water and yields it slowly.

**Example.** A basin of 100 km² has $Q = 5.0$ m³/s on day 5 after a storm and $4.0$ m³/s on day 10, with no rain between. Then

$$
K = \frac{10-5}{\ln(5.0/4.0)} = 22.4\ \text{days} .
$$

If the drought continues, day 30 should have $5.0\,e^{-25/22.4} = 1.64$ m³/s. The storage left on day 10 is $S = 4.0 \times 22.4 \times 86\,400 = 7.7\times10^{6}$ m³, or 77 mm spread over the basin. Check without exponentials: every 5 days the flow is multiplied by 0.8, and five such steps from day 5 give $5.0 \times 0.8^5 = 1.64$ m³/s.

Real recessions are often curved on the logarithmic plot, falling fast at first and more slowly later. There are two common explanations: several stores with different $K$ drain together, or one store is non-linear, with an outflow that rises faster than in proportion to $S$. The curve alone cannot always tell them apart. A forecast from the first days of a recession therefore tends to underestimate the flow weeks later.

![A synthetic storm computed from two linear reservoirs, one fast and one slow. Left: total flow, the true slow component of the model and a straight-line separation. Right: the same total flow on a logarithmic axis, where the late recession becomes the straight line of the slow store.](../../../figures/hydrology/surface-water/storm-hydrograph-and-recession.svg)

## Separating quickflow from baseflow

**Quickflow**, or direct runoff, is what remains of the storm hydrograph when baseflow is taken away. The gauge measures only the sum, so the split has to be assumed. Common choices are:

- **Straight line**: join the start of the rise to a point on the recession limb where quickflow is judged to have ended, often the point where the logarithmic plot becomes straight.
- **Recession extension**: continue the old recession under the storm until the peak, then rise to meet the new one.
- **Digital filter**: treat baseflow as the slowly varying part of a long daily record. It is reproducible and quick, but its parameter is chosen, not measured.

The ratio of baseflow volume to total volume over a long period is the **baseflow index**, a number between 0 and 1 that is useful for comparing basins treated with the same method.

**Example.** Above the separation line, a storm on the same 100 km² basin leaves a triangle with a base of 24 h and a height of 30 m³/s. The quickflow volume is

$$
V = \tfrac12 \times 86\,400\ \text{s} \times 30\ \text{m}^3/\text{s} = 1.30\times10^{6}\ \text{m}^3 ,
$$

which is 13 mm over the basin. If 40 mm of rain fell, the **runoff coefficient** of the event is $13/40 \approx 0.32$. The other 27 mm wetted the soil, evaporated, or went to recharge the slow store. A result above 1 would show an error in the rainfall, the area or the separation, or a contribution from melting snow.

The figure shows how much freedom there is. In the model that generated it the slow component is known exactly, and the straight line misses it. Groundwater discharge can itself increase during a storm, and the same molecule may travel partly underground and partly over the surface. The separation is a convention, useful when applied consistently.

## What tracers add

Dissolved salts or water isotopes ask a different question: is this water from the present storm, or was it in the basin already? If event water has concentration $C_e$, pre-event water $C_p$ and the stream $C$, conservation of water and tracer gives

$$
Q = Q_e + Q_p, \qquad C\,Q = C_e Q_e + C_p Q_p
\quad\Rightarrow\quad
\frac{Q_p}{Q} = \frac{C - C_e}{C_p - C_e} .
$$

This assumes two sources with constant and clearly different concentrations, and a tracer that does not react. Old water can arrive quickly, pushed out by the new, so "pre-event" is not a synonym of "baseflow".

## Common mistakes

- **Baseflow is not all the groundwater.** It is only the part that reaches the stream; some flows on beneath it or leaves by other routes.
- **The peak of flow is not the moment of heaviest rain**, and the flood may arrive under a blue sky.
- **Fitting $K$ to a disturbed recession.** Evaporation, abstraction or a small shower alter the slope. Several dry periods should be compared.
- **Assuming a direction for human effects.** Paving reduces infiltration and tends to lower baseflow, but leaking pipes can raise it. Removing forest can raise it for a time, because less water is transpired.

Once quickflow has been isolated, one can ask how it responds to each millimetre of effective rain: that is the [unit hydrograph](unit-hydrograph.md). The low end of the recession governs [droughts](droughts.md), and its underground source is treated in [groundwater and surface-water interaction](../groundwater/groundwater-surface-water-interaction.md).
