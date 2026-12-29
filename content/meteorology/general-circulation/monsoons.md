---
id: meteorology/general-circulation/monsoons
title: "Monsoons"
summary: "Seasonal wind reversals driven by land-sea heating contrast, the South Asian and West African monsoons, and their variability."
prerequisites: [meteorology/general-circulation/trade-winds-and-the-itcz]
tags: [monsoon, tropical-meteorology, itcz, rainfall]
aliases: ["monsoni", "monsone estivo e invernale", "circolazione monsonica"]
references:
  - title: "Monsoon"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Monsoon
    license: CC-BY-SA-4.0
    note: "Checked: definitions, sea-breeze idea versus ITCZ migration, West African and Kerala dates, 80 percent of Indian rainfall, age of the Asian monsoon."
  - title: "Monsoon of South Asia"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Monsoon_of_South_Asia
    license: CC-BY-SA-4.0
    note: "Checked: 899 mm mean and 10 percent thresholds, bursting, plateau and jets, ENSO and dipole effects, 1997, aerosol weakening, extreme rain."
  - title: "Jet stream"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Jet_stream
    license: CC-BY-SA-4.0
    note: "Checked: Somali jet, African easterly jet at 3000 to 4000 m between 10 and 20 degrees north, low-level westerly jet from June to October."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

For part of the year the wind over the Arabian Sea blows from the north-east, off the continent, and India is dry. Then, within weeks, it turns round and blows from the south-west, off the ocean, and the rains begin. Sailors between Africa and India used this reversal for their voyages. The word *monsoon* probably comes, through Portuguese, from the Arabic *mawsim*, "season".

A **monsoon** in the strict sense is a seasonal reversal of the prevailing surface wind together with a change from a dry to a wet season. The word is often used for the rains alone, and more loosely for any tropical climate with a strong summer rainfall peak. Whether the weaker wind changes of North and South America qualify as true monsoons is disputed.

## Land and sea respond differently

The first ingredient is thermal. In summer both land and sea receive more energy than the annual average, but they store it differently.

Sunlight and wind-driven mixing spread heat through tens of metres of water. Soil passes heat down slowly by conduction, so the yearly cycle reaches only a couple of metres. For a mixed layer $50\unit{m}$ deep the heat capacity of a square metre of sea is

$$
C_\text{sea} = 1025\times3990\times50 = 2.0\times10^8\unit{J/(m^2\,K)},
$$

while for land it is about $3\times10^6\unit{J/(m^2\,K)}$, some sixty times less.

Let the seasonal forcing be $F\cos\omega t$ with $F = 100\unit{W/m^2}$, and let the surface lose $\lambda = 15\unit{W/m^2}$ more for each kelvin of warming. The balance $C\,\dd T/\dd t = F\cos\omega t - \lambda T$ has the solution

$$
T = \frac{F}{\sqrt{\lambda^2 + \omega^2C^2}}\cos(\omega t - \phi),\qquad \tan\phi = \frac{\omega C}{\lambda}.
$$

With $\omega = 1.99\times10^{-7}\unit{s^{-1}}$ the land swings by $6.7\unit{K}$ either side of its mean and lags the Sun by two days. The sea swings by $2.3\unit{K}$ and lags by about seventy. The values of $F$ and $\lambda$ are illustrative, but the contrast is real: in early summer the land is warmer than the sea, and in winter colder. Warm air over the land expands, air aloft flows outwards, and surface pressure falls. Moist air is drawn in from the ocean.

![Left: seasonal temperature departures of land (solid) and sea (dashed) in the simple heat-storage model of the text. Right: computed path of air pushed northwards across the equator by low pressure over a northern continent, with friction; the Coriolis force turns it left in the south and right in the north. Both panels are idealised](../../../figures/meteorology/general-circulation/monsoon-heating-and-cross-equatorial-flow.svg)

## More than a giant sea breeze

Textbooks long described the monsoon as a [sea breeze](../winds/sea-and-land-breezes.md) enlarged to a continent and stretched to a season. This picture is incomplete. The land is hottest *before* the rains and cools once they start, yet the circulation then strengthens. Most of the heating that drives it is latent heat released in the clouds.

The modern view treats monsoons as part of the seasonal migration of the [intertropical convergence zone](trade-winds-and-the-itcz.md). In northern summer the zone of rising air moves north, much farther over continents than over oceans. The overturning circulation becomes one strong cell that crosses the equator, with ascent in the summer hemisphere and descent in the winter one. Land and mountains decide where the zone goes and how far. The two descriptions are complementary, and how much weight each factor deserves is still studied.

The migration explains the wind direction. The trades of the southern hemisphere blow from the south-east. When they are drawn across the equator the Coriolis force changes from leftward to rightward, and they curve into south-westerlies. If friction were absent, air leaving the equator at rest would keep its angular momentum and reach $15^\circ\mathrm N$ with a westerly wind of $32\unit{m/s}$. Friction and pressure forces reduce this greatly, but the sense is right.

