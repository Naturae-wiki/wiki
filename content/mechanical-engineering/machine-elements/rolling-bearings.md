---
id: mechanical-engineering/machine-elements/rolling-bearings
title: "Rolling bearings"
summary: "Ball and roller bearings, Hertz contact, load rating and the statistical life of a bearing."
prerequisites: [materials-engineering/mechanical-behaviour/fatigue-of-materials]
tags: [bearings, hertz-contact, fatigue, reliability, machine-elements]
aliases: ["cuscinetti volventi", "cuscinetti a sfere e a rulli", "contatto hertziano"]
references:
  - title: "Rolling-element bearing"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rolling-element_bearing"
    license: "CC-BY-SA-4.0"
    note: "Checked: basic life reached by 90% of bearings, median about five times that, exponents 3 (balls) and 3.33 (rollers), life as a statistical quantity, failure modes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

It is easier to move a heavy crate on rollers than to drag it. A rolling bearing uses the same idea around a shaft: balls or rollers sit between an inner ring, usually fixed to the shaft, and an outer ring, usually fixed to the housing. The rings turn relative to each other, and the parts between them mostly roll instead of sliding. The price is paid at the contacts. A ball touches its track over a tiny patch, so the pressure there is enormous, and every point of the track is squeezed again each time a ball passes. Even a clean, well-lubricated bearing can therefore fail by [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md), and its life can be predicted only as a probability. This page follows that chain: load on one ball, pressure in the contact, life of the whole bearing.

## Types and load sharing

A **ball** bearing touches its tracks, called raceways, at points that spread into small ellipses. A **roller** bearing touches them along lines. The larger contact lets rollers of similar size carry more radial load. Deep-groove ball bearings accept radial load and some axial load. Plain cylindrical roller bearings take mainly radial load, while tapered rollers and angular-contact balls are shaped to take both.

The load is not shared equally. Take $z$ balls, a radial load $F_r$ (in $\mathrm{N}$) and no internal clearance. If the inner ring moves by a small distance $\delta_0$ in the direction of the load, a ball at angle $\psi$ from the load line is compressed by $\delta_0\cos\psi$. Only the balls on the loaded side, $|\psi| < 90^\circ$, are compressed. The next section shows that force grows as the power $\tfrac32$ of the approach, so the ball force is $F_0\cos^{3/2}\psi$. Vertical equilibrium gives

$$
F_r = F_0\sum_{|\psi_i| < 90^\circ}\cos^{5/2}\psi_i \approx 0.229\,z\,F_0
\quad\Rightarrow\quad
F_0 \approx \frac{4.37\,F_r}{z} .
$$

The number $0.229$ is the average of $\cos^{5/2}\psi$ over the full circle, counting the unloaded half as zero. Clearance concentrates the load further, and $5F_r/z$ is a common design value.

![Left: a bearing with eight balls and no clearance, seen along its axis. The load is carried by three balls, and the lowest one takes 54% of it. Right: percentage of survivors against life, for a Weibull exponent of 10/9. The rating life is reached by 90% of single bearings, half of them reach 5.4 times that life, and a pair in series (dashed) does worse.](../../../figures/mechanical-engineering/machine-elements/bearing-load-and-life.svg)

## Pressure in the contact

Consider a ball of radius $R$ pressed by a force $F$ on a flat plate. Both are elastic, with Young's moduli $E_1, E_2$ and Poisson's ratios $\nu_1, \nu_2$. Before loading, the gap at distance $r$ from the axis is $r^2/2R$ for small $r$. When the far parts of the two bodies approach by $\delta$, the surfaces must move apart inside the contact circle, of radius $a$, by a total

$$
u(r) = \delta - \frac{r^2}{2R} .
$$

We need a pressure that produces this parabola. Elasticity theory supplies it: on a half-space, the pressure $p = p_0\sqrt{1 - r^2/a^2}$ gives inside the circle

$$
u(r) = \frac{\pi p_0}{4E^*a}\left(2a^2 - r^2\right), \qquad
\frac1{E^*} = \frac{1 - \nu_1^2}{E_1} + \frac{1 - \nu_2^2}{E_2} .
$$

The two expressions must agree for every $r$. The $r^2$ terms give $a = \pi p_0R/(2E^*)$, and the constant terms give $\delta = \pi ap_0/(2E^*) = a^2/R$. The total force is the integral of the pressure, $F = \int_0^a p\,2\pi r\,\dd r = \tfrac23\pi a^2p_0$. Eliminating $p_0$,

$$
a^3 = \frac{3FR}{4E^*}, \qquad p_0 = \frac{3F}{2\pi a^2}, \qquad F = \tfrac43E^*\sqrt R\,\delta^{3/2} .
$$

This is **Hertz contact**. The last form confirms the power $\tfrac32$ used above. Since $a \propto F^{1/3}$, the peak pressure grows only as $F^{1/3}$: the patch spreads as the load rises. For a line contact it grows as $F^{1/2}$.

The largest shear stress is not at the surface. For $\nu = 0.3$ it lies on the axis at a depth of about $0.48a$ and equals about $0.31p_0$. Fatigue cracks can therefore start *below* the surface, grow and free a flake of metal. This damage is called **spalling**.

## Rating and statistical life

