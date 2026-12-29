---
id: climate-science/feedbacks-and-sensitivity/energy-balance-models
title: "Energy balance models"
summary: "Zero-dimensional and latitudinal energy balance models, the Budyko-Sellers model, and two-layer models with a deep ocean."
prerequisites: [climate-science/feedbacks-and-sensitivity/climate-feedbacks]
tags: [climate, energy-balance, budyko, ice-line, bistability]
aliases: [modelli di bilancio energetico, modello di Budyko-Sellers]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Climate model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_model"
    license: "CC-BY-SA-4.0"
    note: "Zero-dimensional balance with albedo 0.3, 288 K and effective emissivity about 0.61; zonally averaged models, Budyko and Sellers 1969."
  - title: "Ice–albedo feedback"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ice%E2%80%93albedo_feedback"
    license: "CC-BY-SA-4.0"
    note: "Budyko and Sellers 1969 and the effect of ice cover in the first energy balance models; Snowball Earth."
  - title: "On the climate sensitivity and historical warming evolution in recent coupled model ensembles"
    author: "Clare Marie Flynn and Thorsten Mauritsen"
    url: "https://acp.copernicus.org/articles/20/7829/2020/acp-20-7829-2020.html"
    license: "CC-BY-4.0"
    note: "Balance N = F + lambda T, mean feedback -1.13 and -1.02, deep-ocean uptake coefficient 0.93 (0.54-1.32) and 0.98 (0.73-1.23) W/m2/K in CMIP5 and CMIP6."
---

An energy balance model describes the climate by temperature alone. It ignores winds, rain and currents, and keeps one law: a region warms when it gains more energy than it loses. What the motions do, such as carrying heat towards the poles or into the deep sea, is replaced by a simple formula. The result can be solved on paper or in a few lines of code.

Such models do not predict regional climate. They show which conclusions follow from the conservation of energy, how feedbacks combine, and how a planet can have more than one possible climate. This page builds three of them: a planet with one temperature, a planet with latitude and an ice edge, and a planet with a deep ocean.

## One temperature

Let $T$ be the mean surface temperature, $S$ the solar constant, $\alpha$ the planetary albedo and $C$ the heat capacity per unit area, in $\mathrm{J\,m^{-2}\,K^{-1}}$. Then

$$
C\frac{\dd T}{\dd t}=\frac S4(1-\alpha)-\epsilon\sigma T^4 .
$$

The factor $\epsilon$ is an *effective emissivity*, the ratio of the infrared that reaches space to that emitted by a black surface at $T$. It sums up the greenhouse effect. With $S=1361\unit{W/m^2}$, $\alpha=0.30$ and $T=288\unit{K}$, equilibrium requires $\epsilon=238.2/390.1\approx0.61$.

Near an equilibrium the emission can be replaced by a straight line, $A+BT$, with $T$ now in degrees Celsius. If $\epsilon$ were constant, the slope would be $4\epsilon\sigma T^3\approx3.3\unit{W\,m^{-2}\,K^{-1}}$. A warmer atmosphere contains more vapour, so $\epsilon$ falls and the real slope is smaller. A common choice is

$$
A=202\unit{W/m^2},\qquad B=1.9\unit{W\,m^{-2}\,K^{-1}},
$$

so that part of the [water vapour feedback](water-vapour-feedback.md) is already contained in $B$. In the notation of [climate feedbacks](climate-feedbacks.md), $B$ is $-\lambda$ for the processes included. A constant forcing $\Delta F$ then produces a warming $\Delta F/B$, reached with the time scale $C/B$.

## Adding latitude: Budyko's model

In 1969 Mikhail Budyko and William Sellers independently published models in which temperature depends on latitude, to study the effect of ice. Use $y=\sin\varphi$, with $\varphi$ the latitude: equal steps of $y$ are equal areas on the sphere, so a global mean is a plain integral, $\bar T=\int_0^1T\,\dd y$ for symmetric hemispheres.

