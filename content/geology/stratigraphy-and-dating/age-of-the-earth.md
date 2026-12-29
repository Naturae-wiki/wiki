---
id: geology/stratigraphy-and-dating/age-of-the-earth
title: "Age of the Earth"
summary: "From Kelvin's cooling estimate to lead isotopes in meteorites, and how the 4.54 billion year age was established."
prerequisites: [geology/stratigraphy-and-dating/uranium-lead-dating]
tags: [geochronology, lead-isotopes, isochron, meteorites, history-of-science]
aliases: ["età della Terra", "geocrona", "datazione piombo-piombo"]
references:
  - title: "Age of Earth"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Age_of_Earth
    license: CC-BY-SA-4.0
    note: "Checked: 4.54 +/- 0.05 billion years, early estimates (Buffon, Kelvin, Joly, Perry), Boltwood and Holmes, Patterson 1956, dates of three meteorites, lunar rocks, accretion of 30-100 million years."
  - title: "Lead–lead dating"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lead%E2%80%93lead_dating
    license: CC-BY-SA-4.0
    note: "Checked: growth equations, isochron slope with 238U/235U = 137.88, troilite as primeval lead, ocean sediment on the isochron, inclusions at 4567.35 +/- 0.28 million years."
  - title: "Clair Patterson"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Clair_Patterson
    license: CC-BY-SA-4.0
    note: "Checked: work with Brown and Tilton, lead contamination and the clean laboratory, measurement of 1953, paper of 1956, earlier estimate of about 3.3 billion years."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

How do you date a planet that has destroyed its own birth certificate? The rocks present when the Earth formed have been melted, buried or eroded, and none is known to survive. The answer came by a detour. The Earth grew from the same cloud of dust and gas as the meteorites, and some meteorites have hardly changed since. They carry a clock made of uranium and lead. Lead from the Earth fits the same clock. The result, $4.54 \pm 0.05$ billion years, took about a century of argument between physicists and geologists to reach.

## Kelvin's cooling Earth

Mines get hotter with depth, so heat is leaving the Earth. In 1862 William Thomson, later Lord Kelvin, treated the planet as a solid that began molten-hot and has cooled by [conduction](../../energy-engineering/engineering-heat-transfer/transient-heat-conduction.md) ever since. Near the surface the curvature can be ignored. If the initial temperature exceeds that of the surface by $\Delta T$, then at depth $z$ and time $t$

$$
T = T_s + \Delta T\,\operatorname{erf}\!\left(\frac{z}{2\sqrt{\kappa t}}\right),
$$

where $T_s$ is the surface temperature and $\kappa$ the thermal diffusivity of rock. Since the slope of $\operatorname{erf}(x)$ at $x = 0$ is $2/\sqrt\pi$, the surface gradient is

$$
G = \frac{\Delta T}{\sqrt{\pi\kappa t}}\quad\Rightarrow\quad t = \frac{\Delta T^2}{\pi\kappa G^2}.
$$

With values close to his, $\Delta T = 3900\unit{K}$, $\kappa = 1.2\times10^{-6}\unit{m^2/s}$ and $G = 36\unit{K/km}$, this gives $3.1\times10^{15}\unit{s}$, or $99$ million years. Kelvin allowed for the uncertainty and wrote $20$ to $400$ million years. By 1897 he favoured $20$ to $40$. The Sun seemed to agree: if it shone only by contracting, it could not be much older than some tens of millions of years.

Geologists who followed Lyell, and Darwin, needed far more time, but they had no number of equal precision. Other methods gave similar results. John Joly, dividing the salt of the oceans by the supply from rivers, found $80$ to $100$ million years.

**What was wrong.** The mathematics is correct; the model is not. After $99$ million years, cooling by conduction has reached a depth of only about $2\sqrt{\kappa t} = 120\unit{km}$. All the heat came from this skin, while the deep interior had not yet cooled at all. John Perry pointed out in 1895 that if the interior carries heat upwards more efficiently, the gradient near the surface stays steep for much longer. The hot mantle does this: it flows slowly in [convection](../tectonics-and-mountain-building/mantle-convection-and-plate-driving-forces.md). Radioactivity, unknown in 1862, adds new heat, but convection is the more important error. The argument from the Sun fell later, when nuclear fusion was understood.

A conducting Earth $4.54$ billion years old would have a gradient of about $5\unit{K/km}$. The observed one is several times larger.

## Radioactivity gives a clock

Rutherford suggested in 1904 that rocks could be dated by their radioactive decay. Bertram Boltwood, who had recognised lead as the end of the uranium chain, published ages from lead and uranium in 1907. Recalculated later, his samples range from $410$ million to $2.2$ billion years. Arthur Holmes found a mineral of about $1.6$ billion years in 1911, and in 1927 he placed the age of the Earth between $1.6$ and $3.0$ billion years. In 1931 a committee of the US National Research Council, with Holmes writing most of the report, accepted radiometric dating as the reliable basis of the time scale.

But the oldest rock gives only a *minimum* age for the planet. Even the oldest mineral, a zircon from Jack Hills in Australia with an age of $4.404$ billion years, is a grain that crystallised after the Earth had formed.

## The lead isochron

