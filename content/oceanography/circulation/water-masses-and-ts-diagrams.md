---
id: oceanography/circulation/water-masses-and-ts-diagrams
title: "Water masses and temperature-salinity diagrams"
summary: "Identifying water masses such as North Atlantic Deep Water and Antarctic Bottom Water from their temperature and salinity."
prerequisites: [oceanography/seawater/potential-temperature-and-density-of-seawater]
tags: [water-masses, ts-diagram, mixing, deep-water, tracers]
aliases: [masse d'acqua oceaniche, diagramma T-S, diagramma temperatura-salinità]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Temperature–salinity diagram"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Temperature%E2%80%93salinity_diagram"
    license: "CC-BY-SA-4.0"
    note: "Axes, isopycnals and their curvature, conservation of potential temperature and salinity away from the surface."
  - title: "North Atlantic Deep Water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/North_Atlantic_Deep_Water"
    license: "CC-BY-SA-4.0"
    note: "2.0-3.5 degrees C, practical salinity 34.9-35.0, 1500-4000 m, formation, high oxygen and CFC, spreading along the western boundary."
  - title: "Antarctic bottom water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Antarctic_bottom_water"
    license: "CC-BY-SA-4.0"
    note: "-0.8 to 2 degrees C, absolute salinity 34.6-35.0 g/kg, below 4000 m, formation in polynyas by cooling and brine rejection."
  - title: "Antarctic Intermediate Water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Antarctic_Intermediate_Water"
    license: "CC-BY-SA-4.0"
    note: "3-7 degrees C and salinity 34.2-34.4 when formed, salinity minimum at 700-1200 m, density 1026.82-1027.43, minimum traceable to about 20 N."
---

Lower a bottle to three thousand metres in the tropical Atlantic and the water that comes up is at about three degrees. Nothing in the tropics makes water that cold. It was cooled at the surface near Greenland, sank, and crept south for thousands of kilometres. We know this because the water carries papers: its temperature and its salinity, stamped on it when it last touched the air, and nearly unchanged since.

A body of water with a common origin and a recognisable set of properties is called a **water mass**. The tool for reading its papers is a simple graph, with salinity on one axis and temperature on the other. Depth and position do not appear, and that is the strength of the method: water from different places that shares an origin falls on the same spot.

## Why temperature and salinity are good labels

Away from the surface there is almost nothing that can heat a parcel of water, cool it, or add or remove salt or fresh water. Two processes remain: compression, and mixing with neighbours.

Compression warms sinking water slightly without any exchange of heat. The effect is removed by using the **potential temperature** $\theta$, the temperature the parcel would have if brought to the surface without exchanging heat, as explained in [potential temperature and density](../seawater/potential-temperature-and-density-of-seawater.md). With that correction, $\theta$ and the salinity $S$ are **conservative**: in the interior they change only by mixing. (Geothermal heat adds a small correction near the bottom.) Salinity is given here on the practical scale, which has no unit; the [mass of salt per kilogram](../seawater/seawater-composition-and-salinity.md) in grams is about $0.5\%$ larger as a number.

Oxygen and nutrients are useful labels too, but not conservative: living things consume oxygen and release nutrients as the water ages. They tell roughly how long ago the water left the surface. Man-made gases such as chlorofluorocarbons, which entered the sea from the air, mark water that sank in recent decades.

## Reading the diagram

By convention $\theta$ is on the vertical axis and $S$ on the horizontal one. Each sample is a point; a profile from surface to bottom is a curve. The lines of constant potential density can be drawn in advance, because density depends on $\theta$ and $S$ alone once a reference pressure is chosen. Potential density is written as $\sigma_0=\rho-1000\unit{kg/m^3}$, with $\rho$ evaluated at the pressure of the surface.

For small changes

$$
\frac{\dd\rho}{\rho}=-\alpha\,\dd\theta+\beta\,\dd S ,
$$

where $\alpha$ is the thermal expansion coefficient and $\beta$ the haline contraction coefficient. Along a line of constant density $\dd\rho=0$, so its slope is

$$
\frac{\dd\theta}{\dd S}=\frac\beta\alpha .
$$

From the standard equation of state at $S=35$, $\beta/\alpha$ is about $2.9\unit{K}$ per unit of salinity at $20\unit{^\circ C}$, $4.6$ at $10\unit{^\circ C}$ and $15$ at $0\unit{^\circ C}$. The lines are therefore curved, and nearly vertical in cold water: near freezing, salt decides the density. Denser water lies to the lower right.

![Left: the diagram with lines of constant potential density. Boxes show the ranges quoted in the text for three water masses of the Atlantic; the bottom-water range has been converted to practical salinity. Right: the three source points chosen for the worked example, the mixing triangle and the sample. The dashed line shows the mixtures of the deep and bottom sources](../../../figures/oceanography/circulation/ts-diagram-atlantic-water-masses.svg)

## Three water masses of the Atlantic

**North Atlantic Deep Water** (NADW) has $\theta$ between $2.0$ and $3.5\unit{^\circ C}$, $S$ between $34.9$ and $35.0$, and lies between about $1500$ and $4000\unit{m}$. Warm salty water flows north, loses heat to the winter air and sinks, partly by convection in the Labrador Sea and partly as overflows across the ridge between Greenland, Iceland and Scotland. High salinity and high oxygen are its marks.

**Antarctic Bottom Water** (AABW) has temperatures from $-0.8$ to $2\unit{^\circ C}$ and $34.6$ to $35.0\unit{g/kg}$ of salt. It fills the basins open to the Southern Ocean below about $4000\unit{m}$. It forms on the Antarctic shelves, where wind keeps patches of sea free of ice. The water is cooled there, and freezing leaves its salt behind.

**Antarctic Intermediate Water** (AAIW) starts at $3$ to $7\unit{^\circ C}$ and only $34.2$ to $34.4$, freshened by rain, snow and meltwater. It appears in profiles as a *minimum* of salinity at $700$ to $1200\unit{m}$, still visible near $20^\circ$ north.

In a profile from the South Atlantic these three appear one below the other: a fresh layer, a salty one, then a cold one. On the diagram the curve goes left, then right, then down. Mixing rounds the corners, but the corners still point to the sources.

## Mixing makes straight lines

Mix masses $m_1$ and $m_2$ of two waters without exchange with the outside. Salt is conserved, so $(m_1+m_2)S=m_1S_1+m_2S_2$. Heat is conserved too and, if the specific heat is taken as constant, the same holds for $\theta$. With the fraction $x=m_1/(m_1+m_2)$,

$$
S=S_2+x(S_1-S_2),\qquad \theta=\theta_2+x(\theta_1-\theta_2).
$$

These are the equations of a straight line through the two source points. The mixture lies on the segment between them, at a distance from each source proportional to the share of the *other*. With three sources the mixtures fill a triangle, and the fractions follow from three linear equations:

$$
\sum_ix_i=1,\qquad \sum_ix_iS_i=S,\qquad \sum_ix_i\theta_i=\theta .
$$

Two properties can separate no more than three sources. A fourth needs another tracer.

A straight line and a curved density contour have a consequence, called **cabbeling**. Take two waters of equal $\sigma_0=27.00$: one at $0\unit{^\circ C}$ with $S=33.63$, the other at $10\unit{^\circ C}$ with $S=35.06$. Their equal mixture, at $5\unit{^\circ C}$ and $34.35$, has $\sigma_0=27.16$. It is denser than both and tends to sink.

## Worked example: unmixing a sample

We choose representative source points inside or at the edge of the ranges above: AAIW $(4.0\unit{^\circ C};\,34.30)$, NADW $(3.0;\,34.95)$, AABW $(-0.5;\,34.65)$. A sample has $\theta=2.15\unit{^\circ C}$ and $S=34.73$. Let the fractions be $x_\text{I}$, $x_\text{N}$ and $x_\text{B}=1-x_\text{I}-x_\text{N}$. Salinity relative to $34.65$, and temperature relative to $-0.5\unit{^\circ C}$, give

$$
-0.35\,x_\text{I}+0.30\,x_\text{N}=0.08,\qquad 4.5\,x_\text{I}+3.5\,x_\text{N}=2.65 .
$$

The first yields $x_\text{N}=(0.08+0.35x_\text{I})/0.30$. Inserted in the second, $8.583\,x_\text{I}=1.717$, so $x_\text{I}=0.20$, $x_\text{N}=0.50$ and $x_\text{B}=0.30$.

**Check:** $0.2\times34.30+0.5\times34.95+0.3\times34.65=34.73$, and $0.2\times4.0+0.5\times3.0-0.3\times0.5=2.15$.

**Sensitivity.** Raising $S$ by only $0.01$ changes the fractions to $0.19$, $0.52$ and $0.30$. This is why salinity must be [measured](../seawater/measuring-salinity.md) to a few thousandths. The larger uncertainty lies in the choice of the source values, which vary from year to year.

## A trap: which is denser?

With the points above, the equation of state gives $\sigma_0=27.845$ for NADW and $27.848$ for AABW: practically the same. Other choices within the ranges even make NADW the denser one. Yet AABW lies underneath. The explanation is that cold water is more compressible. With a reference pressure of $2000\unit{dbar}$, close to the pressure at a depth of $2000\unit{m}$, the values are $36.99$ and $37.20$, and at $4000\unit{dbar}$ $45.73$ and $46.12$. Deep waters must be compared at a deep reference pressure, or by a density variable built for the purpose, such as neutral density.

## Common mistakes and where it leads

- **Plotting the measured temperature** instead of $\theta$. At great depth the difference is large enough to shift the points.
- **Reading a point as a proof of origin.** Different mixtures can give the same $\theta$ and $S$. Oxygen, nutrients and other tracers resolve the doubt.
- **Taking the labels as fixed.** The source waters change with winters and climate, and mixing with neighbours blurs the names.
- **Applying the method near the surface.** There, exchange with the air changes $\theta$ and $S$ all the time.

The profiles come from [hydrographic surveys](../observing-and-climate/ctd-and-hydrographic-surveys.md) and floats. How the dense waters are made is the subject of [deep-water formation](deep-water-formation.md), and their journey belongs to the [thermohaline circulation](thermohaline-circulation.md).
