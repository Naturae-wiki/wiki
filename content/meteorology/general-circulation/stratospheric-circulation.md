---
id: meteorology/general-circulation/stratospheric-circulation
title: "Stratospheric circulation"
summary: "The Brewer-Dobson circulation, the polar vortex, sudden stratospheric warmings and the quasi-biennial oscillation."
prerequisites: [meteorology/atmosphere/vertical-structure-of-the-atmosphere, meteorology/winds/atmospheric-rossby-waves]
tags: [stratosphere, polar-vortex, sudden-stratospheric-warming, quasi-biennial-oscillation]
aliases: ["circolazione stratosferica", "vortice polare", "oscillazione quasi biennale"]
references:
  - title: "Brewer–Dobson circulation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Brewer%E2%80%93Dobson_circulation
    license: CC-BY-SA-4.0
    note: "Checked: tropical ascent and poleward descent, Rossby wave driving, ozone distribution, reported acceleration of about 2 percent per decade."
  - title: "Quasi-biennial oscillation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Quasi-biennial_oscillation
    license: CC-BY-SA-4.0
    note: "Checked: period of 28 to 29 months, descent of 1 km per month, wind extremes at 30 mb, Lindzen and Holton, 2016 disruption, effects."
  - title: "Sudden stratospheric warming"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Sudden_stratospheric_warming
    license: CC-BY-SA-4.0
    note: "Checked: Scherhag 1952 and 33 degrees in four days, major, minor and final events, frequency, southern event of 2002, surface effects."
  - title: "Polar vortex"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Polar_vortex
    license: CC-BY-SA-4.0
    note: "Checked: stratospheric versus tropospheric vortex, heights, season, clouds below -80 C, stronger ozone loss in the south."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The stratosphere is warmer at the top than at the bottom, so air in it resists vertical motion and there is almost no convection. It is easy to imagine it as a still, layered attic above the weather. In fact it has a slow overturning circulation, a winter whirlpool of wind that can collapse within days, and an equatorial wind that reverses about every fourteen months.

One idea connects all three. Waves generated in the troposphere travel upwards, and where they break or are absorbed they push on the air. The stratospheric circulation is to a large extent *driven by waves from below*.

## The Brewer-Dobson circulation

Ozone is made mostly over the tropics, where sunlight is strongest, yet the thickest ozone layer is found at higher latitudes. Stratospheric air is also extremely dry. Alan Brewer and Gordon Dobson explained both facts with a single flow: tropospheric air enters through the cold tropical tropopause, where most of its vapour freezes out, rises, drifts poleward and sinks at middle and high latitudes. This is the **Brewer-Dobson circulation**. It is stronger in the winter hemisphere.

**Why waves are needed.** Air moving poleward would keep its angular momentum and develop an enormous westerly wind. A ring of air at rest at $50^\circ$ would reach $150\unit{m/s}$ at $60^\circ$. It can only move steadily poleward if something removes westerly momentum. [Rossby waves](../winds/atmospheric-rossby-waves.md) do this. They carry easterly momentum upwards and deposit it where they break, which acts as a drag. In a steady state the Coriolis force on the poleward flow $v$ balances the wave force $G$ per unit mass:

$$
f\,v = -G .
$$

At $60^\circ$, where $f = 1.26\times10^{-4}\unit{s^{-1}}$, a drag of $11\unit{m/s}$ per day sustains a poleward drift of $1\unit{m/s}$. By conservation of mass, air must then rise in the tropics and sink near the pole. The mechanism is called the *Rossby-wave pump*.

**How slow is the ascent?** Rising air expands and cools, and sunlight absorbed by ozone must replace the heat. For a heating rate $Q$, a dry adiabatic lapse rate $\Gamma_d = 9.8\unit{K/km}$ and a temperature that increases upwards by about $2\unit{K/km}$, the vertical speed is

$$
w = \frac{Q}{\Gamma_d + \dd T/\dd z} \approx \frac{0.4\unit{K/day}}{11.8\unit{K/km}} = 0.034\unit{km/day} \approx 0.4\unit{mm/s}.
$$

At that speed air needs about one year to climb from $17$ to $30\unit{km}$. This is why long-lived gases such as chlorofluorocarbons stay in the stratosphere for years, and why volcanic particles injected there can cool the climate for longer than a few weeks.

![Left: sketch of the winter stratosphere from equator to pole, with the Brewer-Dobson circulation, the polar-night jet blowing towards the reader and Rossby waves arriving from below. Right: idealised quasi-biennial oscillation with a period of 28 months and a descent of 1 km per month; W marks westerly and E (shaded) easterly wind. Heights and timing are schematic](../../../figures/meteorology/general-circulation/stratospheric-circulation-and-qbo.svg)

## The polar vortex

In autumn the Sun sets on the polar cap for months. Ozone no longer heats the air there, and the polar stratosphere cools by radiation. The contrast with lower latitudes grows, and by the [thermal wind](../winds/thermal-wind.md) relation the westerlies strengthen with height. For a temperature difference of $30\unit{K}$ over $3000\unit{km}$ at $60^\circ$, the increase from $100$ to $10\unit{hPa}$ is

$$
\Delta u = \frac{R_d}{f}\,\frac{\Delta T}{\Delta y}\,\ln\frac{100}{10} = \frac{287}{1.26\times10^{-4}}\times10^{-5}\times2.30 \approx 52\unit{m/s}.
$$

