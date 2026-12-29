---
id: hydrology/groundwater/well-hydraulics
title: "Well hydraulics and pumping tests"
summary: "Drawdown around pumping wells, the Thiem and Theis solutions, cones of depression and analysis of pumping tests."
prerequisites: [hydrology/groundwater/groundwater-flow-equation]
tags: [groundwater, wells, pumping-tests]
aliases: [Idraulica dei pozzi, Prove di pompaggio, Cono di depressione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Aquifer test"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Aquifer_test"
    license: "CC-BY-SA-4.0"
    note: "Theis and Thiem formulas, series of the well function, Theis 1935, duration of tests, alternative models, effect of a 2% change in pumping rate."
  - title: "Aquifer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Aquifer"
    license: "CC-BY-SA-4.0"
    note: "Typical storativity of confined aquifers, well below 0.01 and down to about 0.00001."
---

When a pump draws water from a well, the water level in the well falls, and water starts to flow towards it from the surrounding rock. The flow converges: the same discharge crosses smaller and smaller cylinders as it approaches the well, so it needs a steeper and steeper slope of the head. The lowered surface of the head therefore has the shape of a funnel, the **cone of depression**. Its shape depends on two properties of the aquifer, how easily it transmits water and how much it releases from storage. We can thus read the problem in two directions: predict the cone from the properties, or measure the cone and find the properties. The second use is the *pumping test*.

## Quantities and assumptions

The **drawdown** is $s(r,t)=h_0-h(r,t)$, in metres: the head $h_0$ before pumping minus the head $h$ at distance $r$ from the well and time $t$ after the start. It is positive when the level falls. The aquifer is described by its **transmissivity** $T=Kb$ (hydraulic conductivity times thickness, in $\mathrm{m^2/s}$ or $\mathrm{m^2/d}$) and its **storativity** $S$, the dimensionless volume of water released per unit area for a unit fall in head. The discharge of the well is $Q$.

The classical solutions assume that:

- the aquifer is confined, horizontal, homogeneous, isotropic and of constant thickness;
- the well crosses the whole thickness, so that the flow is horizontal and radial, and its own radius and stored volume are negligible;
- $Q$ is constant, and the head was uniform before the test;
- no water enters through the confining layers.

With these assumptions the [groundwater flow equation](groundwater-flow-equation.md) in radial coordinates becomes

$$
\frac{\partial^2 s}{\partial r^2}+\frac1r\frac{\partial s}{\partial r}=\frac{S}{T}\frac{\partial s}{\partial t}.
$$

## Steady flow: the Thiem solution

Suppose that the head is held at $h_0$ on a circle of radius $R$ around the well, as on a circular island in a lake, and that the flow has become steady. Then every cylinder of radius $r$ carries the same discharge. By Darcy's law, through the area $2\pi r b$,

$$
Q=2\pi r b\,K\frac{\dd h}{\dd r}=-2\pi r T\frac{\dd s}{\dd r}.
$$

We separate the variables and integrate from $r$ to $R$, where $s=0$:

$$
\int_{s}^{0}\dd s'=-\frac{Q}{2\pi T}\int_r^R\frac{\dd r'}{r'}
\quad\Longrightarrow\quad
s(r)=\frac{Q}{2\pi T}\ln\frac{R}{r}.
$$

This is the **Thiem equation**. With two observation wells at $r_1<r_2$, the unknown $R$ disappears: $s_1-s_2=\dfrac{Q}{2\pi T}\ln\dfrac{r_2}{r_1}$ gives $T$ directly. A steady state cannot give $S$, because nothing is being released from storage.

The logarithm has practical consequences. Drawdown is proportional to $Q$, but doubling the radius of the well changes the drawdown little.

## Transient flow: the Theis solution

In an aquifer without a nearby source of water, the cone keeps growing. Charles V. Theis published the solution for this case in 1935, borrowing it from the theory of heat conduction: the equation is the same as the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md), and the well is a line that absorbs heat at a constant rate.

The aquifer is infinite and the well has no radius, so the data contain no length. The drawdown can then depend on $r$ and $t$ through one dimensionless combination,

$$
u=\frac{r^2S}{4Tt}.
$$

Put $s=s(u)$. Since $\partial u/\partial r=2u/r$ and $\partial u/\partial t=-u/t$, we have

