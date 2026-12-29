---
id: geology/geomorphology/river-profiles-and-base-level
title: "River profiles and base level"
summary: "The concave longitudinal profile, graded rivers, base level, knickpoints and the stream-power law of incision."
prerequisites: [geology/geomorphology/landscape-evolution]
tags: [geomorphology, rivers, erosion, stream-power]
aliases: ["profilo longitudinale di un fiume", "livello di base", "profilo di equilibrio"]
references:
  - title: "Stream power"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Stream_power
    license: CC-BY-SA-4.0
    note: "Checked: origin with Bagnold, derivation of total and unit stream power, transition near 30-35 watts per square metre."
  - title: "Knickpoint"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Knickpoint
    license: CC-BY-SA-4.0
    note: "Checked: causes and examples of knickpoints, migration rates, Niagara, terraces left behind, cases where a knickzone stays in place."
  - title: "Base level"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Base_level
    license: CC-BY-SA-4.0
    note: "Checked: definition, Powell 1875, ultimate and local base levels, Messinian fall, Nile flooding, causes of change."
  - title: "Hack's law"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hack%27s_law
    license: CC-BY-SA-4.0
    note: "Checked: relation between stream length and basin area, exponent slightly below 0.6 in most basins."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Follow a river from its source to the sea and plot its height against distance. In most rivers the curve is steep at the start and flattens out downstream: it is concave upwards. This is not an accident of where the mountains stand. A small stream near the divide has little water and needs a steep slope to do any work on its bed. Far downstream the same river carries a hundred or a thousand times more water and can do the same work on a gentle slope. The profile records this trade between water and slope, and also the history of whatever has disturbed it, such as uplift, a fall of the sea or a band of hard rock.

## Base level and the graded river

A river cannot cut far below the water body into which it flows. That level is its **base level**, a term introduced by John Wesley Powell in 1875. For rivers that reach the ocean, sea level is the **ultimate base level**. **Local base levels** lie upstream of it: a lake, a reservoir or a bar of resistant rock holds up the river above for as long as it lasts. A river that ends in a closed basin has its own base level, which may be far from sea level in height.

The **longitudinal profile** is the height $z$ of the bed as a function of the distance $x$ from the divide. Its slope is $S = -\dd z/\dd x$, positive downstream. A river is called **graded** when its slope is adjusted, over many years, so that it just carries the water and sediment that reach it, without lasting erosion or deposition. If more sediment arrives, some is deposited, the slope steepens and the transport increases until the balance returns. A river in rising land can also have a steady profile if it cuts down exactly as fast as the rock is uplifted. The height then stays the same although the rock keeps passing through it.

## Stream power and the law of incision

Water that flows steadily does not speed up, so the potential energy it loses is spent on friction and on work against the bed. In each metre of channel this power is the **stream power**

$$
\Omega = \rho gQS ,
$$

with $\rho$ the density of water and $Q$ the discharge in $\mathrm{m^3/s}$. It is in $\mathrm{W/m}$. Divided by the channel width $W$ it gives the **unit stream power** $\omega = \rho gQS/W$, in $\mathrm{W/m^2}$. For $Q = 50\unit{m^3/s}$, $S = 0.002$ and $W = 25\unit{m}$, $\Omega = 981\unit{W/m}$ and $\omega = 39\unit{W/m^2}$. Several studies place the change from stable channels to channels that reshape themselves near $30$ to $35\unit{W/m^2}$.

Suppose that a river cuts into rock at a rate $E$ proportional to $\omega$. Discharge grows roughly in proportion to the **drainage area** $A$, the area that feeds the river above the point considered, and width roughly as $\sqrt Q$. Then $\omega \propto A\,S/A^{1/2} = A^{1/2}S$. More generally one writes the **stream-power law**

$$
E = K A^m S^n .
$$

The argument above gives $m = \tfrac12$ and $n = 1$. Taking erosion proportional to the bed shear stress instead gives other exponents but a similar ratio $m/n$, about $0.4$ to $0.5$ depending on the friction law. The coefficient $K$ contains rock strength, climate and channel shape. Its units depend on $m$; for $m = \tfrac12$ it is in $\mathrm{yr^{-1}}$. The law is semi-empirical: $K$, $m$ and $n$ are fitted to real rivers, not derived from first principles.

**Why the profile is concave.** If the land rises at rate $U$ relative to base level, the bed changes as $\partial z/\partial t = U - KA^mS^n$. In the steady state

$$
S = \left(\frac UK\right)^{1/n} A^{-m/n} .
$$

$A$ increases downstream, so $S$ decreases: the profile is concave. On logarithmic axes slope against area is a straight line. Its gradient is $-m/n$, and its height tells how large $U/K$ is. A steep river may mean fast uplift *or* hard rock.