In Budyko's form each latitude exchanges heat with the global mean:

$$
R\,\frac{\partial T}{\partial t}=Q\,s(y)\left[1-\alpha(y)\right]-(A+BT)-C_h\left(T-\bar T\right).
$$

Here $R$ is the heat capacity, $Q=S/4$, and $s(y)=1.241-0.723\,y^2$ distributes the annual sunlight over latitude; its integral from $0$ to $1$ is $1$. The last term is the transport: places warmer than the mean export heat. Its form is an assumption, and its integral over the globe is zero, as it must be. Sellers instead made the transport depend on the temperature gradient, like diffusion.

The albedo is $\alpha_w=0.32$ equatorward of the **ice line** $y=\eta$ and $\alpha_s=0.62$ poleward of it. The ice line sits where the annual mean temperature is $T_c=-10\unit{^\circ C}$.

**Solution.** In a steady state, integrate over $y$. The transport disappears and

$$
\bar T=\frac{Q\,(1-\bar\alpha)-A}{B},\qquad
\bar\alpha(\eta)=\alpha_s-(\alpha_s-\alpha_w)\,\Sigma(\eta),\qquad
\Sigma(\eta)=1.241\,\eta-0.241\,\eta^3 .
$$

$\Sigma$ is the fraction of sunlight falling on ice-free latitudes. With $\bar T$ known, each latitude follows:

$$
T(y)=\frac{Q\,s(y)\left[1-\alpha(y)\right]-A+C_h\bar T}{B+C_h}.
$$

At the ice line the albedo jumps, and the usual convention takes the average of the two values, $\alpha_0=0.47$. The condition $T(\eta)=T_c$ can then be solved for the sunlight that keeps the ice line at $\eta$:

$$
Q(\eta)=\frac{(B+C_h)T_c+A+\dfrac{C_hA}{B}}{s(\eta)(1-\alpha_0)+\dfrac{C_h}{B}\left[1-\bar\alpha(\eta)\right]} .
$$

## Worked example: three climates for one Sun

