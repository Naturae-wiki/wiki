---
id: geology/earth-history/snowball-earth
title: "Snowball Earth"
summary: "Evidence for near-global glaciations in the Cryogenian, cap carbonates, the ice-albedo runaway and how Earth escaped."
prerequisites: [geology/earth-history/proterozoic-eon]
tags: [earth-history, glaciation, cryogenian, paleoclimate, ice-albedo-feedback]
aliases: [Terra a palla di neve, glaciazioni criogeniane]
references:
  - title: Snowball Earth
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Snowball_Earth
    license: CC-BY-SA-4.0
    note: "Checked: glaciation dates, Harland, Budyko, Kirschvink and Hoffman, Elatina, iron formations, cap carbonates, 25-30 degree limit, 350 times CO2 in 4-30 Myr, objections."
  - title: Cryogenian
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cryogenian
    license: CC-BY-SA-4.0
    note: "Checked: period 720-635 Ma, base fixed by age, Sturtian about 717-660 Ma, Marinoan end near 632-635 Ma, warm interval between the two."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In several places on Earth, rocks that only ice could have made lie on rocks from warm, shallow seas, and are covered in turn by limestone. Magnetic minerals in some of them say that they formed near the equator, at sea level. If glaciers reached the sea in the tropics, where could there have been no ice? The **Snowball Earth** hypothesis answers: perhaps nowhere, or almost nowhere. It holds that the planet froze over, entirely or nearly, at least twice between 720 and 635 Ma, stayed frozen for millions of years, and then thawed quickly into a hothouse. The severity of these ice ages is widely accepted. Whether the ocean froze completely is not settled.

## The two glaciations

The glaciations belong to the **Cryogenian** period of the [Proterozoic eon](proterozoic-eon.md), 720 to 635 Ma.

- The **Sturtian** lasted from about 717 to 660 Ma, or 57 million years.
- The **Marinoan** began near 650 Ma, a poorly known date, and ended near 635 Ma.

Between them lay a warm interval. Both names come from South Australia. A possible older global glaciation, among the Huronian ice ages more than 2.2 billion years ago, is more contested. The later Gaskiers glaciation, in the Ediacaran, lasted some 350 thousand years and is not thought to have been global.

W. Brian Harland argued in 1964, from magnetic measurements, that glacial rocks of this age formed in the tropics. In the same decade the climatologist Mikhail Budyko showed that a planet could freeze by runaway, but thought it had never happened, because his model offered no way out. In 1992 Joseph Kirschvink coined the name and proposed the exit, and in 1998 Paul Hoffman and colleagues joined the pieces using rocks from Namibia.

## The evidence

**Glacial deposits.** Diamictite is a rock with stones of all sizes scattered in mud. If the stones are scratched, or if large ones have dropped into finely layered sediment as though from floating ice, glaciers are the likely cause. Each sign alone can mislead: debris flows also make diamictite.

**Low latitude.** Sediment can lock in the direction of the magnetic field as it settles. For a dipole field the inclination $I$ below the horizontal depends on the latitude $\lambda$ through

$$
\tan I = 2\tan\lambda,
$$

derived in [geomagnetism](../../geophysics/solid-earth/geomagnetism.md). A deposit formed at $\lambda = 10^\circ$ should show $I = 19^\circ$; one at $25^\circ$ should show $43^\circ$. The Elatina Formation of South Australia, of Marinoan age, is the best-tested low-latitude case.

**Iron.** [Banded iron formations](banded-iron-formations.md) had become scarce a billion years earlier. They reappear with Cryogenian glacial rocks, as expected if an ice lid kept oxygen out of the sea and let dissolved iron build up. Isolated basins without oxygen could do the same.

**Cap carbonates.** Limestone or dolomite, metres to tens of metres thick, often rests sharply on the glacial beds, even in successions with no other carbonate. Its carbon is unusually poor in $\mathrm{^{13}C}$, with $\delta^{13}\mathrm{C}$ near $-5$ parts per thousand, close to volcanic carbon.

## Freezing: the ice-albedo runaway

Ice reflects much more sunlight than sea or land. If cooling lets ice spread, less sunlight is absorbed and the cooling grows: this is the [ice-albedo feedback](../../climate-science/feedbacks-and-sensitivity/ice-albedo-feedback.md). In models, once ice comes within about $25^\circ$ to $30^\circ$ of the equator the runaway completes itself. The geometry helps to see why. The fraction of a sphere lying poleward of latitude $\lambda$ in both hemispheres is $1 - \sin\lambda$, so at $30^\circ$ ice already covers half the planet, and what remains is the sunnier half.

A one-box model shows the logic. The planet absorbs $\frac14S(1-\alpha)$ per square metre and emits $\varepsilon\sigma T^4$, where $S$ is the solar constant, $\alpha$ the albedo, $T$ the mean surface temperature, $\sigma$ the Stefan-Boltzmann constant and $\varepsilon$ an effective emissivity that falls as the greenhouse effect strengthens. [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md) gives today's values, $S = 1366\unit{W/m^2}$ and $\alpha = 0.30$; with $T = 288\unit{K}$ they imply $\varepsilon = 0.613$. The Cryogenian Sun was about 6% fainter, so take $S = 1284\unit{W/m^2}$. Assume $\alpha = 0.30$ above $5\unit{^\circ C}$ and $\alpha = 0.60$ for a frozen planet below $-10\unit{^\circ C}$, with a straight line between. Then

