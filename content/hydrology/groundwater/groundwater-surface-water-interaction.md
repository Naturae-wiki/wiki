---
id: hydrology/groundwater/groundwater-surface-water-interaction
title: "Groundwater and surface water interaction"
summary: "Gaining and losing streams, the hyporheic zone, springs, and groundwater-fed wetlands and lakes."
prerequisites: [hydrology/groundwater/regional-groundwater-flow, hydrology/surface-water/hydrographs-and-baseflow]
tags: [groundwater, rivers, hyporheic-zone, wetlands]
aliases: [Interazione tra acque sotterranee e superficiali, Scambi falda-fiume, Zona iporeica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Hyporheic zone"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hyporheic_zone"
    license: "CC-BY-SA-4.0"
    note: "Definition and size of the hyporheic zone, causes of exchange, oxygen and nutrient gradients, gaining and losing reaches, methods of study."
  - title: "Baseflow"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Baseflow"
    license: "CC-BY-SA-4.0"
    note: "Gaining and losing reaches and their usual settings, baseflow recession and tracers."
  - title: "Groundwater recharge"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Groundwater_recharge"
    license: "CC-BY-SA-4.0"
    note: "Focused recharge from rivers, lakes and wadis; recharge from small wetlands such as prairie potholes."
---

A river that still flows after weeks without rain is, in most cases, showing us groundwater. The water table meets the land surface along the river, and the aquifer drains into it. Elsewhere the opposite happens: the water table lies deep, and the river leaks into the ground until it may dry up. Rivers, lakes, wetlands and aquifers are therefore parts of one body of water, separated by a bed of sediment. The direction of the exchange depends on which side has the higher head, and its size also depends on how permeable the bed is.

## Gaining and losing streams

Let $h_s$ be the level of the water in the stream and $h_a$ the head in the aquifer just below the bed. The stream is **gaining** where $h_a>h_s$: groundwater enters it, and its discharge grows downstream even without tributaries. It is **losing** where $h_a<h_s$: stream water infiltrates and recharges the aquifer. The same river can gain in one reach and lose in the next, and a reach can change sign with the seasons or during a flood, when the river rises faster than the groundwater and water enters the banks for a time (*bank storage*).

Gaining reaches are common in humid mountain regions, where the water table under the slopes stands above the valley floor. Losing reaches are common in dry regions and in karst.

To estimate the flow, treat the bed as a layer of thickness $b$ and hydraulic conductivity $K_b$, less permeable than the aquifer. Assume that the flow through it is vertical and steady and that the bed is saturated. Darcy's law gives the flux into the stream, a volume per unit area and time:

$$
q=K_b\,\frac{h_a-h_s}{b},
$$

and a reach of width $w$ and length $L$ receives $Q=q\,wL$. The ratio $K_b/b$ is the *conductance* of the bed per unit area.

**Example.** Take $K_b=0.5\ \mathrm{m/d}$, $b=0.5\ \mathrm{m}$, $w=10\ \mathrm{m}$, and an aquifer head $0.20\ \mathrm{m}$ above the stream. Then $q=0.20\ \mathrm{m/d}$, and a kilometre of stream gains $Q=0.20\times10\times1000=2000\ \mathrm{m^3/d}$, about $23\ \mathrm{L/s}$. Two decimetres of head, hard to see in the landscape, feed a small brook.

## When the stream is disconnected

If the water table falls far enough, the sediment under the bed is no longer saturated. The stream is then **disconnected**: it loses water that percolates through an unsaturated zone. The formula above stops being valid, because the aquifer no longer touches the bed.

The flux has a limit. Let $y$ be the depth of the stream, and measure heights from the bottom of the bed layer. The head on top is $b+y$. At the bottom the pressure is close to atmospheric, neglecting the small suction of the sediment below, so the head there is zero. The loss is

$$
q_{\max}=K_b\,\frac{b+y}{b}.
$$

It does not contain the depth of the water table. With the bed of the example and $y=1.0\ \mathrm{m}$, $q_{\max}=0.5\times1.5/0.5=1.5\ \mathrm{m/d}$. Lowering the water table by another ten metres would not increase the leakage, but pumping would still take water from the aquifer. A river that seems indifferent to pumping may simply be disconnected already.

![Computed exchange between a stream 1 m deep and an aquifer, through a bed 0.5 m thick with $K_b$ = 0.5 m/d. Below the bottom of the bed the loss no longer depends on the aquifer head.](../../../figures/hydrology/groundwater/stream-aquifer-exchange.svg)

## Wells that capture stream water

A well near a river first takes water from storage. As its [cone of depression](well-hydraulics.md) reaches the river, it reduces the inflow to the river or draws water out of it. The well has the same effect on the discharge of the river in both cases.

Consider an idealised case: a straight river that cuts the whole thickness of the aquifer, with no resistant bed, at distance $d$ from a well that pumps $Q_w$. The aquifer has transmissivity $T$ and storativity $S$, both constant. If we add up the drawdown along the direction of the river, the problem becomes one-dimensional. The sum $\sigma(x,t)=\int s\,\dd y$ obeys the diffusion equation with diffusivity $T/S$, is zero at the river, and has a point sink at $x=d$. For a sink that acts for an instant, the fraction of the pumped volume that has come from the river after a time $\tau$ is the probability that a diffusing particle released at $d$ has reached the boundary, $\operatorname{erfc}\sqrt{d^2S/(4T\tau)}$. For steady pumping, add the instants of pumping. The *rate* at which the river supplies the well at time $t$ is the integral of the arrival rates, and so

$$
\frac{Q_r}{Q_w}=\operatorname{erfc}\sqrt{\frac{d^2S}{4Tt}} .
$$

With $d=200\ \mathrm{m}$, $S=0.20$, $T=400\ \mathrm{m^2/d}$ and $t=100\ \mathrm{d}$, the argument is $\sqrt{0.05}=0.224$ and the ratio is $0.75$: after 100 days the river is losing flow at three quarters of the pumping rate. (The share of the total volume pumped so far is smaller, because the ratio started from zero.) The limits are sensible: the ratio is zero at the start and tends to one after a long time. When the pump stops, the depletion does not stop with it, because the cone must fill again. A bed of low conductance delays the effect.

## The hyporheic zone

Even where a stream neither gains nor loses on average, water keeps entering and leaving its bed. The **hyporheic zone** is the sediment beneath and beside the channel where stream water and shallow groundwater mix. It may be a few centimetres thick or extend for tens of metres. The exchange is driven by small differences of head: flow over a ripple or a riffle raises the pressure on one side, and meanders and steps create gradients through the banks. Rough beds produce short paths, and large forms such as meanders and pool-riffle sequences produce long ones.

Two numbers describe it. If stream water enters the bed at a rate $q_h$ (volume per bed area and time) and the exchanged layer has thickness $\delta$ and porosity $n$, the mean residence time is $\tau=n\delta/q_h$. Along the stream, the discharge that has never entered the bed falls as $\dd Q_0/\dd x=-q_hw\,Q_0/Q$, which gives

$$
Q_0(x)=Q\,e^{-x/\ell},\qquad \ell=\frac{Q}{q_h w}.
$$

For $Q=1.0\ \mathrm{m^3/s}$, $w=10\ \mathrm{m}$ and an assumed $q_h=1.0\ \mathrm{m/d}$, we find $\ell=86\,400/10=8640\ \mathrm{m}$. After about $9\ \mathrm{km}$, $63\%$ of the water has passed through the bed at least once. With $\delta=0.30\ \mathrm{m}$ and $n=0.30$, each passage lasts on average $0.09\ \mathrm{d}$, about two hours. In that time the water meets surfaces covered with microbes. Stream water usually brings oxygen, while groundwater is often poor in oxygen and carries dissolved nutrients, so strong chemical gradients form over short distances. The exchange also moderates temperature and gives shelter to invertebrates and fish eggs.

The net gain or loss of a reach says nothing about this circulation: hyporheic water returns to the stream, so it cancels in the balance.

## Springs, wetlands and lakes

A **spring** is a concentrated outflow, where the water table meets a slope, where a permeable layer rests on a less permeable one, or where a fault or conduit opens. Springs in [karst](karst-hydrogeology.md) respond to rain especially fast and strongly.

**Wetlands** can receive groundwater, supply it, or do both in different seasons. A wetland fed by groundwater generally has a steadier water level than one fed by rain alone, and its water usually carries dissolved minerals. Small wetlands in depressions can be important places of [recharge](groundwater-recharge.md). Many **lakes** are *flow-through* lakes: groundwater enters on the uphill side and leaves on the downhill side. Seepage is generally strongest near the shore, because the flow lines crowd there.

## Measuring the exchange

- **Differential gauging**: measure the discharge at two sections and subtract the tributaries. If the readings are $2.00$ and $2.15\ \mathrm{m^3/s}$, each with a $5\%$ uncertainty, the gain is $0.15\pm0.15\ \mathrm{m^3/s}$, so the sign itself is doubtful. Longer reaches or low flow help.
- **Head and temperature**: small piezometers in the bed give the sign of the gradient. Groundwater keeps a nearly constant temperature, so upwelling appears cool in summer and mild in winter.
- **Tracers**: a salt or dye added to the stream shows storage in the bed by the long tail of its passage; natural solutes separate groundwater from storm water.
- **Seepage meters**: a chamber pressed in the bed collects the flux, but at one point only.

A frequent mistake is to take $K_b$ from a sample and apply it to a whole river. Beds are clogged by silt in some places and scoured by floods in others, and in practice the conductance is fitted by comparing a model with measured heads and flows. The exchange also carries dissolved substances: see [contaminant transport](contaminant-transport-in-groundwater.md).
