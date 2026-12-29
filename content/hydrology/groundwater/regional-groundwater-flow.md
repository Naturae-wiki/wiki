---
id: hydrology/groundwater/regional-groundwater-flow
title: "Regional groundwater flow systems"
summary: "Recharge and discharge areas, Toth flow systems, flow nets in aquifers and travel times of groundwater."
prerequisites: [hydrology/groundwater/hydraulic-conductivity]
tags: [groundwater, flow-net, recharge, residence-time]
aliases: [sistemi di flusso di Tóth, circolazione idrica sotterranea regionale, tempi di residenza delle acque sotterranee]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "A review on the state of knowledge, conceptual and theoretical contentions of major theories and principles governing groundwater flow modeling"
    author: "K. R. Mussa, I. C. Mjemah, A. N. N. Muzuka"
    url: "https://link.springer.com/article/10.1007/s13201-020-01202-6"
    license: "CC-BY-4.0"
    note: "Local, subregional (here: intermediate) and regional flow systems after Tóth (1963); control of the water table by topography or recharge."
  - title: "Groundwater"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Groundwater"
    license: "CC-BY-SA-4.0"
    note: "Residence times from days to millennia; Great Artesian Basin: age pattern, about 1000 km in 1 million years, about 1 m per year."
  - title: "Flow net"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Flow_net"
    license: "CC-BY-SA-4.0"
    note: "Definition and rules of construction of flow nets, equal discharge in each stream tube, sections and maps."
---

Rain that reaches the water table on a hill comes back to the surface somewhere lower down, in a spring, a marsh or the bed of a river. Between the two places it follows a long curved path. It goes down under the hill, along under the slope, and up again under the valley. Water that enters near the valley makes a short, shallow trip, while water that enters near the divide may go very deep. If the slope carries smaller hills, each one can have its own small loop, with a larger, slower circulation passing underneath. The shape of the land thus organises the groundwater into nested systems, and decides whether the water in a well fell as rain a few years ago or many thousands of years ago.

## Recharge and discharge areas

In a **recharge area** the saturated flow just below the water table has a downward component. In a **discharge area** it has an upward one. Between them lies a zone where the flow is mostly lateral, often called the midline area.

These are statements about the head. Since water moves towards lower $h$, two wells side by side, open at different depths, tell the areas apart:

- if the deeper well has the *lower* head, water is going down: recharge;
- if the deeper well has the *higher* head, water is coming up: discharge.

Suppose that wells open $10$ and $40\unit{m}$ below ground show heads of $102.0$ and $101.4\unit{m}$. The vertical gradient is $0.6/30=0.02$, downwards. With a vertical [conductivity](hydraulic-conductivity.md) of $10^{-7}\unit{m/s}$ the flux is $2\times10^{-9}\unit{m/s}$, or $63\unit{mm}$ per year, a plausible [recharge](groundwater-recharge.md).

Under hills the water table is usually higher than under valleys, though with gentler slopes than the ground. The highs are then recharge areas and the lows discharge areas. This is common in humid regions, but it is not a law. In dry regions, or in very permeable rock, the water table may be deep and follow the ground hardly at all.

## A basin with a single slope

We can calculate the simplest case, in the spirit of the solutions published by the hydrogeologist József Tóth in the 1960s. Take a vertical section from a divide at $x=0$ to a valley at $x=L$, with these assumptions:

- the flow is steady and two-dimensional, and the rock is uniform and isotropic;
- the base $z=0$ is impermeable, and by symmetry no water crosses $x=0$ and $x=L$;
- the relief of the water table is small compared with the depth, so the known head can be applied on the flat line $z=D$ instead of on the true surface.

Let the water table be $h=\bar h+A\cos(\pi x/L)$, which falls by $2A$ from divide to valley. Inside, the [flow equation](groundwater-flow-equation.md) reduces to Laplace's equation $\nabla^2h=0$. We try $h=\bar h+\cos(\pi x/L)\,Z(z)$. It satisfies the side conditions, and requires $Z''=(\pi/L)^2Z$. The condition $Z'(0)=0$ at the base selects the hyperbolic cosine, and $Z(D)=A$ fixes the constant:

$$
h=\bar h+A\,\frac{\cosh(\pi z/L)}{\cosh(\pi D/L)}\,\cos\frac{\pi x}{L}.
$$

By Darcy's law the flux entering downwards through the top is $K\,\partial h/\partial z$ at $z=D$:

$$
R(x)=\frac{\pi KA}{L}\,\tanh\!\left(\frac{\pi D}{L}\right)\cos\frac{\pi x}{L}.
$$

It is positive on the upper half of the slope and negative on the lower half. All that enters, per unit width, is the integral from $0$ to $L/2$:

$$
Q=KA\,\tanh\frac{\pi D}{L}.
$$

**Limits.** For a very deep basin $Q\to KA$: beyond a depth of about $L$, more rock adds almost nothing. For a shallow one, $Q\approx K(2A)D\cdot\dfrac{\pi}{2L}$, that is Darcy's law with the total fall $2A$ over the length $L$, times $\pi/2$ because the slope is steepest in the middle.

