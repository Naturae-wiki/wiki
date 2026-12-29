---
id: oceanography/circulation/el-nino-and-la-nina
title: "El Nino and La Nina"
summary: "The El Nino-Southern Oscillation: coupled ocean-atmosphere feedbacks in the tropical Pacific, the Bjerknes feedback and recharge oscillator."
prerequisites: [oceanography/circulation/equatorial-currents-and-waves, oceanography/circulation/upwelling]
tags: [enso, el-nino, la-nina, bjerknes-feedback, recharge-oscillator]
aliases: [El Niño e La Niña, oscillazione meridionale di El Niño, ENSO]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "El Niño-Southern Oscillation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/El_Ni%C3%B1o%E2%80%93Southern_Oscillation"
    license: "CC-BY-SA-4.0"
    note: "Mean state, Bjerknes feedback, phases, 2-7 year recurrence, SOI, Niño 3.4 threshold and 2026 change of index, events, IPCC AR6 statements."
  - title: "Recharge oscillator"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Recharge_oscillator"
    license: "CC-BY-SA-4.0"
    note: "Four phases of the cycle, thermocline tilt relation, linear equations of the model for temperature and thermocline depth, its limits."
---

Every few years the cold water off Peru fails to appear. The sea stays warm, fish become scarce, rain falls on deserts, and on the other side of the Pacific the rains do not come. Peruvian sailors gave the name *El Niño*, the Christ Child, to a warm current that came around Christmas. Today the name means a warming of the whole central and eastern equatorial Pacific. The opposite state is *La Niña*.

Neither the ocean nor the atmosphere produces this alone. The winds shape the temperature of the sea, the temperature of the sea shapes the winds, and slow changes in the store of warm water turn one state into the other. The coupled phenomenon is called the **El Niño-Southern Oscillation**, or ENSO.

## The mean state is already coupled

In an average year the trade winds blow westwards along the equator. They hold a pile of warm water in the west, and draw up cold water in the east by [upwelling](upwelling.md). Observed averages show the result:

| | western Pacific | eastern Pacific |
|---|---|---|
| surface temperature | $28$-$30\unit{^\circ C}$ | about $20\unit{^\circ C}$ off South America |
| depth of the thermocline | about $140\unit{m}$ | about $30\unit{m}$ |
| sea level | higher by about $0.5\unit{m}$ | lower |

Air rises over the warm west, with cloud and heavy rain, and sinks over the cool east. At the surface it returns westwards and joins the trade winds. This east-west loop is the **Walker circulation**. So the winds keep the east cool, and the cool east keeps the winds blowing.

## The Bjerknes feedback

In 1969 Jacob Bjerknes saw that such a loop amplifies disturbances. Suppose the eastern Pacific becomes a little warmer.

1. The temperature contrast between west and east decreases.
2. The pressure contrast decreases too, and the trade winds weaken.
3. Weaker winds hold up a smaller tilt of the [thermocline](../seawater/thermocline-and-pycnocline.md), which deepens in the east, and they cause less upwelling.
4. The water that still rises in the east comes from above the deeper thermocline, so it is warmer. The initial warming grows.

This is a *positive* feedback. It works equally well with all signs reversed, and then leads to La Niña.

**How much does the thermocline move?** Treat the warm water as a layer of mean thickness $H$ whose density is lower by a fraction $g'/g$ than that of the resting water below. On the equator, in a steady state, the anomaly of wind stress $\tau$ (positive eastwards) balances the anomaly of the pressure gradient. With $h_\text{W}$ and $h_\text{E}$ the changes of thermocline depth in the west and east, a distance $L$ apart,

$$
\tau = \rho g'H\,\frac{h_\text{E}-h_\text{W}}{L}.
$$

Take $\tau=0.01\unit{N/m^2}$, a modest weakening of the trades, $g'=0.038\unit{m/s^2}$, $H=85\unit{m}$ and $L=1.3\times10^7\unit{m}$, the values of the page on [equatorial waves](equatorial-currents-and-waves.md). The difference $h_\text{E}-h_\text{W}$ is then $39\unit{m}$. In the east, where the thermocline normally lies at $30\unit{m}$, a deepening by half of that is a large change.

## The recharge oscillator

If the Bjerknes feedback were everything, the Pacific would stay in one extreme state. Something has to end an event. In the model proposed by Fei-Fei Jin in 1997 it is the amount of warm water stored along the equator.

Weaker trades near the equator change the curl of the wind stress on both sides of it, and the resulting [Sverdrup transport](sverdrup-balance.md) carries warm water *away* from the equator. During El Niño the equatorial band is slowly **discharged**: its thermocline becomes shallower as a whole. During La Niña it is **recharged**.

Let $T$ be the temperature anomaly of the eastern Pacific and $h$ the anomaly of the thermocline depth that measures the warm store. The assumptions are small, linear anomalies and a wind that follows $T$ at once. Three statements then suffice.

