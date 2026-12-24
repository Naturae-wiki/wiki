---
id: ecology/species-interactions/ecological-niche
title: "Ecological niche"
summary: "The conditions and resources a species needs, the fundamental and realised niche, and how similar species share resources."
prerequisites: [ecology/populations/scope-of-ecology]
tags: [ecology, niche, competition, resource-partitioning, coexistence]
aliases: [nicchia ecologica, nicchia fondamentale e nicchia realizzata, ripartizione delle risorse]
references:
  - title: "Ecological niche"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ecological_niche"
    license: "CC-BY-SA-4.0"
    note: "Grinnell 1917, Elton 1927, Hutchinson 1957; fundamental and realised niche; barnacles of Cumbrae; anoles; breadth, overlap and caveats on competition."
  - title: "Biology 2e, Community Ecology"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66698/index.cnxml"
    license: "CC-BY-4.0"
    note: "Competitive exclusion with Paramecium aurelia and P. caudatum; resource partitioning by resource, place or time."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A species' **ecological niche** is the set of conditions and resources with which its populations can maintain themselves. The habitat is an address, a place on a map; the niche is a list of requirements. A map says that a barnacle lives on a certain rock. Its niche says how long it can stand being dry, how warm it may get, how much food must drift past, and it therefore also says on which other rocks the barnacle could live.

The word has carried several meanings. Joseph Grinnell, writing in 1917 about the California thrasher, stressed the habitat a species is suited to. Charles Elton, in 1927, stressed its place among other species, its food and its enemies. In 1957 G. Evelyn Hutchinson gave the version used most today, which can be stated exactly.

## The niche as a region in a space of conditions

Take every environmental variable that matters to the species and give each its own axis: temperature, salinity, prey size and so on. A place at a given time is then one point of this space. Hutchinson's niche is the region of points where the species can persist, an *$n$-dimensional hypervolume* if there are $n$ axes.

"Can persist" needs a definition. For each point, consider the **per-capita growth rate** $r$ of a small population: births minus deaths per individual per year, counting no migrants. If $r > 0$ a small population grows; if $r < 0$ it dwindles. The niche is the set of points where $r \ge 0$, and its edge is where $r = 0$.

The axes are of two kinds. A **condition**, such as temperature or pH, affects an organism without being used up by it. A **resource**, such as light, nitrate, seeds or nest holes, is consumed or occupied, so that one individual leaves less for another. Organisms compete for resources; nobody competes for a temperature, although they may compete for the warm places.

## Fundamental and realised niche

The **fundamental niche** is the region where the species could persist in the absence of competitors, predators and other antagonists. The **realised niche** is the part it can hold when they are there. Antagonists lower $r$, so points where $r$ was only just positive are lost: the realised niche is then smaller than the fundamental one, and lies inside it.

A classic case is a barnacle, *Chthamalus stellatus*, on the shore of the Isle of Cumbrae in Scotland. It occupies a band high on the rocks. Its upper limit is set by drying out at low tide, a condition. Lower down another barnacle, *Balanus balanoides* (now *Semibalanus balanoides*), crowds it. When Joseph Connell removed *Balanus*, *Chthamalus* extended its range downwards. The lower shore was therefore within its fundamental niche, but largely outside the realised one. Only an experiment could show this: the map of where *Chthamalus* lives cannot tell "it cannot live there" from "it is kept out".

## A worked example: finding the edges

Consider an imaginary insect whose birth rate depends on temperature $T$ along a bell curve, while its death rate is constant:

$$
r(T) = b_0\, e^{-(T - T_0)^2/2s^2} - m ,
$$

with $b_0 = 0.6$ per year (highest birth rate), $T_0 = 18\ \mathrm{^\circ C}$ (best temperature), $s = 5\ \mathrm{^\circ C}$ (width of the curve) and $m = 0.2$ per year (death rate). At the edge $r = 0$, so

$$
e^{-(T - T_0)^2/2s^2} = \frac{m}{b_0}
\quad\Rightarrow\quad
\frac{(T - T_0)^2}{2 s^2} = \ln\frac{b_0}{m}
\quad\Rightarrow\quad
T = T_0 \pm s\sqrt{2 \ln\frac{b_0}{m}} .
$$

With $b_0/m = 3$ the square root is $\sqrt{2 \ln 3} = 1.48$, and $T = 18 \pm 7.4\ \mathrm{^\circ C}$: the fundamental niche runs from $10.6$ to $25.4\ \mathrm{^\circ C}$, about $14.8\ \mathrm{^\circ C}$ wide.

Now add a competitor that does best in warmth and takes $0.3\, e^{-(T-26)^2/32}$ per year from $r$ ($T$ in $\mathrm{^\circ C}$). At $24\ \mathrm{^\circ C}$ the insect alone has $r = +0.09$ per year; the competitor subtracts $0.26$, leaving $r = -0.17$, and the population dies out. Solving $r = 0$ numerically gives a realised niche from $10.6$ to $22.5\ \mathrm{^\circ C}$. The cold edge has hardly moved, because the competitor is almost absent there; $2.9\ \mathrm{^\circ C}$ have been lost at the warm edge.