Seemingly identical bearings run under identical conditions fail at very different times. The **basic rating life** $L_{10}$ is the life that 90% of a large group reach or exceed. It is measured in millions of revolutions. Tests show that it falls as a power of the load:

$$
L_{10} = \left(\frac CP\right)^p, \qquad p = 3 \text{ for balls}, \quad p = \tfrac{10}{3} \text{ for rollers} .
$$

Here $C$ (in $\mathrm{N}$) is the **basic dynamic load rating** given by the manufacturer, the load for which $L_{10}$ is one million revolutions. $P$ is the **equivalent load**. For a purely radial load $P = F_r$; with an axial load $F_a$ as well, catalogues give factors for $P = XF_r + YF_a$. At $n$ revolutions per minute the life in hours is $10^6L_{10}/(60n)$.

The cube looks mild, but it hides a steep law. Because $p_0 \propto P^{1/3}$, a life proportional to $P^{-3}$ is proportional to $p_0^{-9}$. Doubling the load raises the peak pressure by only 26%, yet divides the life by 8.

The scatter is commonly described by a **Weibull distribution**. The fraction $S$ of bearings still working after a life $L$ is

$$
S(L) = \exp\left[-\ln\left(\frac1{0.9}\right)\left(\frac{L}{L_{10}}\right)^\beta\right] ,
$$

with $\beta$ about $10/9$ as a usual value for ball bearings. The constant is chosen so that $S = 0.9$ at $L = L_{10}$. Setting $S = 0.5$ gives the median life, $(\ln 2/0.1054)^{1/\beta}L_{10} = 5.4L_{10}$.

A machine with several bearings fails when the first one fails. If failures are independent, the survival probabilities multiply, so the exponents add:

$$
\frac{1}{L_\text{sys}^\beta} = \sum_i\frac{1}{L_i^\beta} .
$$

## Worked example

A small deep-groove bearing has $C = 14\unit{kN}$ and eight balls of radius $4.0\unit{mm}$. It carries a radial load of $2.0\unit{kN}$ at $1500$ revolutions per minute.

**Life.** $L_{10} = (14/2.0)^3 = 343$ million revolutions, which is $343\times10^6/(60\cdot1500) = 3810\unit{h}$. If the load is really $2.5\unit{kN}$, the life drops to $1950\unit{h}$, about half. To reach $20\,000\unit{h}$ at $2.0\unit{kN}$ one needs $C = 2.0\cdot(20\,000\cdot90\,000/10^6)^{1/3} = 24.3\unit{kN}$, so a larger bearing.

**Two such bearings on one shaft**, each with this load: at $3810\unit{h}$ both survive with probability $0.9^2 = 0.81$. The rating life of the pair is $2^{-0.9}\cdot3810 = 2040\unit{h}$.

**Ball load.** With one ball on the load line, two more at $45^\circ$ and the two at $90^\circ$ unloaded, the sum is $1 + 2\cos^{5/2}45^\circ = 1.84$. So $F_0 = 2000/1.84 = 1086\unit{N}$, close to the $1093\unit{N}$ of the average formula.

**Why the raceway is a groove.** Suppose this ball pressed on a *flat* steel surface. With $E = 206\unit{GPa}$ and $\nu = 0.3$ for both, $E^* = 113\unit{GPa}$. Then $a = 0.31\unit{mm}$, $\delta = 23\unit{\mu m}$ and $p_0 = 5.5\unit{GPa}$. That is more than a hardened raceway could endure for long. A real raceway is a groove only slightly wider than the ball. It wraps round the ball, stretches the patch into a long ellipse and lowers the pressure for the same force.

**Checks.** $FR/E^*$ has units $\mathrm{N\,m/(N/m^2)} = \mathrm{m^3}$, a length cubed. When $E^* \to \infty$ the patch shrinks to a point and $p_0 \to \infty$, as expected for rigid bodies.

## Common mistakes and limits

- **Reading $L_{10}$ as the life of my bearing.** It is a statement about a population: one in ten is expected to fail earlier, and most last much longer.
- **Treating $C$ as a safe load.** At $P = C$ the rating life is one million revolutions, only $11\unit{h}$ at $1500$ revolutions per minute. The *static* rating $C_0$ is a different number and limits permanent dents at rest.
- **Oversizing without thought.** A very lightly loaded bearing can skid instead of rolling.
- **Expecting fatigue to be the usual end in every machine.** Dirt, corrosion, bad mounting and poor lubrication can destroy a bearing long before $L_{10}$. Modern standards add factors for lubrication and contamination.
- **Trusting the Weibull tail.** For very high reliability the simple two-parameter curve is pessimistic, and standards tabulate other factors.
- **Using Hertz outside its conditions.** It needs elastic bodies, smooth surfaces, no friction, and a patch much smaller than the radii.

## Connections

A thin oil film, squeezed to very high pressure, normally separates balls and raceways. It is a relative of [hydrodynamic lubrication](hydrodynamic-lubrication.md), in which the solids also deform. Hertz contact governs the flanks of [gears](gears-and-gear-trains.md) as well, where similar pitting occurs. The bearing loads come from the equilibrium of the shaft, part of [shaft design](shaft-design.md), and the rings are mounted with chosen [fits](tolerances-and-fits.md). The rule for bearings in series is an example of [reliability engineering](../manufacturing-and-reliability/reliability-engineering.md).
