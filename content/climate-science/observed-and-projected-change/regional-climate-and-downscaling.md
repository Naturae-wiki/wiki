---
id: climate-science/observed-and-projected-change/regional-climate-and-downscaling
title: "Regional climate change and downscaling"
summary: "Why regional change differs from the global mean, dynamical and statistical downscaling, and regional climate models."
prerequisites: [climate-science/observed-and-projected-change/climate-projections]
tags: [climate, downscaling, regional-climate, arctic-amplification]
aliases: [cambiamento climatico regionale, downscaling, modelli climatici regionali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Downscaling"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Downscaling"
    license: "CC-BY-SA-4.0"
    note: "Grid of 150-200 km of global models, dynamical and statistical methods, families of statistical methods, CORDEX since 2009 with 14 domains."
  - title: "Polar amplification"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Polar_amplification"
    license: "CC-BY-SA-4.0"
    note: "Arctic warming of 3.1 C against 1 C globally in 1971-2019, dependence on the definition, mechanisms."
---
Nobody lives in the global mean. A warming of two degrees for the planet can mean three in the interior of a continent, four or more in the Arctic and about one and a half over much of the ocean, and rainfall may increase in one country and decrease in the next. Global climate models describe these large patterns, but their grid is too coarse for a valley, a coast or a city. **Downscaling** is the set of methods that add the missing detail. It adds detail, not certainty: errors in the global model pass through to the local result.

## Why regions differ from the mean

**Land and sea.** Between 1850-1900 and 2011-2020 the surface warmed by $1.59\unit{K}$ over land and $0.88\unit{K}$ over the ocean, with a global mean of $1.09\unit{K}$ ([IPCC, 2021](https://www.ipcc.ch/report/ar6/wg1/chapter/summary-for-policymakers/), A.1.2). The heat capacity of the ocean is part of the reason, but the contrast persists in models that have reached equilibrium. A simple argument shows why.

In the tropics and subtropics, the winds keep the temperature aloft nearly uniform over land and sea, and convection ties the surface air to the air aloft. The energy per unit mass of surface air, $c_pT+Lq$, must then change by about the same amount on both sides ($c_p$ is the specific heat at constant pressure, $q$ the specific humidity, $L$ the latent heat of vaporization):

$$
c_p\,\delta T_L+L\,\delta q_L=c_p\,\delta T_O+L\,\delta q_O .
$$

Over the ocean relative humidity stays nearly constant, so $\delta q_O=\alpha q_O\,\delta T_O$, with $\alpha\approx0.063\unit{K^{-1}}$ at $293\unit{K}$. Land receives its vapour mainly from the sea. Assume that it keeps a fixed fraction $\varepsilon$ of the oceanic value, $\delta q_L=\varepsilon\,\delta q_O$. Solving for the ratio,

$$
\frac{\delta T_L}{\delta T_O}=1+\frac{L}{c_p}\,\alpha\,q_O\,(1-\varepsilon).
$$

With $L/c_p=2490\unit{K}$, $q_O=0.0115$ and $\varepsilon=0.7$ the ratio is $1.5$; with $\varepsilon=0.6$ it is $1.7$. The IPCC projects a likely ratio of $1.4$ to $1.7$. The observed values above give $1.59/0.88=1.8$, somewhat more. The slow warming of the ocean, internal variability and regional aerosols can all affect a ratio observed over a limited period. Drier land warms more because less of the added energy goes into evaporation.

**The Arctic.** From 1971 to 2019 the region north of $60^\circ$ warmed by about $3.1\unit{K}$ while the globe warmed by about $1\unit{K}$. The exact factor, between two and four in the literature, depends on the period and on how the Arctic is defined. The [ice-albedo feedback](../feedbacks-and-sensitivity/ice-albedo-feedback.md) and the [lapse-rate feedback](../feedbacks-and-sensitivity/lapse-rate-feedback.md) both contribute, together with heat carried from lower latitudes.

**Circulation, relief and local forcing.** A small shift of a storm track or a monsoon changes rainfall by more than any thermodynamic effect. Mountains, coasts, irrigation, cities and regional aerosols add their own signature.

## Pattern scaling

A useful first estimate treats the local change as proportional to the global one:

$$
\Delta X(\text{place},t)\approx\beta(\text{place})\,\Delta T_g(t),
$$

where $\beta$ is obtained by regression on model output. For the average land surface the observed values give $\beta=1.59/1.09=1.5$. A scenario that brings global warming to $2.7\unit{K}$ would then warm land by about $4\unit{K}$. The approximation works well for mean temperature. It is weaker for rainfall, for aerosol forcing, which has a different pattern, and after emissions stop, when the ocean pattern keeps evolving.

## Dynamical downscaling

A **regional climate model** solves the same equations as a global one on a finer grid over a limited area. At the lateral boundaries it receives wind, temperature, humidity and pressure from the global model every few hours, and at the bottom the sea surface temperature. This *nesting* is usually one-way: the region does not act back on the globe.

**What it costs.** Global climate models commonly use cells of $100$ to $200\unit{km}$. Reducing the spacing by a factor $r$ requires $r^2$ times as many columns and, because of the stability condition explained under [climate models](../../geophysics/climate-and-energy/climate-models.md), about $r$ times as many steps. From $150$ to $12\unit{km}$, $r=12.5$ and the work grows by $r^3\approx2000$ if the whole globe is refined. A domain of $5000\times5000\unit{km}$ covers $4.9\,\%$ of the Earth's surface, so the regional run costs about $2000\times0.049\approx100$ times the global run instead of $2000$. This assumes equal numbers of levels and equal physics.

**What it gains.** The Sixth Report assesses, with very high confidence, that regional models add value for many phenomena over complex terrain. Sea breezes and mountain winds need cells of about $10\unit{km}$ or less. Models with cells of a few kilometres represent convective storms directly and improve hourly rainfall extremes. What a regional model cannot repair is a wrong storm track entering through its boundary.

International experiments use common domains so that several regional models driven by several global ones can be compared. A major one, CORDEX, began in 2009 and defined 14 domains.

![Idealised mountain range (schematic) seen on grids of 150 km and 12 km. (a) Height: the coarse cell flattens the peaks and fills the valleys. (b) Surface temperature computed from the height with a decrease of $6.5\unit{K}$ per kilometre from $15\,^\circ\mathrm{C}$ at sea level.](../../../figures/climate-science/observed-and-projected-change/grid-and-relief.svg)

## Statistical downscaling and bias adjustment

The second approach looks for a relation in observations between large-scale predictors, such as pressure or humidity, and a local variable, and applies it to the output of the global model. The main families are regression, classification of weather patterns, and stochastic weather generators. The methods are cheap. They need long local records, and they assume **stationarity**: that the relation found in the past also holds in a warmer climate.

A related step, **bias adjustment**, corrects the systematic errors of a model. In *quantile mapping*, a model value is replaced by the observed value of equal cumulative probability, $x'=F_\text{obs}^{-1}\big(F_\text{mod}(x)\big)$, with $F$ the cumulative distributions over a common past period. If both are Gaussian, equal probability means an equal number of standard deviations from the mean, and

$$
x'=\mu_\text{obs}+\frac{\sigma_\text{obs}}{\sigma_\text{mod}}\,(x-\mu_\text{mod}).
$$

**Worked example, with assumed values.** A station in a valley has a mean summer maximum of $27\,^\circ\mathrm{C}$ with a daily standard deviation of $4.5\unit{K}$. The model cell gives $24\,^\circ\mathrm{C}$ and $3.0\unit{K}$. In the future run the cell mean is $27\,^\circ\mathrm{C}$, a change of $+3\unit{K}$.

- *Delta method*: add the model change to the observation, $27+3=30\,^\circ\mathrm{C}$.
- *Quantile mapping*: $27+1.5\times(27-24)=31.5\,^\circ\mathrm{C}$, a change of $+4.5\unit{K}$.

The mapping has multiplied the warming by $1.5$, the ratio of the standard deviations. There is no physical reason for this: the ratio corrects day-to-day variability, not the response to greenhouse gases. Variants that remove the trend first and restore it afterwards return $30\,^\circ\mathrm{C}$. The check is general: compare the change before and after the adjustment, and justify any difference. Part of the initial bias may be simple geometry. If the cell has a mean height of $750\unit{m}$ and the station stands at $300\unit{m}$, a decrease of $6.5\unit{K}$ per kilometre explains $2.9$ of the $3\unit{K}$.

## Is the regional signal visible?

The smaller the region, the larger the [internal variability](../variability-and-natural-forcing/internal-climate-variability.md). Compare the means of two periods of $n$ years. With independent years of standard deviation $\sigma$, the noise of the difference is $\sigma\sqrt{2/n}$. Take a region where rain decreases by $4\,\%$ per kelvin and varies by $20\,\%$ from year to year. After $2\unit{K}$ the signal is $-8\,\%$ and, for $n=20$, the noise is $6.3\,\%$. The ratio is $1.3$, below the usual requirement of about $2$: chance alone could hide the change. A run of one model may even show the opposite sign. Large ensembles, in which a single model is started many times from slightly different states, separate the signal from this noise.

## Common mistakes

- **Taking a fine map as an accurate one.** A grid of $1\unit{km}$ obtained by interpolation contains no more climate information than its source.
- **Using one global model and one regional model.** The spread between driving models is often the main uncertainty.
- **Adjusting variables one by one** and then combining them: relations such as that between heat and humidity can be broken.
- **Expecting each decade to follow the trend.** A few cooler or wetter decades are compatible with long-term change.

Regional information of this kind feeds studies of [extreme events](extreme-events-in-a-warming-climate.md) and of the [water balance](../../hydrology/water-cycle/water-balance.md) of river basins.