Use the parameters given by [Walsh and McGehee (2013)](https://www2.oberlin.edu/math/faculty/walsh/WalshMcGehee.pdf): $Q=343\unit{W/m^2}$ (an older, slightly high value of $S/4$), $A$ and $B$ as above, and $C_h=1.6\,B=3.04\unit{W\,m^{-2}\,K^{-1}}$. Solving $Q(\eta)=343$ numerically gives two ice lines:

- $\eta=0.949$, latitude $72^\circ$, with $\bar T=14.9\unit{^\circ C}$: a small polar cap, resembling the present climate;
- $\eta=0.246$, latitude $14^\circ$, with $\bar T=-21.4\unit{^\circ C}$.

There is also a third steady state without an ice line. A planet covered with ice has $\bar T=(343\times0.38-202)/1.9=-37.7\unit{^\circ C}$. Its equator is at $-31\unit{^\circ C}$, below $T_c$, so the ice does not melt. A planet without ice is a borderline case: its pole would be at $-6\unit{^\circ C}$ with the albedo $0.32$, too warm for ice, but at $-12\unit{^\circ C}$ with the averaged albedo $0.47$. The convention adopted here therefore lets ice form and excludes this state. The first two mean temperatures agree with those published in that paper.

**Which are stable?** Suppose the ice line moves slightly poleward of an equilibrium. If the temperature at its new position is below $T_c$, ice forms again and the line returns. More sunlight would be needed to hold the line there, so stability requires $\dd Q/\dd\eta>0$. The small cap satisfies this and the state at $14^\circ$ does not. The latter is the boundary between a climate that recovers and one that freezes.

![Position of the ice line for each value of the sunlight, relative to 343 W/m² (computed from the formula in the text). Solid: stable. Dashed: unstable. Dots: the steady states of the example, including the planet covered with ice. Reducing the sunlight by 5 per cent brings the stable branch to its end.](../../../figures/climate-science/feedbacks-and-sensitivity/ice-line-and-sunlight.svg)

The minimum of $Q(\eta)$ is $325.8\unit{W/m^2}$, at latitude $38^\circ$. If sunlight falls more than $5.0\,\%$ below $343$, no partial ice cover is possible and the ice reaches the equator. This is the [ice-albedo feedback](ice-albedo-feedback.md) becoming stronger than the radiative restoring effect. Restoring the original sunlight does not undo it, because the frozen planet reflects so much.

The figure of five per cent should not be applied to the real Earth. It changes with the transport coefficient and the ice albedo, and seasons, clouds and ocean currents are missing. That a threshold exists is the robust result. It is consistent with the geological evidence for [Snowball Earth](../../geology/earth-history/snowball-earth.md) episodes.

## Sensitivity of the model

With a fixed ice line, a forcing of $1\unit{W/m^2}$ warms the planet by $1/1.9=0.53\unit{K}$. When the ice line may move, solving again with $A$ changed by $\pm1$ gives $1.07\unit{K}$, twice as much. The effective slope is then $0.93$ instead of $1.9\unit{W\,m^{-2}\,K^{-1}}$, so the ice supplies an amplifying feedback of about $1\unit{W\,m^{-2}\,K^{-1}}$. The value assessed for the real climate, $0.35$, is much smaller: a model with a sharp jump of albedo and without seasons or clouds exaggerates the effect.

## Adding depth: the two-layer model

For changes over decades the heat capacity matters. Let $T$ and $T_d$ be the departures of the surface layer and of the deep ocean from equilibrium, and $\Delta F$ the forcing:

$$
C\,\frac{\dd T}{\dd t}=\Delta F-BT-\gamma(T-T_d),\qquad
C_d\,\frac{\dd T_d}{\dd t}=\gamma(T-T_d).
$$

Adding the equations gives the energy gained by the planet, $N=\Delta F-BT$, which can be compared with measured [ocean heat uptake](../carbon-ocean-and-cryosphere/ocean-heat-uptake.md). The page on [climate models](../../geophysics/climate-and-energy/climate-models.md) derives the two time scales and works through an example with $B=1.2$ and $\gamma=0.7\unit{W\,m^{-2}\,K^{-1}}$: a few years for the surface and more than two centuries for the deep sea.

While the deep ocean is still cold, $T_d\approx0$, and after the first years

$$
T\approx\frac{\Delta F}{B+\gamma},\qquad\text{against}\qquad T_\text{eq}=\frac{\Delta F}{B}.
$$

For $\Delta F=3.7\unit{W/m^2}$ these are $1.9\unit{K}$ and $3.1\unit{K}$. The deep ocean behaves at first like an additional restoring effect, which fades as it warms. The two parameters are found by fitting the simple model to large ones. In the CMIP5 and CMIP6 ensembles the mean feedback corresponds to $B=1.13$ and $1.02$, and the uptake coefficient (including a factor for the pattern of warming) averages $0.93$ and $0.98\unit{W\,m^{-2}\,K^{-1}}$, with uncertainty ranges of $0.54$ to $1.32$ and $0.73$ to $1.23$.

## Common mistakes

- **Mixing units of temperature.** In $\sigma T^4$ it is in kelvin; in $A+BT$ with $A=202$ it is in degrees Celsius.
- **Averaging over latitude without the area weight.** The variable $y=\sin\varphi$ includes it.
- **Counting a feedback twice.** If $B$ is fitted to observed emission, it already contains water vapour.
- **Reading $B$ as constant.** It can change with the climate state and with the pattern of warming.

The one-temperature and two-layer models are the usual language for [equilibrium climate sensitivity](equilibrium-climate-sensitivity.md) and [transient climate response](transient-climate-response.md).
