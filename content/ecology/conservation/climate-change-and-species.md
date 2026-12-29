---
id: ecology/conservation/climate-change-and-species
title: "Climate change and species"
summary: "Shifts in range and in the timing of life events, mismatches between species, and coral bleaching."
prerequisites: [ecology/species-interactions/ecological-niche, geophysics/climate-and-energy/earths-radiative-balance]
tags: [ecology, conservation, climate-change, phenology, range-shift, coral-bleaching]
aliases: [effetti del cambiamento climatico sulle specie, spostamento degli areali, sbiancamento dei coralli]
references:
  - title: "Biology 2e, Threats to Biodiversity"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66709/index.cnxml"
    license: "CC-BY-4.0"
    note: "European birds moved 91 km north, less than the warming required (the module says half; the original study gives a third); shifts up mountains; polar bears and sea ice; hybrid bears."
  - title: "Biology 2e, Climate and the Effects of Global Climate Change"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66419/index.cnxml"
    license: "CC-BY-4.0"
    note: "385 British plant species flowering 4.5 days earlier than in the previous 40 years; mismatch with pollinators."
  - title: "Biology 2e, Aquatic Biomes"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66417/index.cnxml"
    license: "CC-BY-4.0"
    note: "Warm water makes corals lose their symbiotic algae; they die if the loss is prolonged."
  - title: "Phenological Response in the Trophic Levels to Climate Change in Korea"
    author: "Minkyung Kim, Sojeong Lee, Hakyung Lee, Sangdon Lee"
    url: "https://doi.org/10.3390/ijerph18031086"
    license: "CC-BY-4.0"
    note: "Found via PubMed. 1976-2015, 61 sites: plum flowers 7.20 days earlier per °C, cabbage butterfly 1.92; order reversed since 1990."
  - title: "Increase in the extent of mass coral bleaching over the past half-century, based on an updated global database"
    author: "Alejandra Virgen-Urcelay, Simon D. Donner"
    url: "https://doi.org/10.1371/journal.pone.0281719"
    license: "CC-BY-4.0"
    note: "Found via PubMed. Degree heating weeks over 12 weeks, alert levels 4 and 8; 71% of reefs likely bleached at least once in 1985-2017; global events; thresholds."
  - title: "Climate change and ecosystems"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Climate_change_and_ecosystems"
    license: "CC-BY-SA-4.0"
    note: "About half of the species with long-term data have shifted poleward or upward and two thirds have earlier spring events; North American birds 1.5 km per year."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A species lives where, and when, conditions fall inside its [niche](../species-interactions/ecological-niche.md). When the climate changes, the niche does not move on its own: the places and dates that satisfy it do. A population then has a few possibilities. It can follow the conditions to a new place, shift its calendar, tolerate or adapt to the new conditions where it is, or decline. This page follows the first two, and then a case in which the adults cannot move at all, the reef-building corals.

## How fast the conditions move

Let $T(x,t)$ be the mean temperature at distance $x$ towards the pole and time $t$. Someone who wants to stay at the same temperature must move along $x(t)$ so that $T(x(t),t)$ is constant. By the chain rule,

$$
0 = \frac{\dd T}{\dd t} = \frac{\partial T}{\partial t} + \frac{\partial T}{\partial x}\,\frac{\dd x}{\dd t}
\quad\Rightarrow\quad
v = \frac{\dd x}{\dd t} = -\,\frac{\partial T/\partial t}{\partial T/\partial x} .
$$

This is the **velocity of climate change**: the rate of warming divided by the spatial gradient, with units $(\mathrm{^\circ C/yr})/(\mathrm{^\circ C/km}) = \mathrm{km/yr}$. Temperature falls towards the pole, so $\partial T/\partial x < 0$ and warming gives $v > 0$, a poleward movement.

