---
id: geophysics/climate-and-energy/climate-models
title: "Climate models"
summary: "Numerical models coupling atmosphere, ocean and land to simulate and project climate."
prerequisites: [geophysics/climate-and-energy/earths-radiative-balance]
tags: [climate, numerical-models, general-circulation, climate-sensitivity, ocean-heat-uptake]
aliases: [modelli climatici, modelli di circolazione generale]
references:
  - title: "Climate model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_model"
    license: "CC-BY-SA-4.0"
    note: "Hierarchy from energy-balance to general circulation models, Arrhenius 1896, Phillips 1956, Manabe and Bryan, Manabe and Wetherald 1975 (the article gives 2 C; Manabe and Stouffer 1980 cite 3 C)."
  - title: "General circulation model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/General_circulation_model"
    license: "CC-BY-SA-4.0"
    note: "Cells of 100 to 200 km in climate runs, HadCM3 grid 96 x 73 with 19 levels, parameterized convection, flux corrections, runs with 1 % CO2 increase per year."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
There is only one Earth, and its climate cannot be repeated with a different atmosphere to see what changes. A climate model is the substitute: a set of equations for the flows of energy, air and water, solved on a computer, on which experiments are possible. The laws are those of ordinary physics. The difficulty is that they act together on scales from a cloud droplet to an ocean basin, and no computer can follow them all.

The answer is a *hierarchy*. At the bottom are models of one or two equations that a person can solve and understand. At the top are three-dimensional simulations of winds, currents, clouds and ice. The simple ones say *why* the climate responds as it does. The large ones say how much, and where. This page climbs the ladder in that order.

## Weather, climate and what is being computed

Weather is the state of the atmosphere at a given time. **Climate** is its statistics, such as means and ranges over decades. The atmosphere is chaotic, so a small error in today's state spoils any forecast of the weather after a couple of weeks. Climate does not need that forecast. It is set by the boundary conditions, such as sunlight, the composition of the air and the arrangement of the continents, as the average of many throws of a die is predictable although no single throw is.

A climate **projection** is therefore conditional: *if* carbon dioxide follows this path, the statistics will change in this way.

## The simplest model: one temperature

