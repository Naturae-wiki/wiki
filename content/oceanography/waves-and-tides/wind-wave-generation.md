---
id: oceanography/waves-and-tides/wind-wave-generation
title: "Generation of wind waves"
summary: "How wind makes waves, fetch and duration, fully developed seas, and the swell that travels across oceans."
prerequisites: [oceanography/waves-and-tides/linear-wave-theory-and-dispersion]
tags: [oceanography, wind-waves, fetch, swell, air-sea-interaction]
aliases: [generazione del moto ondoso, onde di vento, mare di vento e onda lunga]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Wind wave"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Wind_wave"
    license: "CC-BY-SA-4.0"
    note: "Five factors, Phillips and Miles mechanisms (1957), sequence of growth, table of fetch, duration and mean wave size for fully developed seas."
  - title: "Swell (ocean)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Swell_(ocean)"
    license: "CC-BY-SA-4.0"
    note: "Hasselmann's wave interactions, half-energy distance 2000-20 000 km for periods above 13 s, arrival times, narrowing of the spectrum."
  - title: "Observations and empirical functions for the ocean surface wave spectrum"
    author: "Hannah Hata Williams, Michael E. Mueller, Luc Deike"
    url: "https://arxiv.org/abs/2606.28165"
    license: "CC-BY-4.0"
    note: "Section 2: JONSWAP relations for peak frequency and total energy against wind speed and fetch; height of a fully developed sea (Pierson-Moskowitz)."
---

A breath of wind crosses a calm bay and the surface darkens with ripples. If the wind lasts, the ripples become wavelets, then waves with white crests. After a day of gale over open ocean they are higher than a house. Then the wind drops, but the waves do not: they cross the ocean as swell and break on a coast that never saw the storm.

Three questions organise the subject. How does air push energy into water? What decides how large the waves become? And what happens to them after they leave the wind?

## From flat water to waves

It is tempting to blame a simple instability: fast air over slow water, as in the [Kelvin-Helmholtz instability](../../fluid-dynamics/instabilities-and-turbulence/kelvin-helmholtz-instability.md). In its basic form that theory asks for a wind above about $6.7\unit{m/s}$, while much lighter breezes ruffle a pond. Two better mechanisms were proposed in 1957, and both are thought to act.

**Pressure fluctuations (Phillips).** Wind is turbulent. Eddies carry patches of high and low pressure over the surface. When a pattern of pressure moves along with a water wave of the same wavelength, it pushes in step with it and the wave grows. This works on water initially flat and produces ripples centimetres long. The growth is slow.

**Shear flow over existing waves (Miles).** Once there are waves, they disturb the air above them. The mean wind $U(z)$ increases with height, roughly as a logarithm. At one height, the *critical height*, it equals the wave speed $c$. In Miles's theory the energy passed to the wave is proportional to $-U''(z)$ at that height. A logarithmic profile has $U''<0$, so the wave gains. The effect is a pressure that is higher on the windward face of the wave than on the lee face, where the surface is moving down and up respectively, so that it does positive work. The force is proportional to the wave amplitude, so the growth is *exponential*.

In both cases the wind can feed a wave only if some of it moves faster than the crests. A third process moves energy around within the sea itself.

**Interactions between waves (Hasselmann).** In deep water, waves exchange energy through weak nonlinear effects. The net result is a transfer from the middle of the spectrum to shorter waves, which soon break, and to slightly longer ones. In this way the dominant waves keep lengthening, and end up travelling faster than the wind that made them.

Growth is opposed by **breaking**. Whitecaps turn wave energy into turbulence and currents.

## Fetch and duration

For a steady wind of speed $U$ over deep water, the waves depend on the **fetch** $X$ (the distance of open water upwind), the **duration** $t$ and gravity $g$. These quantities can be combined into only two independent numbers without dimensions, $gX/U^2$ and $gt/U$, so the significant wave height $H_\text{s}$ (about the mean of the highest third) must obey

$$
\frac{gH_\text{s}}{U^2} = F\left(\frac{gX}{U^2},\,\frac{gt}{U}\right).
$$

Dimensional analysis stops here; measurements give $F$. If the wind has blown long enough, the state at each point is steady and depends on fetch alone. The JONSWAP experiment in the North Sea found that the variance of the surface elevation $\eta$ and the angular frequency of the dominant waves are

$$
\langle\eta^2\rangle = 1.6\times10^{-7}\,\frac{U^2X}{g},\qquad
\omega_\text{p} = 22\left(\frac{g^2}{UX}\right)^{1/3},
$$

with $U$ measured $10\unit{m}$ above the sea. Since $H_\text{s}=4\sqrt{\langle\eta^2\rangle}$ (see [wave spectra](wave-spectra-and-sea-state.md)), the height grows as $U\sqrt X$. These are fits with considerable scatter, not laws.

**How long is long enough?** Waves that arrive at $X$ have grown on the way, moving at the group velocity $c_\text{g}=g/(2\omega_\text{p})$ of the [deep-water waves](linear-wave-theory-and-dispersion.md) present at each point. The time needed is