$$
T = \left[\frac{S(1-\alpha)}{4\varepsilon\sigma}\right]^{1/4}
$$

has a mild solution at $10\unit{^\circ C}$ *and* a frozen one at $-27\unit{^\circ C}$, with the same Sun and the same air. An intermediate solution near $0\unit{^\circ C}$ is unstable: a little colder, and the planet slides to the frozen state.

![Absorbed sunlight and emitted infrared against mean temperature in the one-box model of the text, whose albedo steps are assumed. Filled circles are stable balances and the open circle is unstable. With a stronger greenhouse (dashed) the frozen balance moves right until it reaches the square, where ice begins to melt; the climate then jumps to the hot balance at the diamond](../../../figures/geology/earth-history/snowball-equilibria.svg)

**What started it?** Most proposals involve a loss of greenhouse gas. During the break-up of Rodinia many continents lay in the tropics, where warm rain weathers rock fast, and fresh basalt from [large eruptions](../igneous-rocks-and-volcanism/hotspots-and-large-igneous-provinces.md) weathers faster still. [Chemical weathering](../weathering-and-sedimentary-rocks/chemical-weathering.md) of silicates removes carbon dioxide. Normally cooling slows weathering and so limits itself, but tropical land stays warm and wet until the ice is close. A loss of methane as oxygen rose is another suggestion.

## The escape

On a frozen planet rain nearly stops and ice covers the rocks, so weathering almost ceases. Volcanoes do not. Carbon dioxide builds up until the greenhouse effect overcomes the glare of the ice. One estimate puts the threshold near 350 times today's level, about 13% of the atmosphere, reached in 4 to 30 million years.

**A budget.** Today's air holds $1.77\times10^{20}\unit{mol}$ of gas. A quantity equal to 13% of that is $2.3\times10^{19}\unit{mol}$, or $1.0\times10^{18}\unit{kg}$ of $\mathrm{CO_2}$. To gather it in 4 million years needs a net $5.8\times10^{12}\unit{mol/yr}$ (0.25 billion tonnes a year); in 30 million years, $0.77\times10^{12}\unit{mol/yr}$. A Sturtian lasting 57 million years would need only $0.40\times10^{12}\unit{mol/yr}$. Its length is therefore a puzzle: outgassing was weak, or some carbon was still being removed.

**Does the greenhouse suffice?** In the model the thaw begins at $-10\unit{^\circ C}$, which requires cutting the emission at that temperature by $38\unit{W/m^2}$. At $3.71\unit{W/m^2}$ per doubling, a factor of 350 gives $3.71\log_2350 = 31\unit{W/m^2}$. The two are of the same size but not equal: taken literally, the model needs a factor of about 1300, not 350. The logarithmic rule is stretched far beyond its proper range here, so neither figure is precise.

Once dark water appears the feedback runs backwards. The ice may have gone in a few thousand years or less, and the model then jumps to about $30\unit{^\circ C}$, because the carbon dioxide is still there. Acid rain on ground-up rock would then wash calcium and alkalinity into the sea, and carbonate would precipitate as the cap.

## Snowball, slushball or neither

The main objections are concrete. Many glacial successions are thick and contain ripples and other signs of open water, which imply a working water cycle and ice that advanced and retreated. Photosynthetic organisms survived. Some climate models with a moving ocean do not freeze to the equator. The **slushball** and **waterbelt** versions keep a band of open tropical water. Supporters of the hard version reply that ice can flow on a frozen planet, and that thin ice, melt ponds and volcanic areas offered refuges. Other proposals reject global ice altogether, through a much greater tilt of the Earth's axis, for which evidence is scarce, or mountain glaciers on rifted highlands.

The cap carbonates are debated too. Some seem too thick for a brief thaw, and released methane may explain certain isotope values.

## Common mistakes

- **"The glacial rocks prove a frozen ocean."** They prove ice on land and at the coast, at certain places. The open ocean left little record.
- **"The Sun must have dimmed and brightened."** The two climates exist under the same sunlight.
- **"Deposits everywhere mean ice everywhere at once."** That needs precise dates, from [uranium-lead dating](../stratigraphy-and-dating/uranium-lead-dating.md) of volcanic ash.
- **Taking the one-box temperatures literally.** A real planet has latitudes, clouds and seasons; the model only shows that two stable states can exist.

## Connections

[Energy balance models](../../climate-science/feedbacks-and-sensitivity/energy-balance-models.md) add latitude to the box used here. [The long-term carbon cycle](../../climate-science/paleoclimate/long-term-carbon-cycle.md) explains the thermostat that failed and then rescued the planet. The large organisms of the Ediacaran appear after the last thaw, but a causal link remains a hypothesis.