## The South Asian monsoon

The **south-west monsoon** normally reaches Kerala around 1 June, often with a sudden "burst", and covers India by mid-July. It withdraws in September and early October. The strong **Somali jet** along the East African coast carries much of the moisture. One branch meets the Western Ghats, while another crosses the Bay of Bengal and turns west along the Himalayan foothills. Where mountains lift the air, [orographic rain](../clouds-and-precipitation/orographic-precipitation.md) is extreme: Mawsynram and Cherrapunji receive over $11\,000\unit{mm}$ a year.

The Tibetan Plateau and the Himalayas matter in two ways. The mountains keep dry continental air apart from the moist tropical air, and the high plateau warms the middle troposphere. In winter a westerly [jet](jet-streams.md) lies over northern India. At the onset it shifts north of the mountains, and an easterly jet takes its place aloft. The relative importance of plateau heating and of the mountain barrier is debated.

From October to December the flow reverses. This **north-east monsoon** is mostly dry, but it picks up moisture over the Bay of Bengal and supplies about half or slightly more of the rain of Tamil Nadu.

**A moisture budget.** The long-term mean monsoon rainfall over India is $899\unit{mm}$. Spread over the $122$ days from June to September, it is $7.4\unit{mm}$ a day. Condensing that much water releases

$$
\frac{7.4\unit{kg/m^2}\times2.5\times10^6\unit{J/kg}}{86400\unit{s}} \approx 210\unit{W/m^2},
$$

comparable with the sunlight absorbed at the surface. Can the wind supply it? Take a layer $1.5\unit{km}$ deep moving at $10\unit{m/s}$, with density $1.15\unit{kg/m^3}$ and $15\unit{g}$ of vapour per kilogram. It carries $260\unit{kg}$ of water per second across each metre. Over a front of $2000\unit{km}$ this is $5.2\times10^8\unit{kg/s}$, about twice the $2.6\times10^8\unit{kg/s}$ that falls on $3\times10^6\unit{km^2}$. The ocean winds are sufficient, and part of the vapour passes on or is recycled by evaporation.

## The West African monsoon

In West Africa the contrast is between the hot Sahara and the cooler Gulf of Guinea. In winter the dry north-easterly **harmattan** blows from the desert to the coast. In summer the convergence zone moves north, reaching its West African position around 22 June, and moist south-westerlies penetrate inland. The rains retreat southwards by October. The Sahel depends on this short season for most of its rain.

Here temperature *rises* towards the pole at low levels, so by the [thermal wind](../winds/thermal-wind.md) relation the wind becomes more easterly with height. With $5\unit{K}$ per $1000\unit{km}$ at $15^\circ\mathrm N$, where $f = 3.8\times10^{-5}\unit{s^{-1}}$, the change between $925$ and $650\unit{hPa}$ is

$$
\frac{287}{3.8\times10^{-5}}\times5\times10^{-6}\times\ln\frac{925}{650} \approx 13\unit{m/s}.
$$

This is the **African easterly jet**, found between $3$ and $4\unit{km}$. Disturbances in it organise storms, and some travel over the Atlantic and develop into [tropical cyclones](../weather-systems/tropical-cyclones.md).

## Variability and evidence

A season with $10\%$ less rain than normal in India counts as a serious drought, and $10\%$ more commonly brings floods: a range of only about $809$ to $989\unit{mm}$. Several influences are known.

- **El Niño** years tend to have weak South Asian monsoons and La Niña years strong ones. The link is statistical: the strong El Niño of 1997 brought no drought to India.
- The **Indian Ocean Dipole**, a contrast in temperature between the west and east of that ocean, can offset El Niño in its positive phase.
- **Human influence.** Rainfall over central India has declined by up to $10\%$ since the 1950s, attributed mainly to aerosols, which dim the Sun over land. Rapid warming of the Indian Ocean is a further cause. Both weaken the contrast between land and sea. Widespread extreme rain events there tripled between 1950 and 2015.

Rain gauges, satellites and ocean buoys record the present monsoon. Its past is read from marine plankton, wind-blown dust in China and fossil plants. Many geologists dated the first strong Asian monsoon to about $8$ Ma, while later work suggests $15$ to $20$ Ma. The date remains open.

## Common mistakes

- **"A monsoon is a rainstorm."** It is a seasonal circulation, with a dry phase as well as a wet one, and with breaks in the rains.
- **"Rain falls where the land is hottest."** The deserts are hotter. Rain needs moisture and ascent.
- **"Specific heat alone explains the contrast."** The depth over which heat is mixed counts more.

## Connections

The page joins [surface energy balance](../atmosphere/surface-energy-balance.md) to the circulation of the tropics. Monsoon climates appear as a class of their own in [climate classification](../applied-meteorology/climate-classification.md).