**Example.** With $L=10\unit{km}$, $D=1\unit{km}$, $A=50\unit{m}$ and $K=10^{-6}\unit{m/s}$, we have $\tanh0.314=0.304$ and $Q=1.5\times10^{-5}\unit{m^2/s}=480\unit{m^2/yr}$. Spread over the $5\unit{km}$ of the recharge area it is $96\unit{mm}$ per year. The climate must be able to supply it. If it cannot, the water table falls until the two agree: strictly, recharge is the cause and the height of the water table the result.

## Adding hills: Tóth's nested systems

Laplace's equation is linear, so solutions can be added. Let the slope carry smaller undulations of amplitude $B$, with $m$ half waves along $L$, $B\cos(m\pi x/L)$. They add the term

$$
B\,\frac{\cosh(m\pi z/L)}{\cosh(m\pi D/L)}\cos\frac{m\pi x}{L}.
$$

If the basin is deep compared with a hill, this term decreases below the water table approximately as $e^{-m\pi(D-z)/L}$. Each time we go down by $L/(m\pi)$ it is reduced by $e$. Small hills are felt only at small depths, and the general slope is felt to the bottom. This explains the three kinds of **flow system** that Tóth distinguished:

- **local**: from a hill to the adjacent valley;
- **intermediate**: from a hill to a lower valley, passing beneath at least one other hill;
- **regional**: from the main divide to the lowest valley.

![Selected streamlines, computed, in a uniform basin 10 km long and 1 km deep, for a smooth slope (top) and the same slope with hills 20 m high (bottom). The upper curves show the shape of the water table, exaggerated and shifted. Strips: recharge (ochre), discharge (blue). Vertical scale exaggerated.](../../../figures/hydrology/groundwater/nested-flow-systems.svg)

In the lower panel $B=10\unit{m}$ and $m=9$, so the decay length is $354\unit{m}$. There are five recharge areas and five discharge areas instead of one of each. The total recharge is $90\unit{m}$ times $K$ against $15\unit{m}$ times $K$ in the upper panel, six times as much. Most of it circulates in local systems. Only about $1.4\unit{m}$ times $K$, less than $2\%$, travels the whole way from divide to valley. When the undulations are weak enough, no local cells form and the hills merely bend the streamlines. In this basin, with $m=9$, the calculation keeps a single recharge area at $B=0.8\unit{m}$ and breaks it up at $B=1\unit{m}$. In a shallow basin low undulations are thus enough.

Geology modifies the picture. A permeable layer at depth collects water and favours the regional system, while an [aquitard](aquifers-and-aquitards.md) weakens the exchange between shallow and deep parts.

## Flow nets

The same information can be drawn as a **flow net**: lines of equal head, and streamlines that cross them at right angles where the rock is isotropic. Draw the streamlines so that the same discharge $\Delta Q$ passes between neighbours. If two equipotentials differ by $\Delta h$, and a cell has length $\ell$ and width $w$, then

$$
\Delta Q=K\,w\,\frac{\Delta h}{\ell}.
$$

With "square" cells, $w=\ell$, every tube carries $K\,\Delta h$ ([the same construction](../../structural-engineering/geotechnical-and-hydraulic-engineering/seepage-through-soils.md) is used under dams). Crowded streamlines mean fast flow. A flow net can also be drawn on a map of heads measured in one aquifer, with $T$ in place of $K$. There, if a tube keeps its discharge and its width while the gradient doubles, the transmissivity has halved. If the vertical scale is exaggerated, as in the figure, right angles do not look right.

## Travel times

The water moves at the speed $v=q/n_e$, with $n_e$ the effective porosity. The time along a streamline is $\int\dd\ell/v$. For the single slope, with $n_e=0.20$, numerical integration gives:

- the $10\%$ of the water that enters nearest the midline needs less than $1200$ years;
- the median is about $3500$ years;
- the $10\%$ that enters nearest the divide needs more than $8000$ years.

A simple balance checks this. The volume of water per unit width is $n_eLD=2\times10^6\unit{m^2}$, and divided by $Q$ it gives a **mean residence time** of $4200$ years, between the median and the slow tail. The time is long because the fastest water under this slope moves at only about $2.5\unit{m}$ per year. It is also proportional to $n_e/K$: with $K$ a hundred times larger and the same water table, thousands of years would become decades.

Observed ages cover a similar span and more. Residence times range from days to millennia, and in the Great Artesian Basin of Australia water has been found to be more than a million years old. There, ages increase from the recharge zone in the east towards the west. A path of almost $1000\unit{km}$ in a million years implies about $1\unit{m}$ per year, the same order as in our example.

## Common mistakes and where this leads

- **"Water flows from high to low pressure."** Under a hill it goes down, towards *higher* pressure. What falls is the head.
- **Reading a young shallow sample as the age of the aquifer.** One borehole can cross local and regional systems with very different ages.
- **Taking one age as exact.** A well mixes water from many streamlines, and dispersion blurs them.
- **Trusting the box.** Uniform rock and a fixed water table are model assumptions, useful for understanding and not for predicting a particular spring.

Discharge areas are where [groundwater meets rivers and lakes](groundwater-surface-water-interaction.md). The paths and times found here also set how long a [contaminant](contaminant-transport-in-groundwater.md) stays underground.