![Left: the model river of the worked example before a sudden 100 m fall of base level (solid) and 100,000 and 300,000 years later. The knickpoint, drawn as a vertical step, separates the part that has responded from the part that has not. The dotted line is the original base level, and the vertical scale is strongly exaggerated. Right: slope against drainage area in the steady state on logarithmic axes, for uplift rates U and 2U.](../../../figures/geology/geomorphology/river-profile-and-knickpoint.svg)

## Worked example

Take $m = \tfrac12$, $n = 1$, $U = 0.5\unit{mm/yr}$ and $K = 1.0\times10^{-5}\unit{yr^{-1}}$, illustrative but reasonable values. Then $S = 50/\sqrt A$ with $A$ in $\mathrm{m^2}$.

- At $A = 1\unit{km^2} = 10^6\unit{m^2}$, $S = 0.05$: a fall of $50\unit{m}$ per kilometre.
- At $A = 1000\unit{km^2}$, $S = 0.0016$, or $1.6\unit{m}$ per kilometre.

To obtain the profile we need $A$ at each distance. **Hack's law** states that the length of the longest stream in a basin follows $L = CA^h$, with $h$ slightly less than $0.6$ in most basins. With $h = 0.6$ and an assumed $C = 1.3$ (kilometres and square kilometres), a river $100\unit{km}$ long drains $1390\unit{km^2}$. Integrating $S$ upstream from the mouth gives a height of $88\unit{m}$ at $x = 50\unit{km}$, $256\unit{m}$ at $10\unit{km}$ and $431\unit{m}$ at $1\unit{km}$. The upper 9 of these 99 km account for 40% of the height.

## Knickpoints: news travelling upstream

What happens if base level suddenly falls? The mouth becomes too steep, and erosion there is fast. Farther up, the river has not noticed anything. The boundary between the two is a **knickpoint**, a sharp break of slope such as a rapid or a waterfall, and it moves upstream.

For $n = 1$ the law shows this directly. With $S = -\partial z/\partial x$ it reads

$$
\frac{\partial z}{\partial t} - KA^m\,\frac{\partial z}{\partial x} = U ,
$$

a wave equation of first order. Disturbances travel towards smaller $x$ with speed

$$
c = KA^m .
$$

In the example $c = 0.32\unit{m/yr}$ where $A = 1000\unit{km^2}$ and only $0.03\unit{m/yr}$ where $A = 10\unit{km^2}$. The knickpoint slows down as it climbs into smaller basins. It covers the first $32\unit{km}$ in 100,000 years, and reaches the point $1\unit{km}$ from the divide after about 860,000 years. A landscape can therefore go on answering an event long after it has ended.

Observed waterfalls usually retreat between $1\unit{mm}$ and $10\unit{cm}$ per year, with exceptions. Niagara retreated by about $1\unit{m}$ per year around 1900 and now retreats by about $10\unit{cm}$ per year.

Not every knickpoint is a travelling wave. A band of resistant rock can hold one almost in place. An active fault renews its own. Glaciers leave hanging valleys, such as that of Bridalveil Fall in Yosemite. In some rivers dated terraces indicate that the whole reach was lowered evenly while the steep zone stayed where it was. Which case applies has to be shown for each river.

## When base level moves

Base level changes when the sea rises or falls, when land moves tectonically, when one river captures another and when sediment fills a basin. The most dramatic known case is the Messinian salinity crisis, near the end of the [Miocene](../earth-history/cenozoic-era.md). The Mediterranean was cut off from the ocean and much of its water evaporated. Its level is thought to have dropped by more than $1000\unit{m}$, although the amount is debated, and the rivers around it cut deep valleys, now buried or drowned. When the sea returned, it flooded the lower Nile valley up to about $900\unit{km}$ inland.

A rise makes rivers deposit sediment and drowns their lower valleys, which become *rias*. A fall leaves old floodplains standing as [terraces](river-channel-patterns.md) above the new river.

Profiles are extracted today from digital elevation models, which give $z$, $S$ and $A$ along each channel. Terraces, once dated, supply past positions of the bed and so rates of incision.

## Common mistakes and limits

- **"Rivers are steep where they erode most."** In the steady state all points of the model river erode at the same rate, $U$, with very different slopes.
- **Reading every waterfall as a sign of uplift.** Rock type, glaciers and landslides make them too.
- **Assuming that a sea-level fall always causes incision.** If the exposed sea floor is no steeper than the river, the river simply extends across it.
- **Trusting $K$.** The law ignores floods below which nothing moves, and sediment, which both wears the bed and protects it. Near the divide, [mass wasting](mass-wasting.md) replaces rivers as the main agent.

## Connections

This page gives the river's part in [landscape evolution](landscape-evolution.md): rivers set the pace, and hillslopes follow. Uplift comes from [mountain building](../tectonics-and-mountain-building/orogeny.md) and [isostasy](../tectonics-and-mountain-building/isostasy.md). The grains that a given flow can move are treated under [erosion and sediment transport](../weathering-and-sedimentary-rocks/erosion-and-sediment-transport.md), and the travelling solution is an example of the [method of characteristics](../../differential-equations/partial-differential-equations/method-of-characteristics.md).