- The wind and tilt respond to $T$ and act back on it. Together with heat loss to the air this gives a net rate $RT$.
- With a deeper thermocline, upwelling brings warmer water: a term $F_1h$.
- A warm east discharges the store at a rate $-F_2T$, and the ocean forgets anomalies at a rate $\varepsilon$.

$$
\frac{\dd T}{\dd t}=RT+F_1h,\qquad \frac{\dd h}{\dd t}=-\varepsilon h-F_2T .
$$

Try $T,h\propto e^{\lambda t}$. The two equations are compatible if $(\lambda-R)(\lambda+\varepsilon)+F_1F_2=0$, that is

$$
\lambda=\frac{R-\varepsilon}2\pm i\omega,\qquad \omega=\sqrt{F_1F_2-\frac{(R+\varepsilon)^2}4}.
$$

If $F_1F_2$ is large enough the system **oscillates**. The sign of $R-\varepsilon$ decides whether the oscillation grows or decays. Without the store of warm water ($F_1=0$) there would be no cycle, just growth or decay of $T$.

## Worked example: the period

A study by [Weeks and Tziperman](https://arxiv.org/abs/2504.05513) uses, for a case with damping, $R=-1.08\unit{yr^{-1}}$, $\varepsilon=0.13\unit{yr^{-1}}$, $F_1=0.19\unit{K\,m^{-1}yr^{-1}}$ and $F_2=16.7\unit{m\,K^{-1}yr^{-1}}$. Then

$$
\omega=\sqrt{3.17-0.23}\unit{yr^{-1}}=1.72\unit{yr^{-1}},\qquad
\frac{2\pi}\omega=3.7\unit{yr}.
$$

*Check:* events recur at irregular intervals of two to seven years, so the value falls in the observed range. The amplitude decays at the rate $(R-\varepsilon)/2=-0.61\unit{yr^{-1}}$: after half a period it has dropped to $e^{-0.61\times1.83}=33\%$, with the opposite sign.

![Linear recharge oscillator with the parameters of the worked example, starting from a store of warm water 20 m deeper than normal. Left: temperature anomaly $T$ and thermocline anomaly $h$ against time; $h$ leads $T$. Right: the same motion in the plane of $h$ and $T$, turning clockwise from the recharged state at the start, through El Niño, to the discharged state and La Niña](../../../figures/oceanography/circulation/recharge-oscillator.svg)

The store runs ahead of the temperature. This lead is the reason why the heat content of the upper equatorial ocean helps to predict ENSO some seasons in advance.

**What keeps a damped cycle going?** Weather does. Bursts of westerly wind, lasting days to weeks, kick the system at random, and this also explains part of the irregularity. In the same study another set of parameters gives slow *growth*, limited by nonlinear terms, with nearly the same period. The authors conclude that the observed record does not settle which picture is right. ENSO as a self-sustained cycle and as a damped, noise-driven one are both defended.

## How it is observed

The **Southern Oscillation Index** compares the air pressure at Tahiti and at Darwin, in northern Australia. It is negative during El Niño, when pressure is low over the central Pacific and high over Australia.

The ocean is followed through the mean surface temperature of the **Niño 3.4** region, $5^\circ$ S to $5^\circ$ N and $120^\circ$ to $170^\circ$ W. Forecast centres use different criteria. A common one asks for a three-month mean at least $0.5\unit{^\circ C}$ above normal for El Niño, or below for La Niña. In February 2026 the United States agency NOAA replaced the fixed 30-year reference by a comparison with the whole tropics, since the ocean as a whole is warming.

Events last typically nine months to two years and tend to peak in the northern winter. Those of 1982-83, 1997-98 and 2014-16 were among the strongest on record. No two are alike: in some the greatest warming lies in the far east, in others near the date line.

## Effects and long-term change

El Niño moves the rain eastwards with the warm water. Indonesia and northern Australia tend to be dry, coastal Peru and Ecuador wet. Through waves in the atmosphere the effect reaches other continents: see [ENSO teleconnections](../../climate-science/variability-and-natural-forcing/enso-teleconnections.md). An El Niño also raises the global mean surface temperature for about a year.

Will ENSO change as the climate warms? The IPCC assessment of 2021 found it *very likely* that the variability of rainfall linked to ENSO will increase in the long term. It had *medium confidence* that amplitude and the frequency of strong events since 1950 exceed those of 1850-1950. The future strength of the temperature swings themselves is less certain.

## Common mistakes

- **Calling El Niño the cause of weaker trades, or the reverse.** Each is both cause and effect.
- **Picturing warm water that simply sloshes from west to east.** Much of the warming comes from a deeper thermocline, set by waves, and less cooling from below.
- **Reading an average effect as a forecast.** El Niño shifts probabilities; a single season can go the other way.
- **Expecting a clock.** The model's period is a typical time, not a schedule. It is also symmetric between warm and cold, while real El Niños and La Niñas differ in strength and duration.