$$
\frac{\partial s}{\partial r}=\frac{2u}{r}s',\qquad
\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial s}{\partial r}\right)=\frac{4u}{r^2}\,(u s')',\qquad
\frac{S}{T}\frac{\partial s}{\partial t}=-\frac{S}{T}\frac{u}{t}s'=-\frac{4u}{r^2}\,u s'.
$$

The flow equation reduces to $(us')'=-us'$, so $us'=-A\,e^{-u}$ with $A$ constant. The discharge near the well fixes $A$: as $r\to0$, $Q=-2\pi rT\,\partial s/\partial r=-4\pi T\,us'\to4\pi TA$. Hence $A=Q/4\pi T$. Integrating from $u$ to infinity, where the drawdown is zero,

$$
s(r,t)=\frac{Q}{4\pi T}\,W(u),\qquad W(u)=\int_u^\infty\frac{e^{-x}}{x}\,\dd x .
$$

This is the **Theis equation**. The function $W$ is the exponential integral, which hydrologists call the *well function*; its series is $W(u)=-0.5772-\ln u+u-u^2/4+\dots$

**Check with the water balance.** The volume released from storage must equal the volume pumped. From $r\,\dd r=(2Tt/S)\,\dd u$ and $\int_0^\infty W\,\dd u=1$,

$$
\int_0^\infty S\,s\,2\pi r\,\dd r=S\cdot2\pi\cdot\frac{Q}{4\pi T}\cdot\frac{2Tt}{S}=Qt .
$$

## The straight line of a pumping test

For small $u$, that is close to the well or late in the test, the first two terms of the series are enough. Since $-0.5772-\ln u=\ln(e^{-0.5772}/u)$ and $4e^{-0.5772}=2.25$, passing to decimal logarithms gives

$$
s\approx\frac{2.303\,Q}{4\pi T}\log_{10}\frac{2.25\,Tt}{r^2S}.
$$

This is the *Cooper-Jacob approximation*. The error is about $2\%$ at $u=0.05$ and $0.2\%$ at $u=0.01$. On a plot of $s$ against $\log t$, the late points lie on a straight line. Its rise over a factor of ten in time, $\Delta s$, gives the transmissivity, and the time $t_0$ at which the extended line meets $s=0$ gives the storativity:

$$
T=\frac{2.303\,Q}{4\pi\,\Delta s},\qquad S=\frac{2.25\,T\,t_0}{r^2}.
$$

![Drawdown computed with the Theis equation for the example on this page (points) and the Cooper-Jacob straight line. Early points leave the line because $u$ is not small.](../../../figures/hydrology/groundwater/theis-drawdown.svg)

**Example.** A well pumps $Q=1500\ \mathrm{m^3/d}$ (about $17\ \mathrm{L/s}$) from a confined aquifer with $T=400\ \mathrm{m^2/d}$ and $S=2\times10^{-4}$. At $r=50\ \mathrm{m}$ after one day,

$$
u=\frac{50^2\times2\times10^{-4}}{4\times400\times1}=3.1\times10^{-4},\qquad
W=-0.577-\ln u=7.49,
$$

$$
s=\frac{1500}{4\pi\times400}\times7.49=0.298\times7.49=2.24\ \mathrm{m}.
$$

Now read the same data backwards. The line rises by $\Delta s=2.303\times0.298=0.687\ \mathrm{m}$ per decade, and it meets zero at $t_0=5.6\times10^{-4}\ \mathrm{d}$, about $48\ \mathrm{s}$. The formulas return $T=400\ \mathrm{m^2/d}$ and $S=2.0\times10^{-4}$, as they should. This storativity is in the range of confined aquifers, where values are far below $0.01$ and can be as low as $10^{-5}$.

The approximate formula also gives a size for the cone: $s$ vanishes at $r=\sqrt{2.25\,Tt/S}$, which here is $2.1\ \mathrm{km}$ after one day. With the same $T$ but $S=0.2$, typical of an unconfined sand, it would be only $67\ \mathrm{m}$. Cones in confined aquifers spread fast because each square metre yields very little water. The radius grows as $\sqrt t$ and does not depend on $Q$: pumping harder makes the cone deeper, not wider, in this model.

## Running a test, and what can mislead

In a typical test one well is pumped at a steady rate for at least a day, while the levels are recorded in the well and in one or more observation wells. A *slug test* is a faster alternative: the level in a single well is changed suddenly and its return is observed. It samples just the rock around that well.

- **Unsteady pumping.** The slope is a small quantity. In the example, a $2\%$ increase of $Q$ adds $0.045\ \mathrm{m}$ of drawdown, as much as about $16\%$ more pumping time. An unrecorded change can be mistaken for a property of the aquifer.
- **The level in the pumped well.** It also includes the losses of head through the screen and the gravel around it. Use it for the performance of the well; use observation wells for $S$.
- **Boundaries.** The flow equation is linear in $s$, so the drawdowns of several wells add. An impermeable boundary acts like an equal image well, and doubles the late slope; a river in good contact acts like an image well that injects, and the drawdown levels off.
- **Different aquifers.** Leaky confining layers, wells that cross part of the thickness, fractured rock and unconfined aquifers with delayed drainage need other solutions. A good fit to the Theis curve does not prove that its assumptions hold.

In an unconfined aquifer the formulas remain a fair approximation if the drawdown is small compared with the saturated thickness, with the specific yield as $S$ at late times (see [porosity and storage](porosity-and-storage-in-aquifers.md)).

These solutions are the starting point for estimating how wells take water from streams ([groundwater and surface water interaction](groundwater-surface-water-interaction.md)), draw salt water inland ([saltwater intrusion](saltwater-intrusion.md)) and cause the ground to sink ([land subsidence](land-subsidence-from-groundwater.md)).
