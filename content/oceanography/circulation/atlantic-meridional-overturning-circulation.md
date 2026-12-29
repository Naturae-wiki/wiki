---
id: oceanography/circulation/atlantic-meridional-overturning-circulation
title: "Atlantic meridional overturning circulation"
summary: "The overturning cell of the Atlantic, its heat transport, measurement by mooring arrays and its possible weakening."
prerequisites: [oceanography/circulation/thermohaline-circulation]
tags: [amoc, heat-transport, rapid-array, geostrophic-transport, climate-change]
aliases: [capovolgimento meridionale della circolazione atlantica, circolazione meridionale atlantica, AMOC]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Atlantic meridional overturning circulation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Atlantic_meridional_overturning_circulation"
    license: "CC-BY-SA-4.0"
    note: "Structure, observations and reconstructions and their disagreement, IPCC AR6 statements, model projections, 2025 study of 34 models."
  - title: "Twenty Years of data from the RAPID-MOCHA-WBTS array: Long-Term Changes in the Atlantic Meridional Overturning Circulation, Heat and Freshwater Transports"
    author: "T. Petit, S. Elipot, D. A. Smeed, W. E. Johns, R. H. Smith, D. L. Volkov, B. A. King, E. L. McDonagh, D. Rayner, J. Collins, A. Ward, B. I. Moat"
    url: "https://essd.copernicus.org/preprints/essd-2026-922/"
    license: "CC-BY-4.0"
    note: "Preprint under review, 2026. Means, standard deviations and trends April 2004 - November 2024 of overturning, its components and heat transport; method of the array."
  - title: "Rapid Climate Change-Meridional Overturning Circulation and Heatflux Array"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rapid_Climate_Change-Meridional_Overturning_Circulation_and_Heatflux_Array"
    license: "CC-BY-SA-4.0"
    note: "Design of the array, first-year range of 4.4 to 35.3 Sv, heat transport of 1.33 ± 0.14 PW for 2004-2007."
---

In the Atlantic, warm water travels north near the surface and cold water travels south in the deep. Seen from the side, the whole ocean turns over like an upright wheel. Almost no water is gained or lost in this exchange, but a great deal of heat is: every second the upper branch brings north far more than the lower branch takes back.

This wheel is the **Atlantic meridional overturning circulation**, or AMOC. It is the Atlantic part of the global [thermohaline circulation](thermohaline-circulation.md), and since April 2004 an array of instruments has monitored it continuously. Whether it is slowing down, and how far it could slow, are among the most discussed questions in oceanography. They need careful separation of what is observed, what is modelled and what is debated.

## Definition

Let $x$ point east, $y$ north and $z$ upwards from the surface, and let $v$ be the northward velocity. Add up $v$ across the basin, from the western coast $x_\text{W}$ to the eastern coast $x_\text{E}$, and from the surface down to depth $z$:

$$
\psi(y,z)=\int_z^0\!\int_{x_\text{W}}^{x_\text{E}}v\,\dd x\,\dd z' .
$$

This **overturning streamfunction** is a volume transport, measured in sverdrups ($1\unit{Sv}=10^6\unit{m^3/s}$). It grows with depth as long as the flow is northward and decreases where it is southward. The strength of the AMOC at a latitude is the maximum of $\psi$ over depth. At $26^\circ$ N this maximum lies on average at about $1000\unit{m}$: above it the net flow is north, below it south.

The definition says nothing about cause. The number includes flow driven by the wind as well as flow linked to the sinking of dense water in the north.

## Heat transport

The heat carried north through the section is

$$
Q=\rho c_p\int\!\!\int v\,\theta\;\dd x\,\dd z ,
$$

with $\theta$ the potential temperature, $\rho$ the density and $c_p$ the specific heat. In general this depends on the zero of the temperature scale. If the net volume transport vanishes, a constant added to $\theta$ changes nothing, and $Q$ is well defined.

Let $\Psi$ be the transport north in the upper branch, and the same amount south in the lower one. Call $\theta_\text{u}$ and $\theta_\text{d}$ the mean temperatures of the two branches, weighted by transport. If differences *within* each branch across the basin are neglected,

$$
Q=\rho c_p\,\Psi\,(\theta_\text{u}-\theta_\text{d}).
$$

**Example.** For April 2004 to November 2024 the array at $26^\circ$ N gives a mean $\Psi=17.1\unit{Sv}$ and $Q=1.22\times10^{15}\unit{W}$. With $\rho=1025\unit{kg/m^3}$ and $c_p=3990\unit{J/(kg\,K)}$ the effective temperature difference is

$$
\theta_\text{u}-\theta_\text{d}=\frac{1.22\times10^{15}}{1025\times3990\times17.1\times10^6}\unit{K}=17\unit{K}.
$$

*Check:* this is a sensible contrast between warm subtropical surface water, above $20\unit{^\circ C}$, and deep water at $2$ to $4\unit{^\circ C}$, once the cooler lower part of the upper branch is included. In the first years of the record the overturning accounted for nearly $90\%$ of the heat transport, and the horizontal gyre for the rest.

The Atlantic is unusual in carrying heat northwards even in its southern half. The heat passes to the air farther north, where it helps to keep northern and western Europe milder than it would otherwise be. The winds and the store of summer heat in the upper ocean contribute to that mildness as well.

## Measuring it with moorings at the edges

One cannot fill an ocean more than $6000\unit{km}$ wide with current meters. The key idea is that one does not need to. In the interior the flow is [geostrophic](geostrophic-currents.md):

$$
fv=\frac1\rho\frac{\partial p}{\partial x},
$$