$$
t_\text{min} = \int_0^X\frac{\dd x}{c_\text{g}} = \frac{44}g\left(\frac{g^2}U\right)^{1/3}\int_0^Xx^{-1/3}\,\dd x = \frac{66}g\left(\frac{g^2}U\right)^{1/3}X^{2/3}.
$$

If the wind has blown for less than this, the sea is *duration-limited*: the waves are those of the shorter fetch whose $t_\text{min}$ equals the actual duration.

## The fully developed sea

Given enough room and time, growth stops: the input from the wind is balanced by breaking. The sea is then **fully developed** and depends on $U$ alone, so $H_\text{s}\propto U^2/g$. The fit of Pierson and Moskowitz (1964) to North Atlantic data gives $H_\text{s}=0.0214\,U^2$ in SI units, that is $gH_\text{s}/U^2=0.21$ (their wind is measured at $19.5\unit{m}$, where it is a few per cent stronger than at $10\unit{m}$; we ignore the difference).

Equating this to the fetch law gives the fetch at which growth should stop:

$$
4\sqrt{1.6\times10^{-7}\,\frac{U^2X}g} = 0.21\,\frac{U^2}g
\quad\Longrightarrow\quad X\approx1.7\times10^4\,\frac{U^2}g .
$$

Doubling the wind makes the final waves four times higher, but needs four times the fetch.

![Left: significant wave height against fetch for three steady wind speeds, from the JONSWAP law, stopped at the fully developed value (dashed). Right: period of the swell reaching a distant point against time, for a short storm at three distances. Both computed from the formulas on this page](../../../figures/oceanography/waves-and-tides/fetch-growth-and-swell-arrival.svg)

## Worked example: a gale over a sea

A wind of $15.6\unit{m/s}$ ($56\unit{km/h}$) blows over $300\unit{km}$ of open water.

- Height: $\langle\eta^2\rangle=1.6\times10^{-7}\times243\times3.0\times10^5/9.81=1.19\unit{m^2}$, so $H_\text{s}=4.4\unit{m}$.
- Period: $\omega_\text{p}=22\,(96.2/4.68\times10^6)^{1/3}=0.603\unit{rad/s}$, so $T_\text{p}=10.4\unit{s}$. The crests move at $g/\omega_\text{p}=16.3\unit{m/s}$, slightly faster than the wind.
- Duration needed: $6.73\times1.835\times4480=5.5\times10^4\unit{s}$, about $15$ hours.

The fully developed sea would have $H_\text{s}=5.2\unit{m}$ and needs about $425\unit{km}$.

**Comparison.** A widely reproduced table gives, for this wind, a fetch of $518\unit{km}$ and a duration of $23$ hours for full development. Our formula for $t_\text{min}$ at $518\unit{km}$ gives $22$ hours. For $37\unit{km/h}$ and $139\unit{km}$ the table says $10$ hours, and the formula $10.6$. The agreement on time is good. The fetches agree less well: our estimate is a fifth below the table for the stronger wind, and a third above it ($185\unit{km}$) for the weaker one. This is a fair measure of how well "fully developed" is defined.

**How much of the wind's push do the waves keep?** Deep-water waves of energy $E=\rho g\langle\eta^2\rangle$ carry a momentum flux $\tfrac12E$. Along the fetch it rises by $\tfrac12\rho\times1.6\times10^{-7}U^2=8.2\times10^{-5}\,U^2$ in $\mathrm{N/m^2}$. For $U=15.6\unit{m/s}$ this is $0.020\unit{N/m^2}$. Winds of this strength exert a stress of some tenths of $\mathrm{N/m^2}$, so only several per cent stay in the growing waves. Most of the momentum goes on, through breaking and friction, to drive currents such as the [Ekman transport](../circulation/ekman-transport.md).

## Swell

Waves that have left their wind are **swell**. Two processes shape them.

**Sorting.** Energy of period $T$ travels at $gT/4\pi$, so long periods arrive first. From $10\,000\unit{km}$ away, $15\unit{s}$ swell takes $9.9$ days, and $14\unit{s}$ swell arrives $17$ hours later. At a distant point only a narrow band of periods is present at any moment, which is why swell looks so regular.

**Weak losses.** Short waves are lost quickly. For periods above $13\unit{s}$, observations give a distance for losing half the energy between about $2000$ and over $20\,000\unit{km}$, shorter for steeper swell. The cause is still uncertain; friction with the air is one candidate. Heights also fall simply because the energy spreads over a wider front.

## Common mistakes and limits

- **Forgetting the smaller limit.** Wind, fetch and duration each set a ceiling, and the lowest one counts. A hurricane-force wind over a small lake makes modest waves.
- **Thinking that waves cannot outrun the wind.** Near full development the dominant ones do.
- **Using these formulas in shallow water**, in turning winds or in moving storms. A storm that travels along with its waves gives them a longer effective fetch. Forecast models instead follow the energy of each wave component, with terms for wind input, interactions and dissipation.

## Connections

The [spectrum](wave-spectra-and-sea-state.md) describes the resulting sea in full, and [shoaling and breaking](wave-shoaling-refraction-and-breaking.md) follow the swell to the beach. Under breaking waves the upper ocean is stirred: see [ocean mixing](../circulation/ocean-mixing.md).