![Top: growth rate per individual against temperature for the imaginary insect of the example, alone (solid) and with a warm-loving competitor (dashed). The bars below the zero line mark where each curve is positive: the fundamental niche, 10.6 to 25.4 °C, and the realised niche, 10.6 to 22.5 °C. Bottom: use of seeds of different sizes by two species whose curves have width w = 1 mm and centres d = 2 mm apart; both species use the shaded sizes.](../../../figures/ecology/species-interactions/niche-edges-and-overlap.svg)

**Check.** If the best birth rate only just equals the death rate, $b_0 = m$, the logarithm is zero and the niche shrinks to the single temperature $T_0$. If $b_0 < m$ there is no solution: the species cannot persist at any temperature. A species that is well fed on another axis has a larger $b_0$, and tolerates a wider range of temperatures. So the axes interact, and limits measured one at a time do not simply combine into a box.

## Sharing resources

What if two species need the same thing? Grown separately in the laboratory, *Paramecium aurelia* and *P. caudatum* both thrive. Grown together on the same food, *P. aurelia* survives and *P. caudatum* disappears. The **competitive exclusion principle** generalises this: two species limited by the same resources, in the same way, in a constant and uniform environment, cannot coexist indefinitely. The conditions matter as much as the conclusion, and in nature they often fail.

Similar species that do live together commonly differ in what they use, a pattern called **resource partitioning**. They may differ in the kind or size of food, in place, or in time. On Caribbean islands, many species of *Anolis* lizards eat mostly insects, but some hunt near the ground and others higher in the trees.

Partitioning along one axis can be measured. Let $u_1(x)$ and $u_2(x)$ describe how much two species use a resource of value $x$, say a seed size, as bell curves of equal height and width $w$ with centres $0$ and $d$. An index of **niche overlap** compares the use they share with the use one species shares with itself:

$$
\alpha = \frac{\int u_1 u_2 \,\dd x}{\int u_1^2 \,\dd x},
\qquad u_1 = e^{-x^2/2w^2}, \quad u_2 = e^{-(x-d)^2/2w^2} .
$$

To evaluate it, complete the square in the exponent of the product:

$$
x^2 + (x-d)^2 = 2\left(x - \tfrac{d}{2}\right)^2 + \tfrac{d^2}{2}
\quad\Rightarrow\quad
u_1 u_2 = e^{-d^2/4w^2}\, e^{-(x - d/2)^2/w^2} .
$$

The last factor is the curve $u_1^2 = e^{-x^2/w^2}$ moved sideways by $d/2$, so it has the same integral, which cancels:

$$
\alpha = e^{-d^2/4w^2} .
$$

For seed curves of width $w = 1.0\ \mathrm{mm}$ centred on $4.0$ and $6.0\ \mathrm{mm}$, $d/w = 2$ and $\alpha = e^{-1} = 0.37$. With centres $1.0\ \mathrm{mm}$ apart, $\alpha = 0.78$; at $3.0\ \mathrm{mm}$, $\alpha = 0.11$. The limits are right: $\alpha = 1$ for identical curves and $\alpha \to 0$ for curves far apart. (The shaded area in the figure shows where both feed; it is a different measure and is not equal to $\alpha$.)

A second axis separates species further. If the two also feed at different heights, with $d/w = 1$ there, and height and seed size are chosen independently, the overlaps multiply: $0.37 \times 0.78 = 0.29$. Species that look alike on one axis may be well separated on another that nobody measured.

## Common mistakes and limits

- **Overlap is not competition.** Two species may use the same resource without harm if it is not in short supply. A small overlap may even be the outcome of strong competition in the past. The index $\alpha$ describes use; only under extra assumptions does it measure the effect of one species on another.
- **Partitioning does not prove a history of competition.** Species may have differed before they met. Experiments that remove one of them are more convincing than a difference alone.
- **Presence is not proof of a niche.** A population with $r < 0$ can last on immigrants from better places (a *sink* population). Conversely, a species may be absent from suitable places because it has never reached them, which is why introduced species can thrive far from home.
- **The realised niche is not always the smaller.** Other species can help as well as harm. A plant that depends on a fungal partner in poor soil persists with it where it would fail alone.
- **A niche is not an empty slot waiting to be filled.** It is a property of a species, and organisms alter their surroundings, as beavers do by damming streams. Niches also vary between populations and can evolve.
- **No one measures every axis.** In practice a niche is described along a few variables chosen by the ecologist, and the hypervolume remains an idea that guides which to choose.

## Connections

The definition through $r$ joins two levels of the [scope of ecology](../populations/scope-of-ecology.md): the tolerances of organisms and the growth of populations. *Interspecific competition* puts competition coefficients into equations for two populations and finds when both persist. *Invasive species* and *climate change and species* both use the niche to ask where a species could live, and meet the difficulty raised here: a map of present records shows the realised niche, further cut down by where the species has been able to arrive.
