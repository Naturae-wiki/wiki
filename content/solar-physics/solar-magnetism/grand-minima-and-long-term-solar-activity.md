---
id: solar-physics/solar-magnetism/grand-minima-and-long-term-solar-activity
title: Grand minima and long-term solar activity
summary: The Maunder minimum, cosmogenic isotope records of past activity, and the possible links to climate.
prerequisites: [solar-physics/solar-magnetism/solar-cycle]
tags: [solar-physics, solar-activity, maunder-minimum, radiocarbon, climate]
aliases: [minimo di Maunder, grandi minimi solari, attività solare a lungo termine]
references:
  - title: "Long-term modulation of solar cycles"
    author: Akash Biswas, Bidya Binay Karak, Ilya Usoskin and Eckhard Weisshaar
    url: https://arxiv.org/abs/2302.14845
    license: CC-BY-4.0
    note: Checked the isotope method and half-lives, number, length and time share of grand minima, grand maxima, the longer quasi-periods and causes in dynamo models.
  - title: "The Solar Cycle"
    author: David H. Hathaway
    url: https://arxiv.org/abs/1502.07020
    license: public-domain
    note: Checked the history of the Maunder minimum, its southern low-latitude spots, the weak beryllium-10 cycle and the Dalton minimum amplitudes.
  - title: "Gradual onset of the Maunder Minimum revealed by high-precision carbon-14 analyses"
    author: Hiroko Miyahara et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC7943760/
    license: CC-BY-4.0
    note: Checked the 16-year cycle before the minimum, the 0.05 percent precision and the damping of the 11-year signal in the carbon cycle.
  - title: "Possible impacts of a future grand solar minimum on climate"
    author: A. C. Maycock et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4758621/
    license: CC-BY-4.0
    note: Checked the 0.12 percent irradiance scenario, the 0.13 K global cooling, the 11-year irradiance change and the regional ultraviolet pathway.
  - title: "Understanding Grand Minima in Solar Activity"
    author: Chitradeep Saha and Dibyendu Nandy
    url: https://arxiv.org/abs/2409.09775
    license: CC-BY-4.0
    note: Checked the debate on reality and climate, and the explanations by random and nonlinear dynamo behaviour.
  - title: "Maunder Minimum"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Maunder_Minimum
    license: CC-BY-SA-4.0
    note: Checked the dates of the Little Ice Age, the role of volcanic eruptions, the early papers of Spörer and Maunder, and the count of 18 minima in 8000 years.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [solar cycle](solar-cycle.md) is so regular that one might expect it to go on unchanged for ever. The record says otherwise. Between about 1645 and 1715 astronomers with good telescopes watched the Sun and found almost no spots, for seventy years. The Sun's magnetic field had not vanished, but the cycle had sunk below the level at which spots form in any number.

Such an episode is called a **grand minimum**. It should not be confused with the ordinary minimum that comes every eleven years: an ordinary minimum lasts a year or two, a grand minimum several decades. To learn how often they happen, four centuries of telescopes are not enough. The answer comes from an unexpected archive, the radioactive atoms that cosmic rays leave in tree rings and polar ice.

## The Maunder minimum

Gustav Spörer and Edward Maunder pointed out around 1890 that sunspots had been almost missing in the late seventeenth century. The matter was long overlooked, until John Eddy collected the evidence again in 1976 and named the period the **Maunder minimum**. The obvious objection is that nobody was looking. Later searches of the archives found many observers who were looking and reported a blank disc. Reports of aurorae at middle latitudes, which follow solar activity, also became scarcer.

The few spots seen in the later part of the period lay at low latitudes and mostly in the southern hemisphere, so the two hemispheres had fallen out of step. The start seems to have been gradual. Radiocarbon in tree rings suggests that one cycle of about 16 years occurred three cycles before the spots disappeared.

A milder dip, the **Dalton minimum** at the start of the nineteenth century, contained two cycles with smoothed maxima of only 49, against an average of about 113 for cycles 1 to 24 on the same scale. The cycle weakened but did not break off, so it is often not counted among the grand minima.

## Reading the Sun in tree rings and ice

[Cosmic rays](../../astrophysics/high-energy-astrophysics/cosmic-rays.md), mostly protons from outside the Solar System, strike the atmosphere all the time. Their showers of secondary particles make rare radioactive nuclei:

- **carbon-14**, half-life 5730 years, which becomes carbon dioxide and enters living plants;
- **beryllium-10**, half-life about 1.4 million years, which sticks to fine particles and falls with snow.

The Sun controls the supply from outside. The solar wind carries a tangled magnetic field through the whole heliosphere, and the field scatters incoming cosmic rays and sweeps some of them back out. When the Sun is active, fewer reach the Earth and fewer nuclei are made. The relation is therefore *inverse*: much carbon-14 means a quiet Sun.

Trees lock in the carbon of one year in one ring, and the rings can be counted. Knowing the age, one corrects for decay: a ring of 1696 has lost $1-2^{-330/5730}=3.9$ percent of its carbon-14 by 2026. What remains must be corrected for two other influences. The Earth's magnetic field also deflects cosmic rays, and it changes over centuries and millennia. And the atmosphere is not a closed bottle, since it trades carbon with plants and oceans. A second isotope with a different path through the environment is a valuable check, because a change that appears in both is likely to come from the cosmic rays.

## Why trees remember grand minima better than cycles

The exchange with the oceans blurs the signal. Let $x$ be the excess of carbon-14 in the air, and $q$ the excess in its production rate. If the excess drains into other reservoirs in a time $\tau$, then