The page on [Earth's radiative balance](earths-radiative-balance.md) found the equilibrium in which absorbed and emitted energy are equal. To follow a change in time, let $T(t)$ be the departure of the mean surface temperature from that equilibrium, in kelvin. A forcing $F$, in $\mathrm{W/m^2}$, is an added gain of energy. As the surface warms, the planet loses more, and for a small $T$ the extra loss is proportional to it, $\lambda T$. The constant $\lambda$, in $\mathrm{W\,m^{-2}\,K^{-1}}$, is the **feedback parameter**. If $C$ is the heat capacity per unit area, in $\mathrm{J\,m^{-2}\,K^{-1}}$, conservation of energy reads

$$
C\frac{\dd T}{\dd t}=F-\lambda T .
$$

For a constant $F$ switched on at $t=0$, the solution is

$$
T(t)=\frac F\lambda\left(1-e^{-t/\tau}\right),\qquad\tau=\frac C\lambda .
$$

The final warming $F/\lambda$ does not depend on $C$; the heat capacity only sets the delay. For a doubling of carbon dioxide, $F\approx3.7\unit{W/m^2}$, and the final warming is called the **equilibrium climate sensitivity**.

If only the emission of a black body responded, $\lambda$ would be about $3.75\unit{W\,m^{-2}\,K^{-1}}$ and the warming $1.0\unit{K}$. Feedbacks change $\lambda$. Warmer air holds more water vapour, a greenhouse gas, and less ice reflects less sunlight. Both reduce the net loss, lower $\lambda$ and raise the warming. Clouds act in both directions, and are the main reason why different models give different sensitivities.

## Adding the deep ocean

The ocean stores most of the heat. Its upper layer, stirred by wind, follows the surface, while the deep water receives heat slowly. Let $T_d$ be the change of temperature of the deep layer, with heat capacity $C_d$, and let the exchange be $\gamma(T-T_d)$:

$$
C\frac{\dd T}{\dd t}=F-\lambda T-\gamma(T-T_d),\qquad
C_d\frac{\dd T_d}{\dd t}=\gamma(T-T_d).
$$

Because $C_d\gg C$, the response has two stages.

**Fast.** Over a few years $T_d\approx0$ and $C\,\dd T/\dd t=F-(\lambda+\gamma)T$. The surface approaches $F/(\lambda+\gamma)$ with time constant $C/(\lambda+\gamma)$.

**Slow.** Then the surface is nearly balanced, $T\approx(F+\gamma T_d)/(\lambda+\gamma)$. Inserting this in the second equation gives

$$
C_d\frac{\dd T_d}{\dd t}=\frac{\gamma}{\lambda+\gamma}\,(F-\lambda T_d),
$$

so the deep ocean approaches $F/\lambda$ with time constant $\tau_s=C_d(\lambda+\gamma)/(\lambda\gamma)$, and the surface follows.

**Example.** Use illustrative values close to the behaviour of large models: $\lambda=1.2$ and $\gamma=0.7\unit{W\,m^{-2}\,K^{-1}}$, an upper layer of $70\unit{m}$ and a deep one of effective depth $1100\unit{m}$, over the $71\,\%$ of the Earth covered by sea. With sea water of density $1025\unit{kg/m^3}$ and specific heat $3990\unit{J\,kg^{-1}\,K^{-1}}$,

$$
C=1025\times3990\times70\times0.71=2.0\times10^8\unit{J\,m^{-2}\,K^{-1}},\qquad C_d=3.2\times10^9\unit{J\,m^{-2}\,K^{-1}} .
$$

For an abrupt doubling, $F=3.71\unit{W/m^2}$:

- the first stage leads to $3.71/1.9=2.0\unit{K}$ with a time constant of $3.4$ years;
- the final value is $3.71/1.2=3.1\unit{K}$, approached with a time constant of about $230$ years.

Solving the two equations numerically gives $1.9\unit{K}$ after ten years and $2.3\unit{K}$ after a hundred. In a second standard experiment carbon dioxide grows by $1\,\%$ a year and doubles after $\ln2/\ln1.01=70$ years. The forcing, logarithmic in the concentration, then rises in a straight line. In this model the warming in year $70$ is $2.0\unit{K}$, only $64\,\%$ of the final value, and $1.3\unit{W/m^2}$ still flows into the sea. That heat is the reason why the temperature would continue to rise at constant concentration.

![(a) Warming after an abrupt doubling of carbon dioxide in the two-layer model of the text (solid) and in the one-temperature model with the same feedback (dashed). The deep ocean delays the last third of the warming by centuries. (b) A square patch of tracer carried to the right by a computed wind: the exact answer (thin), the scheme of the text with a time step within the stability limit (solid, smeared but sound) and with one 25 per cent beyond it (dashed), where errors grow at every step.](../../../figures/geophysics/climate-and-energy/two-layer-response-and-stability.svg)

## General circulation models

At the top of the ladder, a **general circulation model** divides the atmosphere and the ocean into cells and applies to each the conservation laws of fluid mechanics:

- momentum, on a rotating sphere, with the [Coriolis force](../../mechanics/kinematics/coriolis-force.md), pressure and friction;
- mass of air and of water vapour, and of salt in the ocean;
- energy, with radiation, condensation and exchange with the surface;
- an equation of state linking pressure, density and temperature.

Models of sea ice, soil and vegetation are coupled at the boundaries by exchanging heat, water and momentum. Norman Phillips built the first successful model of the atmospheric circulation in 1956, and Syukuro Manabe and Kirk Bryan later coupled an atmosphere to an ocean. In 1975 Manabe and Wetherald found a warming of about $3\unit{K}$ for doubled carbon dioxide in a three-dimensional model.

**From equations to numbers.** Derivatives become differences between cells. The simplest case is a quantity $q$ carried by a constant wind $u>0$, $\partial q/\partial t=-u\,\partial q/\partial x$. With cells of width $\Delta x$ and steps $\Delta t$, let $q_j^n$ be the value in cell $j$ at step $n$, and use the difference on the upwind side:

$$
q_j^{n+1}=q_j^n-\sigma\left(q_j^n-q_{j-1}^n\right),\qquad\sigma=\frac{u\,\Delta t}{\Delta x}.
$$

Any error can be written as a sum of waves $e^{ikj\Delta x}$. In one step such a wave is multiplied by $G=1-\sigma+\sigma e^{-ik\Delta x}$, and

$$
|G|^2=1-2\sigma(1-\sigma)(1-\cos k\Delta x).
$$

If $0\le\sigma\le1$, no wave grows. If $\sigma>1$, every wave grows at every step, the shortest ones fastest, until they swamp the solution. Hence the **stability condition** $\Delta t\le\Delta x/u$: nothing may cross more than one cell in a step.

**What resolution costs.** Climate runs commonly use cells of $100$ to $200\unit{km}$. The Earth's surface, $5.1\times10^{14}\unit{m^2}$, holds $51\,000$ columns of $100\times100\unit{km}$, or $2.6$ million cells with $50$ levels. If the fastest signals travel at $300\unit{m/s}$, the simple condition limits the step to $10^5/300\approx330\unit{s}$. Halving $\Delta x$ gives four times as many columns and twice as many steps, eight times the work even with the same levels.

## What the grid cannot see

A thunderstorm is a few kilometres wide and disappears inside a cell of $100\unit{km}$. Its effect does not disappear: it carries heat upwards and makes rain. Such processes are **parameterized**, that is, their average effect on the cell is estimated from the cell's mean temperature, humidity and wind. Convection, clouds, turbulence and small ocean eddies are treated in this way. The formulas rest on physics and observations but contain constants that are not known exactly, and these are adjusted within plausible limits so that the simulated planet is in balance.

This is why confidence comes from testing: against the present climate and its seasons, against the past century, and by comparing independent models in the same experiment. The spread between models measures part of the uncertainty. It does not measure errors that they all share.

## Checks

- **Dimensions.** $C/\lambda$ is $\mathrm{(J\,m^{-2}\,K^{-1})/(J\,s^{-1}\,m^{-2}\,K^{-1})=s}$.
- **Limit without exchange.** For $\gamma=0$ the two-layer model returns the first one, with $\tau=C/\lambda=5.4$ years.
- **Equilibrium.** At long times $T=T_d=F/\lambda$: the ocean delays the warming and does not reduce it.
- **Energy.** Adding the two equations gives $\dd(CT+C_dT_d)/\dd t=F-\lambda T$. All that the planet gains is stored.

## Common mistakes

- **"If they cannot predict next month's weather, they cannot say anything about 2100."** The first is a problem of initial conditions, the second of boundary conditions.
- **"Climate models are fits to past temperatures."** They solve conservation laws. Only the parameterized processes contain adjustable constants.
- **Confusing warming at a given year with equilibrium warming.** In the example they differ by a third.
- **Reading a single cell as a local forecast.** Features smaller than several cells are not resolved.
- **Taking a finer grid as automatically better.** It resolves more, but the parameterizations must be reconsidered at each scale.

## Connections

The page puts time, the ocean and motion into [Earth's radiative balance](earths-radiative-balance.md). *Atmospheric dynamics* and *ocean circulation* describe the flows that the large models compute, and *cloud physics* the process that is hardest to represent. The two-layer model has the same mathematics as two coupled reservoirs of heat or charge, a useful reminder that a simple model can explain what a complicated one calculates.