**Example.** Take a warming of $0.2\ \mathrm{^\circ C}$ per decade and typical gradients: a fall of $0.6\ \mathrm{^\circ C}$ per $100\unit{km}$ of latitude, and of $6\ \mathrm{^\circ C}$ per $1000\unit{m}$ of height. Then

$$
v_\text{lat} = \frac{0.2}{0.6/100} \approx 33\unit{km/decade},
\qquad
v_\text{height} = \frac{0.2}{6/1000} \approx 33\unit{m/decade} .
$$

One metre upwards cools as much as one kilometre polewards. Where the gradient is weak, as on a wide plain, conditions move much faster than in the mountains.

## Range shifts

About half of the species with long records have moved polewards or uphill. North American birds, for instance, moved north by about $1.5\unit{km}$ per year on average over the last half-century, or $15\unit{km}$ per decade. In one study of European birds the shift was $91\unit{km}$ north, well short of the distance that would have matched the warming.

**Check.** The North American figure, $15\unit{km}$ per decade, is about half of the $33$ computed above: the right order of magnitude, but slower. With our gradient, a shift of $91\unit{km}$ makes up for only $0.91\times0.6 \approx 0.55\ \mathrm{^\circ C}$ of warming. In both cases the birds followed the climate with a lag.

A range shift is not a journey made by individuals. At the **leading edge** offspring settle beyond the old limit and survive there; at the **trailing edge** the growth rate falls below zero and populations die out. The two are limited by different things. The leading edge depends on dispersal, and on finding suitable soil, food or hosts. The trailing edge may persist for years, because long-lived adults survive where their young cannot. A species that disperses slowly and is lost quickly has a shrinking range. Roads, fields and coasts may block the way altogether.

**Mountains** offer short distances but run out. On an idealised conical mountain, the area above a given level is proportional to the square of the height remaining to the summit. A species living from $800\unit{m}$ below the top upwards must climb $333\unit{m}$ for a warming of $2\ \mathrm{^\circ C}$, and keeps $(467/800)^2 = 34\,\%$ of its area. At $4.8\ \mathrm{^\circ C}$ nothing is left.

Species move at different speeds, so communities do not shift as blocks. They come apart and form new combinations. The ranges of grizzly bears and polar bears now overlap in places, and hybrids have been found.

## Shifts in timing

**Phenology** is the timing of recurring events: flowering, egg-laying, migration, emergence. Many events in spring now come earlier. In Great Britain, $385$ plant species were found to flower on average $4.5$ days sooner than in the previous forty years.

Species do not respond equally, because they read different cues. One may start when enough warmth has accumulated; another responds to day length, which does not change with the climate. A migrant may leave its winter quarters with no information about spring at its destination. Two species that depend on each other can thus drift apart, a **phenological mismatch**.

A simple model shows the effect. Let the food available on day $t$ be a bell curve of width $w$, and let the consumer's need be another of the same width, with its peak $\Delta$ days away. The *niche* page shows that the overlap of two such curves, relative to perfect timing, is

$$
\alpha = e^{-\Delta^2/4w^2} .
$$

If the food advances by $a$ days per degree and the consumer by $b$, a warming $\Delta T$ opens a gap $\Delta = (a-b)\,\Delta T$. With invented values $a = 5$, $b = 2$ and $w = 5$ days:

| Warming | Gap $\Delta$ | Overlap $\alpha$ |
|---|---|---|
| $1\ \mathrm{^\circ C}$ | $3$ days | $0.91$ |
| $2\ \mathrm{^\circ C}$ | $6$ days | $0.70$ |
| $4\ \mathrm{^\circ C}$ | $12$ days | $0.24$ |

The first degree costs little and later ones much more. If $a = b$ there is no gap, however large the shift: **the danger is the difference between the responses, not the shift itself**.