The ring of strong wind is the **polar-night jet**, and the cold rotating air it encloses is the **stratospheric polar vortex**. It extends from about $15$ to $50\unit{km}$, forms in autumn and disappears in spring. In summer the polar stratosphere is sunlit and warm, and the winds are easterly.

The jet hinders mixing, so the air inside becomes isolated and very cold. Below about $-80\unit{^\circ C}$ polar stratospheric clouds form and prepare the chemistry of the [ozone hole](../../environmental-chemistry/atmosphere-and-climate/stratospheric-ozone.md). The Antarctic vortex is stronger, colder and longer-lived than the Arctic one, because the southern hemisphere has fewer mountains and land-sea contrasts to excite large Rossby waves.

News reports often use "polar vortex" for a cold outbreak at the ground. The troposphere has its own circumpolar vortex, whose edge is the [jet stream](jet-streams.md). It exists all year and is a different object.

## Sudden stratospheric warmings

On 26 January 1952 Richard Scherhag, launching radiosondes from Berlin, saw the upper stratosphere begin to warm. It gained $33\unit{^\circ C}$ in four days. In such a **sudden stratospheric warming** the polar temperature can rise by as much as $50\unit{^\circ C}$ within days.

The mechanism follows from the wave drag above.

1. An unusually strong pulse of planetary waves rises from the troposphere.
2. The waves break and slow the polar-night jet.
3. Slower westerlies no longer balance the pressure field, and air is pushed poleward and sinks over the pole.
4. Sinking air is compressed and warms.
5. If the wind turns easterly, stationary waves cannot pass that level. They are absorbed just below it, and the disturbance moves downwards.

The heat comes from compression, not from a rush of warm air out of the lower atmosphere. In a nearly isothermal layer air warms by $9.8\unit{K}$ for each kilometre of descent. A warming of $33\unit{K}$ thus needs about $3.4\unit{km}$ of sinking, or $1\unit{cm/s}$ over four days. The real descent must be somewhat greater because the air also radiates heat away.

In a **major** warming the westerlies reverse as far south as $60^\circ\mathrm N$, conventionally judged at $10\unit{hPa}$, and the vortex is displaced or split. In a **minor** one they only weaken. The **final** warming is the spring change to summer easterlies. The Arctic has a warming about every two or three years. The Antarctic had one major event, in 2002, in the record used here.

**Why only the longest waves arrive.** Theory for a uniform westerly wind $U$ shows that stationary waves travel upwards only if

$$
0 < U < U_c = \frac{\beta}{k^2 + \ell^2 + f^2/(4N^2H^2)},
$$

where $k$ and $\ell$ are the horizontal wavenumbers, $\beta$ is the northward gradient of $f$, $N$ the buoyancy frequency and $H$ the scale height. At $60^\circ$, with $N = 0.02\unit{s^{-1}}$, $H = 7\unit{km}$ and $\ell = 0$, the limit is $38\unit{m/s}$ for one wave around the globe, $19\unit{m/s}$ for two and $3\unit{m/s}$ for six. Weather systems, with six or more, stay trapped below. Because $U$ must be positive, stationary waves cannot enter the easterlies of summer, when the stratosphere is quiet.

## The quasi-biennial oscillation

Over the equator the wind between roughly $20$ and $35\unit{km}$ alternates between easterly and westerly with a mean period of $28$ to $29$ months. This **quasi-biennial oscillation** (QBO) is not tied to the seasons. Each new regime appears high up and descends at about $1\unit{km}$ per month until it fades near the tropopause. With half a period lasting some fourteen months, successive regimes are about $14\unit{km}$ apart, so easterlies commonly lie above westerlies or the reverse.

Richard Lindzen and James Holton explained it in the 1970s. Thunderstorms generate waves that carry both eastward and westward momentum upwards. A wave is absorbed most strongly where the wind nearly matches its own speed. Westerly shear absorbs eastward-moving waves on its lower side, so the westerlies build downwards. Meanwhile westward-moving waves pass through and start easterlies higher up. The shares of the different wave types are still studied, with small-scale gravity waves now thought important.

The easterly phase is the stronger. In monthly means at $30\unit{hPa}$ the record easterly is $29.6\unit{m/s}$ and the record westerly $15.6\unit{m/s}$. The cycle is not infallible: in February 2016 a band of westerlies interrupted the expected change to easterlies, the first such failure since observations began in the 1950s.

## Influence below, and common mistakes

Warmings tend to weaken the tropospheric westerlies in the following weeks and raise the odds of cold spells in parts of Eurasia and North America. The easterly QBO phase favours warmings. These are shifts in probability, useful for forecasts weeks ahead, and some events have little effect at the surface.

- **"Stratospheric cold air falls to the ground."** The circulation changes, and existing Arctic air is steered south.
- **"Ozone is thickest where it is produced."** Transport moves it.
- **"A westerly blows towards the west."** Winds are named for where they come from.
- **Treating trends as settled.** Models predict that greenhouse warming accelerates the Brewer-Dobson circulation. An increase near $2\%$ per decade has been reported, but so slow a motion is inferred, not measured directly.

## Connections

The page builds on the [vertical structure of the atmosphere](../atmosphere/vertical-structure-of-the-atmosphere.md) and on [stratification](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification.md). Its slow signals are one source of skill in [ensemble forecasting](../observation-and-forecasting/ensemble-forecasting.md).
