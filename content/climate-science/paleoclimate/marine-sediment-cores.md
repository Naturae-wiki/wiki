---
id: climate-science/paleoclimate/marine-sediment-cores
title: "Marine sediment cores and foraminifera"
summary: "Benthic and planktonic foraminifera, the benthic oxygen isotope stack, and other ocean sediment proxies."
prerequisites: [climate-science/paleoclimate/stable-isotopes-in-paleoclimate, oceanography/seafloor/biogenous-oozes-and-carbonate-compensation]
tags: [paleoclimate, foraminifera, oxygen-isotopes, marine-sediments]
aliases: [carote di sedimenti marini, foraminiferi, stadi isotopici marini]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Δ18O"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/%CE%9418O"
    license: "CC-BY-SA-4.0"
    note: "Epstein et al. (1953): 0.22 per mil per degree and the quadratic temperature equation; the 2005 stack of 57 benthic records, orbitally tuned; about -30 per mil in ice cores."
  - title: "Marine isotope stages"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Marine_isotope_stages"
    license: "CC-BY-SA-4.0"
    note: "Even stages cold, odd warm; start dates of the stages in the LR04 stack used in the figure; roles of Emiliani and Shackleton; magnetic reversal in stage 19."
  - title: "Foraminifera"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Foraminifera"
    license: "CC-BY-SA-4.0"
    note: "Benthic and planktonic habits, size and composition of the tests, fossil record from deep-sea drilling, isotope and trace element proxies."
  - title: "Marine sediment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Marine_sediment"
    license: "CC-BY-SA-4.0"
    note: "Accumulation rates: about 1 cm per thousand years for biogenous oozes and 1 mm per thousand years for deep-sea clay; dissolution of carbonate at depth."
  - title: "Deglaciation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Deglaciation"
    license: "CC-BY-SA-4.0"
    note: "Deep-sea warming of about 1-2 degrees in the last deglaciation, compared with the worked example."
  - title: "Ocean"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean"
    license: "CC-BY-SA-4.0"
    note: "Average depth 3688 m; range of deep-water temperatures, -2 to 5 degrees."
---

The floor of the deep ocean collects a slow, almost uninterrupted rain of particles: clay, dust, and the shells of tiny organisms. Each layer buries the one before it, so a tube pushed or drilled into the mud brings up a column in which depth means age. The most informative grains in it are often the shells of foraminifera, single-celled organisms that build chambers of calcium carbonate out of the water around them. Their chemistry keeps a trace of how warm that water was and of how much water was missing from the ocean because it was locked up in ice sheets. From such shells came the reference curve of the ice ages, against which many other records are compared.

## Foraminifera: two habitats, two signals

**Foraminifera** are marine protists, usually less than 1 mm across, that commonly secrete a shell called a **test**. Many species have tests of calcite. The two ways of life matter for climate work:

- **planktonic** species float in the upper ocean, at depths that depend on the species, and record near-surface conditions;
- **benthic** species live on or within the seafloor sediment and record the deep water.

Deep water today lies between about $-2$ and $5\,^\circ\mathrm{C}$ in the open ocean, and it varies much less from place to place than surface water does. A benthic record is therefore the better one for a global signal, while a planktonic record from the same core tells about the local surface. Species assemblages carry information of their own, because each species prefers a certain range of temperature, salinity and food supply.

Preservation sets a limit. In deep, corrosive water calcite dissolves, as explained in [biogenous oozes and carbonate compensation](../../oceanography/seafloor/biogenous-oozes-and-carbonate-compensation.md), so cores for foraminiferal work are taken from ridges and slopes above the compensation depth rather than from the abyssal plains.

## What the oxygen isotopes record

The isotopic composition of a sample is written as $\delta^{18}\mathrm{O}$, the deviation of its $^{18}\mathrm{O}/^{16}\mathrm{O}$ ratio from a standard, in parts per thousand (‰); see [stable isotopes in paleoclimate](stable-isotopes-in-paleoclimate.md). Two effects raise the value in the shell during an ice age.

**Temperature.** Calcite takes up relatively more $^{18}\mathrm{O}$ when it forms in colder water. A calibration published in 1953, fitted between 9 and $29\,^\circ\mathrm{C}$, is

$$
T = 16.5 - 4.3\,\delta + 0.14\,\delta^2 ,
$$

with $T$ in $^\circ\mathrm{C}$ and $\delta$ the shell value, for water of fixed composition. Near $\delta=0$ the slope is $-4.3\,^\circ\mathrm{C}$ per ‰, so cooling by $1\,^\circ\mathrm{C}$ raises the shell value by about $1/4.3\approx0.23$‰; the usual round figure is $b=0.22$‰ per degree. Using it for deep water, colder than $9\,^\circ\mathrm{C}$, is an extrapolation.

**Ice volume.** Evaporation and rain-out leave polar snow poor in $^{18}\mathrm{O}$, with $\delta$ near $-30$‰ or below. An ice sheet therefore removes light oxygen from the sea and leaves the remaining water heavier. Let the ocean have depth $D$ and, before the ice grows, composition $\delta_0$. Ice equivalent to a water layer $h$ is then stored on land with mean composition $\delta_i$. If the total of oxygen isotopes is conserved and mixing is complete,

$$
D\,\delta_0 = (D-h)\,(\delta_0+\Delta\delta_w) + h\,\delta_i .
$$

Subtracting $(D-h)\delta_0$ from both sides gives $h\,\delta_0=(D-h)\,\Delta\delta_w+h\,\delta_i$, hence

$$
\Delta\delta_w = \frac{h}{D-h}\,(\delta_0-\delta_i) .
$$

(This treats $\delta$ as additive, which is accurate because $^{18}\mathrm{O}$ is rare.) The shell records the sum of the two effects,