with $f$ the Coriolis parameter. Integrate from west to east at a fixed depth, treating $\rho$ as a constant $\rho_0$. Everything in between drops out:

$$
V(z)=\int_{x_\text{W}}^{x_\text{E}}v\,\dd x=\frac{p_\text{E}(z)-p_\text{W}(z)}{\rho_0f}.
$$

Differentiate in $z$ and use the hydrostatic relation $\partial p/\partial z=-\rho g$:

$$
\frac{\dd V}{\dd z}=-\frac g{\rho_0f}\left(\rho_\text{E}-\rho_\text{W}\right).
$$

So the vertical structure of the transport follows from density profiles at the two *ends* of the section. Moorings near the Bahamas and near Africa, with others at the Mid-Atlantic Ridge, record temperature, salinity and pressure. One constant of integration is missing. It is fixed by requiring that the total flow through the section, all parts included, is zero.

The array, called RAPID, adds two parts to this mid-ocean flow. The current through the Florida Straits is obtained from the voltage that the moving salt water induces in a submarine cable; when the cable record broke off in November 2023, satellite altimetry and pressure gauges filled the gap. The [Ekman transport](ekman-transport.md) is computed from the winds.

![Mean transport of the three components at 26° N, and of their overturning, April 2004 to November 2024. Positive is northwards. Vertical lines show one standard deviation of the monthly values. Data: Petit and others, 2026 preprint](../../../figures/oceanography/circulation/amoc-components-26n.svg)

The northward $31.7\unit{Sv}$ of the Florida Current and $3.5\unit{Sv}$ of the Ekman layer are opposed by $17.9\unit{Sv}$ flowing south in the upper mid-ocean, mostly the return flow of the [gyre](ocean-gyres.md). The sum is $17.3\unit{Sv}$, close to the $17.1\unit{Sv}$ found from the streamfunction itself.

**How precise must the densities be?** Suppose the density at one edge is wrong by $\delta\rho$ over a layer of thickness $D=2000\unit{m}$. The relation above makes $V$ wrong by up to $g\,\delta\rho\,D/(\rho_0f)$, and the layer transport by $\tfrac12g\,\delta\rho\,D^2/(\rho_0f)$. With $f=6.5\times10^{-5}\unit{s^{-1}}$, an error of $1\unit{Sv}$ corresponds to $\delta\rho=0.0034\unit{kg/m^3}$, that is, a salinity error of $0.004\unit{g/kg}$. Calibration is a real limit of the method.

## Is it weakening?

**Observed.** The transport varies strongly. In the first year it ranged from $4$ to $35\unit{Sv}$. In both analyses described here the fitted trend is downward; its size and significance depend on the period and on the statistics.

A 2025 study by [McCarthy and others](https://doi.org/10.1029/2025GL115055) of April 2004 to January 2023 found $-1.0\unit{Sv}$ per decade, with a $90\%$ range from $-1.6$ to $-0.4$, and called it statistically significant. It treated the monthly values as independent, since their correlation fades within about a month. A 2026 preprint, not yet peer reviewed, extends the record to November 2024 and finds $-0.7\unit{Sv}$ per decade. Its authors explain such differences mainly by the length of the record: the last nine months alone weaken the trend by about $0.2\unit{Sv}$ per decade. We can estimate the uncertainty of this second value. For $n=248$ independent monthly values with standard deviation $\sigma=3.15\unit{Sv}$ over $T=2.07$ decades, the standard error of a slope is

$$
\frac{\sigma\sqrt{12}}{T\sqrt n}=0.33\unit{Sv}\text{ per decade},
$$

or about $\pm0.7$ at the $95\%$ level; the authors give $\pm0.6$, so the trend is significant if the months are independent. Allowing for the correlation between successive months they find $\pm0.9$, and it is no longer significant at the $95\%$ level. The heat transport shows no significant trend in either case.

The direct record thus points to a decline, but it is short. "Not significant" does not mean "no change", and a significant trend would not by itself tell a response to warming from a natural swing lasting decades. The 2025 study estimates that at the present rate the signal would stand clearly above the noise (twice its size) only in the 2040s.

**Reconstructed.** Before 2004 there are only indirect indicators, such as surface temperatures and sediments. Several reconstructions find a weakening of about $15$-$20\%$ since the nineteenth or mid-twentieth century. Others find no change beyond natural variability. The disagreement is not resolved.

**Projected.** Warming and fresh meltwater both make the northern surface water lighter and hinder sinking. The IPCC synthesis report judged that the AMOC will *very likely* weaken during the twenty-first century in all scenarios considered (*high confidence*), and that an abrupt collapse is not expected before 2100 (*medium confidence*). The amount differs widely among models. One study of 2016 gave $18\%$ (range $3$-$34\%$) by 2090-2100 for an intermediate pathway and $37\%$ ($15$-$65\%$) for a very high one.

**Debated.** A weaker circulation brings less salt north, which weakens it further. In simple models this feedback produces a threshold: see [abrupt climate change](../../climate-science/paleoclimate/abrupt-climate-change.md) and [climate tipping points](../../climate-science/observed-and-projected-change/climate-tipping-points.md). A statistical projection that puts a collapse around the middle of this century has met with scepticism from many scientists. A 2025 study of 34 climate models found the circulation resilient even to extreme forcing. Whether such models are too stable is itself an open question.

## Common mistakes

- **Saying that the Gulf Stream will stop.** It is driven mainly by the wind. A weaker AMOC would reduce it, not remove it.
- **Reading a few years as a trend.** The range within the first year of data was twenty times the change implied by the trend over two decades.
- **Confusing weakening with collapse.** The first is what climate models generally project; the second is a low-probability outcome in the assessments, with large consequences if it occurred.