Unequal responses have been measured. In Korean records from 1976 to 2015, the plum tree flowered $7.2$ days earlier per degree and the cabbage butterfly, a pollinator, appeared $1.9$ days earlier per degree. On average the plum has flowered before the butterfly appears since about 1990; earlier the order was the reverse. Temperature is not the whole story: at most stations the butterfly actually appeared later as the years passed, perhaps because it became rarer. The records show a change in timing. Whether plum or butterfly suffers from it is another question, which dates alone cannot answer.

![Left: food (solid) and the consumer's need (dashed) against the day of the year, coinciding before the warming and 6 days apart after 2 °C, when the shaded region shared by both curves is smaller. Right: accumulated heat dose of a reef, in degree heating weeks, for a ten-week summer (solid) and the same summer 0.5 °C warmer (dashed); dotted lines mark the alert levels 4 and 8.](../../../figures/ecology/conservation/phenological-gap-and-heat-dose.svg)

## Coral bleaching

Reef-building corals house single-celled algae (dinoflagellates) in their tissues. The algae photosynthesise and pass much of the product to the coral, and they give it most of its colour. The partnership works close to its upper limit of temperature:

1. The water stays warmer than the usual summer maximum for weeks.
2. Photosynthesis in the algae is disturbed. A widely held explanation is that light is still absorbed but cannot all be used, and harmful reactive forms of oxygen build up.
3. The partnership breaks down and the coral loses its algae. The white skeleton shows through the transparent tissue: the coral is **bleached**.
4. A bleached coral is alive but underfed. If the heat ends soon, it may regain algae; if not, it starves.

Both the intensity and the duration of the heat matter, so they are combined into a dose, the **degree heating week** (DHW). Take the excess of each week's temperature over the normal maximum of the warmest month, keep only weeks with an excess of at least $1\ \mathrm{^\circ C}$, and add them up over $12$ weeks. A dose of $4\ \mathrm{^\circ C\cdot weeks}$ triggers a first bleaching alert, and $8$ a second, more severe one.

**Example.** In an invented summer the weekly excesses are $0.4$, $0.8$, $1.2$, $1.4$, $1.7$, $2.0$, $1.6$, $1.1$, $0.9$ and $0.5\ \mathrm{^\circ C}$. The six weeks that count add up to $9.0\ \mathrm{^\circ C\cdot weeks}$. Now let the same summer occur in an ocean $0.5\ \mathrm{^\circ C}$ warmer. Nine weeks count, and the dose is $15.7$. A small rise in the mean increases the dose by three quarters, because every counted week is hotter and more weeks pass the threshold.

Mass bleaching was rarely reported before the 1980s. One reconstruction estimates that $71\,\%$ of the world's reefs probably bleached at least once between 1985 and 2017, most extensively in 2014–2016. The mean dose in the cells most likely to have bleached was about $6\ \mathrm{^\circ C\cdot weeks}$, between the two alert levels. In the reefs most likely to have bleached that dose seems to have risen over time, though the evidence is weak. If so, hardier corals or algae may have spread, or the sensitive ones may already have died.

## Common mistakes and limits

- **"Warming harms every species."** Some gain ground. What changes is who lives where, and the losers tend to be species with small ranges, slow dispersal or nowhere to go.
- **"The range map gives the climate limits."** It shows the realised niche, which competitors and barriers also shape. Forecasts based on maps inherit that error.
- **"Bleached means dead."** Bleaching is reversible for a time.
- **Temperature is not everything.** Rainfall, snow, sea ice and extreme events matter too. Polar bears depend on sea ice as a platform for hunting seals.
- **One species' shift is not proof of the cause.** Land use and hunting also move ranges. The evidence lies in many species moving in the direction expected from warming.

## Connections

The rise in temperature itself is explained in [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md). The [ecological niche](../species-interactions/ecological-niche.md) supplies the limits that move and the measure of overlap. *Habitat fragmentation* explains why moving is hard in a divided landscape, *mutualism* why the coral partnership holds in normal times, and *biodiversity loss* sets climate beside the other causes of extinction.