$$
\Delta\delta_c = \Delta\delta_w - b\,\Delta T .
$$

One measurement cannot separate them. Cesare Emiliani, who pioneered the use of the method on deep-sea cores in the 1950s, read the cycles mainly as temperature; in 1967 Nicholas Shackleton argued that ice volume dominates, which is now the accepted view for the large glacial cycles.

## Worked example: ice or cold?

Sea level at the Last Glacial Maximum was about $h=125\unit{m}$ lower than today, and the mean ocean depth is $D=3688\unit{m}$. With $\delta_0=0$ and $\delta_i=-30$‰,

$$
\Delta\delta_w = \frac{125}{3563}\times 30 \approx 1.05 ,
$$

in ‰; with $\delta_i=-40$‰ the result is $1.40$‰. The mean composition of the vanished ice is thus a real source of uncertainty.

Suppose a benthic record shows a glacial value $1.7$‰ above the modern one (a round number chosen for illustration). Reading it as temperature alone gives $\Delta T=-1.7/0.22\approx-7.7\,^\circ\mathrm{C}$. For deep water that is now at $2\,^\circ\mathrm{C}$ this would mean about $-6\,^\circ\mathrm{C}$, well below the freezing point of seawater, close to $-2\,^\circ\mathrm{C}$ at the surface. Subtracting the ice effect of $1.05$‰ first leaves $0.65$‰, a cooling of $3.0\,^\circ\mathrm{C}$ and water at about $-1\,^\circ\mathrm{C}$: cold, but possible. With the larger ice effect of $1.40$‰ the cooling is only $1.4\,^\circ\mathrm{C}$. So ice supplies between 60 and 80% of the signal in this example, and the remaining temperature change is of the same order as the deep-sea warming of 1 to $2\,^\circ\mathrm{C}$ reconstructed for the last deglaciation.

To separate the two effects in practice, a second thermometer that does not depend on ice volume is measured on the same shells. The usual one is the magnesium to calcium ratio, which rises with temperature.

## Stages, stacks and dating

The wiggles are numbered backwards from the present as **marine isotope stages** (MIS). Odd numbers are warm, with low $\delta^{18}\mathrm{O}$, and even numbers are cold; stage 3, a milder part of the last glacial period, is an exception to a strict reading of "odd means interglacial". Over 100 stages have been identified.

Any single core has gaps, noise and local effects. A **stack** averages many records after aligning them. The one published by Lisiecki and Raymo in 2005, called LR04, combines benthic $\delta^{18}\mathrm{O}$ from 57 sites over about five million years. If the local disturbances were independent and of equal size, averaging would reduce them by $\sqrt{57}\approx7.5$, while the common signal survives.

Radiocarbon dates the most recent part. Further back there are magnetic reversals, such as the Brunhes-Matuyama reversal in stage 19, about 780,000 years ago ([magnetostratigraphy](../../geology/stratigraphy-and-dating/magnetostratigraphy.md)). That reversal found 15.6 m down a core would imply a mean accumulation of $1560\unit{cm}/780\unit{kyr}=2.0\unit{cm}$ per thousand years. Between such points the age scale of LR04 is **orbitally tuned**: adjusted so that the cycles line up with an ice model driven by [Milankovitch cycles](milankovitch-cycles.md). Tuning gives fine detail, but a tuned record cannot by itself prove that orbits drive climate, since that was assumed.

![(a) Marine isotope stages of the last 500,000 years, from the start dates of the LR04 stack: odd, warm stages in red and even, cold stages in blue. (b) Fraction of a cycle's amplitude that survives burrowing in a mixed layer of 10 cm, for three accumulation rates $w$, from the mixing formula in the text.](../../../figures/climate-science/paleoclimate/isotope-stages-and-bioturbation.svg)

## How much detail survives

Biogenous oozes accumulate at about 1 cm per thousand years, so 10 m of core can span a million years. Before burial, however, animals stir the top of the mud. Treat this as a well-mixed layer of thickness $L$ fed at accumulation rate $w$. The layer's composition $C$ obeys $L\,\dd C/\dd t = w\,(C_\text{in}-C)$, a low-pass filter with time constant $\tau=L/w$. For an input cycle of period $P$ the surviving fraction of the amplitude is

$$
A = \frac{1}{\sqrt{1+(2\pi\tau/P)^2}} .
$$

Take $L=10\unit{cm}$ as an assumed typical value. At $w=1$ cm per thousand years, $\tau$ is 10,000 years: a 100,000-year cycle keeps 85% of its amplitude, but a 23,000-year cycle keeps 34%. At 5 cm per thousand years the second figure rises to 88%. Rapidly accumulating sites are thus sought out for fast events.

## Other messages in the mud, and common mistakes

Carbon isotopes in the same shells follow the carbon cycle and the paths of deep water; trace elements such as boron and strontium bear on ocean chemistry and weathering; organic molecules from algae (alkenones) give a surface temperature; coarse sand far from land marks melting icebergs. No single proxy is free of side effects, which is why [paleoclimate proxies](paleoclimate-proxies.md) are used in combination.

- **Reading benthic $\delta^{18}\mathrm{O}$ as a thermometer.** It mixes ice volume and deep-water temperature.
- **Confusing the sign with that of ice cores.** Cold periods give *higher* values in marine shells and *lower* values in polar ice ([ice cores](ice-cores.md)); the distillation of water vapour that depletes the ice in $^{18}\mathrm{O}$ also enriches the sea, and colder water adds to the shell value.
- **Quoting stage boundaries as exact.** The LR04 start of stage 1 is 14,000 years ago, whereas the accepted start of the Holocene is 11,700 years ago.

The stack is the backbone of the page on [glacial-interglacial cycles](glacial-interglacial-cycles.md).