[Uranium-lead dating](uranium-lead-dating.md) of zircon is easy because zircon starts almost free of lead. A planet or a meteorite starts with some lead already in it. The way out is to use isotopes only. The amounts of $^{206}\mathrm{Pb}$ and $^{207}\mathrm{Pb}$ grow with time by decay of $^{238}\mathrm U$ and $^{235}\mathrm U$, while $^{204}\mathrm{Pb}$ is not produced by any decay. Write $\alpha = {}^{206}\mathrm{Pb}/{}^{204}\mathrm{Pb}$, $\beta = {}^{207}\mathrm{Pb}/{}^{204}\mathrm{Pb}$ and $\mu = {}^{238}\mathrm U/{}^{204}\mathrm{Pb}$ today. For a body closed since time $t$ ago, with starting values $\alpha_0,\beta_0$,

$$
\alpha - \alpha_0 = \mu\,(e^{\lambda_{238}t} - 1),\qquad
\beta - \beta_0 = \frac{\mu}{137.88}\,(e^{\lambda_{235}t} - 1),
$$

because $^{238}\mathrm U/{}^{235}\mathrm U = 137.88$ today, very nearly the same everywhere. Dividing removes $\mu$:

$$
\frac{\beta - \beta_0}{\alpha - \alpha_0} = \frac{1}{137.88}\,\frac{e^{\lambda_{235}t} - 1}{e^{\lambda_{238}t} - 1} = S(t).
$$

So bodies that formed at the same time from the same lead, but with different amounts of uranium, now lie on a straight line, an **isochron**. Its slope gives the age. Neither the uranium content nor the starting composition has to be known, only that several samples share the latter.

With $\lambda_{238} = 0.1551$ and $\lambda_{235} = 0.9849$ per billion years, $S$ is $0.425$ at $4.0$, $0.597$ at $4.5$, $0.613$ at $4.54$ and $0.639$ at $4.6$ billion years. The curve is steep: an error of $1\%$ in the slope changes the age by only $14$ million years. The reason is the fast decay of $^{235}\mathrm U$, which was $87$ times more abundant at the start, while $^{238}\mathrm U$ was only $2.0$ times more abundant.

## Patterson's measurement

In 1948 Clair Patterson, a student of Harrison Brown in Chicago, began to measure traces of lead, while George Tilton measured uranium. Patterson's samples always had too much. The lead came from the air, the water, the glassware and even his own hair. He distilled his reagents and built one of the first clean laboratories, at the California Institute of Technology.

In 1953 he measured lead from *troilite*, an iron sulfide ($\mathrm{FeS}$) in the Canyon Diablo iron meteorite, which made Meteor Crater in Arizona. Troilite attracts lead and holds almost no uranium. Its lead has therefore not changed since it formed, and it is the least radiogenic known: it fixes the starting point. Stony meteorites, with more uranium, supply the rest of the line.

![Left: surface temperature gradient of an Earth that cools by conduction alone, with the values used in the text; the band shows typical observed gradients in continents, 20 to 40 degrees Celsius per kilometre. Right: lead isotope ratios of two iron and three stony meteorites published by Patterson in 1956, with the best straight line.](../../../figures/geology/stratigraphy-and-dating/kelvin-cooling-and-lead-isochron.svg)

**Reading the plot.** From Canyon Diablo $(9.46,\ 10.34)$ to Nuevo Laredo $(50.28,\ 34.86)$ the slope is

$$
S = \frac{34.86 - 10.34}{50.28 - 9.46} = 0.601,
$$

which gives $4.51$ billion years with modern decay constants. Patterson, with a rounded slope of $0.59$ and the constants of his time, reported $4.55 \pm 0.07$ billion years in 1956. The usual estimate until then had been about $3.3$.

**What about the Earth?** The line so far dates meteorites. Patterson then took mud from the ocean floor, which mixes lead from wide areas of continent. It fell close to the same line. If the Earth had formed much earlier or later, or from different lead, there is no reason why it should. The meteorite isochron is therefore also called the **geochron**.

## How sure, and age of what

Independent clocks agree. The chondrite St. Severin gives $4.543 \pm 0.019$ billion years by lead, $4.55 \pm 0.33$ by samarium-neodymium and $4.51 \pm 0.15$ by rubidium-strontium. The oldest lunar rocks reach about $4.51$. Ancient lead ores on Earth lead to $4.54$.

The oldest solids of the Solar System, small mineral inclusions in meteorites, are dated at $4567.35 \pm 0.28$ million years. The Earth took time to grow: models range from about $30$ to $100$ million years. Its age is thus not an instant. The figure $4.54$ falls within the final stages of accretion and core formation, and its uncertainty of $50$ million years is about as long as the event itself. Modern lead in most rocks also lies somewhat to one side of the geochron, which is usually linked to the late separation of the core or to later losses of lead; the details are still discussed.

## Common mistakes

- **"The age was read from the oldest rock."** That is a lower limit.
- **"Kelvin only lacked radioactivity."** The main fault was assuming a rigid, conducting interior.
- **"The age rests on one meteorite."** One meteorite gives the starting point; the slope needs several, and other isotope systems confirm it.
- **"Radiocarbon dated the Earth."** Carbon-14 is useless beyond some tens of thousands of years (see [radiocarbon dating](radiocarbon-dating.md)).
- **Confusing three ages:** about $4.57$ billion years for the first solids, $4.54$ for the Earth and at least $4.40$ for the oldest mineral.

## Connections

The method combines the [radioactive decay law](../../nuclear-physics/decays/radioactive-decay-law.md) with the isochron idea in [principles of radiometric dating](radiometric-dating-principles.md). What happened next is told in [formation of the Earth and the Hadean](../earth-history/formation-of-the-earth-and-the-hadean.md).