$$
\frac{\dd x}{\dd t}=q-\frac{x}{\tau}.
$$

For a steady $q$ the final excess is $x=q\tau$. For an oscillation $q=q_0\cos\omega t$, try $x=X\cos(\omega t-\varphi)$. Inserting this and separating the parts in $\cos\omega t$ and $\sin\omega t$ gives $\tan\varphi=\omega\tau$ and

$$
X=\frac{q_0\tau}{\sqrt{1+(\omega\tau)^2}} .
$$

The square root is the damping. Slow changes with $\omega\tau\ll1$ come through in full; fast ones are cut down in proportion to their period.

**Numbers.** Take $\tau=7$ years, a round value chosen for illustration (real models use several linked reservoirs). For the 11-year cycle $\omega\tau=2\pi\times7/11=4.0$, so only $1/\sqrt{17}=24$ percent of the full response survives, delayed by $\varphi/\omega=2.3$ years. A grand minimum of 70 years acts as a step, which reaches the fraction $1-e^{-70/7}$, practically all of it. With equal swings in production, a grand minimum therefore stands out four times more strongly than a cycle.

![A model with invented activity. Top: average cycles interrupted by a grand minimum. Middle: the production of carbon-14, assumed to be 30 percent lower at sunspot number 100 than at zero. Bottom: the response of the air for an exchange time of 7 years, scaled so that a permanent 1 percent change in production would give 1 percent. The cycles shrink to about a quarter while the grand minimum remains.](../../../figures/solar-physics/solar-magnetism/radiocarbon-grand-minimum.svg)

The actual changes in the air are far smaller than the percentages in the figure, because a large stock of older carbon-14 dilutes the new. This is why single cycles before the telescope were resolved reliably only when ring measurements reached a precision of about 0.05 to 0.1 percent.

## Ten thousand years of activity

The isotope record covers the **Holocene**, the warm period of roughly the last 12 000 years. In the last millennium it shows four well-known grand minima: Oort, Wolf, Spörer and Maunder. Over the whole Holocene about 30 have been identified. They come in two broad kinds, some lasting 40 to 70 years like the Maunder minimum, others 100 to 140 years like the Spörer minimum. Together they fill about one sixth of the time.

The numbers can be checked against each other: one sixth of $12\,000$ years is 2000 years, and divided among 30 events this gives 67 years each, inside the range of durations. Other counts differ, since the threshold for a grand minimum is a matter of choice: one finds 18 in the last 8000 years.

At the other extreme are **grand maxima**, runs of strong cycles, which take up about a tenth of the time. The second half of the twentieth century belongs to one of them. It was rare but not unique.

Longer rhythms have been claimed as well: the *Gleissberg* variation of 60 to 140 years, the *Suess* or *de Vries* cycle near 210 years, and the *Hallstatt* cycle of 2000 to 2400 years. None is a clock like the 11-year cycle. They come and go, are barely significant statistically, and may partly be the signature of chance.

## What happens to the Sun during a grand minimum

The magnetic cycle seems to weaken but not to stop. Beryllium-10 shows a faint cyclic variation through the Maunder minimum, although in the carbon-14 record most cycles inside grand minima cannot be resolved reliably. The usual reading is that the field continued to reverse but was mostly too weak to make spots.

Models of the solar dynamo produce such episodes in two ways. In one, chance matters: the polar field that seeds the next cycle is built from a limited number of tilted sunspot pairs, and an unlucky run of them can starve the following cycles. In the other, the magnetic field reacts back on the flows that create it. The two can act together, and at present neither the beginning nor the end of a grand minimum can be predicted reliably.

## Did it change the climate?

The Maunder minimum fell within the *Little Ice Age*, a time of cool climate that is best documented around the North Atlantic. The overlap invites a simple story, so it is worth estimating the size of the effect.

Suppose the Sun's output fell by 0.12 percent, the value assumed in one climate study of a future event of Maunder type. With a solar irradiance of $1361\unit{W/m^2}$ this is $1.6\unit{W/m^2}$. Spread over the whole sphere (a factor of 4) and reduced by the 30 percent that is reflected, as in [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md),

$$
\Delta F=\frac{0.0012\times1361\times0.7}{4}=0.29\unit{W/m^2}.
$$

If the surface responds by about $0.5\unit{K}$ for each $\mathrm{W/m^2}$, a round illustrative value, the cooling is $0.14\unit{K}$. The full climate model in that study gave $0.13\unit{K}$. This is real but small, a few tenths of a degree at most, and far less than the warming expected from greenhouse gases in this century.

Regional effects may be larger. Ultraviolet light varies by a greater fraction than the total, it heats the ozone layer, and the changed winds aloft can shift winter weather over Europe. The strength of this pathway is still debated. Volcanic eruptions also cooled those centuries and are thought to be the main cause, so the Sun was at most one contributor among several.

## Common misconceptions

**"There were no sunspots at all."** A few were recorded, enough to show the lopsided hemispheres.

**"The Maunder minimum caused the Little Ice Age."** The cool period, roughly 1300 to 1850, began earlier and ended later than the sunspot minimum, and the estimated solar effect is a fraction of a degree.

**"More cosmogenic isotopes mean a more active Sun."** The opposite is true, because an active Sun shields the Earth.

## Connections

The page extends the [solar cycle](solar-cycle.md) from centuries to millennia. How much the Sun's light really changes is the subject of [solar irradiance variation](solar-irradiance-variation.md), and the machinery that can falter is described in [the solar dynamo](solar-dynamo.md), for which grand minima are one of the hardest tests.
