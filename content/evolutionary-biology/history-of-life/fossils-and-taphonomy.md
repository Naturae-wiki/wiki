---
id: evolutionary-biology/history-of-life/fossils-and-taphonomy
title: "Fossils and taphonomy"
summary: "How remains become fossils, which organisms and places are favoured, and the biases this leaves in the record."
prerequisites: [evolutionary-biology/history-of-life/geological-time-scale]
tags: [fossils, taphonomy, fossil-record, sampling-bias, palaeontology]
aliases: [Fossili e fossilizzazione, Tafonomia]
references:
  - title: "Taphonomy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Taphonomy
    license: CC-BY-SA-4.0
    note: "Checked: term and its origin (Efremov, 1940), the two phases, hard-part bias, share of soft-bodied organisms, time averaging, decay-resistant polymers."
  - title: "Extinction event"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Extinction_event
    license: CC-BY-SA-4.0
    note: "Checked: the Signor-Lipps effect, its 1982 paper and its consequence for the apparent speed of extinctions."
  - title: "Biology 2e, Chordates"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66588/index.cnxml
    license: CC-BY-4.0
    note: "Checked: Pikaia, a well-preserved early chordate from the Burgess Shale of Canada, more than 500 million years old."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A fossil is a preserved trace of past life: a shell, a bone, a leaf turned to a film of carbon, a footprint. Most organisms leave none. They are eaten, rot or dissolve, and their atoms go back into circulation. The fossil record is therefore a sample of past life, and not a random one. **Taphonomy** is the study of what happens to remains between death and discovery. Its practical use is to tell which features of the record come from the history of life and which come from the way the sample was taken.

## From death to fossil

The Soviet scientist Ivan Efremov introduced the term in 1940, from the Greek for "burial" and "law". The process has two phases, followed by a third filter of a different kind.

1. **Biostratinomy**, from death to final burial. Scavengers and microbes remove soft tissue, joints come apart, and currents carry, sort and break what is left. Rapid burial shortens this phase, which is why settling mud or volcanic ash is favourable.
2. **Diagenesis**, after burial. Water moving through the sediment may dissolve the remains, fill their pores with new mineral (permineralisation) or replace the original mineral with another. A shell that dissolves can leave a hollow **mould**; if the hollow is later filled, the filling is a **cast**. Plant tissue under pressure may lose its volatile components and remain as a carbon film.
3. **Exposure and collection.** The rock must escape destruction by erosion, heat or subduction, come to the surface where someone can reach it, and be searched by a person who recognises the fossil.

**Trace fossils**, such as burrows, tracks and droppings, record behaviour. One animal can leave thousands of tracks but only one skeleton, and it is often impossible to say which species made a given trace.

The filters act in succession, so their probabilities multiply. If $p_1$ is the probability of passing the first filter, $p_2$ that of passing the second for remains that passed the first, and so on, then

$$
p = p_1\, p_2\, p_3 \cdots
$$

With invented but instructive values, $p = 0.4 \times 0.05 \times 0.3 \times 0.1 = 0.0006$: six individuals in ten thousand, though no single step looks hopeless. The product also shows that doubling any one factor doubles the final number of fossils. A bed rich in shells may mean many animals, or merely good burial.

## Which organisms and places are favoured

- **Hard parts.** Mineralised shells, bones and teeth resist decay far better than muscle or skin. Soft-bodied organisms may make up from 30 % to all of a living community, yet most fossil assemblages preserve none of them. Some organic polymers also resist decay, among them lignin in wood and sporopollenin in the walls of pollen and spores.
- **Places where sediment accumulates.** Shallow seas, lakes, deltas and floodplains bury remains. Mountains and other eroding uplands seldom do, so their inhabitants are poorly known.
- **Abundant, widespread species that last a long time.** More individuals over more places and more time give more chances of preservation. Rare species with a small range are easily missed.
- **Animals that moult.** An arthropod sheds several skeletons in its life, and each can become a fossil. Counting the pieces overestimates the number of individuals.
- **Younger rocks.** Older rocks have had more time to be eroded, buried deeply or altered.

Exceptions to the first rule are precious. A deposit with exceptional preservation is called a **Konservat-Lagerstätte** (German for "conservation deposit"). The Burgess Shale of Canada, more than 500 million years old, preserves soft-bodied animals such as *Pikaia*, an early chordate that an ordinary shelly deposit would hardly have recorded. Low oxygen helps by keeping scavengers away, but it does not stop decay, because many microbes live without oxygen. Quick burial and early mineral growth around or within the tissues matter too.

## How a short sample shifts dates

Suppose a species lives for a time $T$ and leaves findable fossils at random moments, at a constant mean rate $r$ (finds per million years). Divide $T$ into $n$ short intervals. Each contains a find with probability $rT/n$, so the probability that all are empty is

$$
P(\text{no fossil}) = \lim_{n\to\infty}\left(1-\frac{rT}{n}\right)^n = e^{-rT}
$$

The exponent is a pure number: finds per million years times millions of years. A species lasting $3\unit{Myr}$ with $r = 0.2\unit{Myr^{-1}}$ is found at all with probability $1-e^{-0.6} = 0.45$. More than half of such species would remain unknown.

The same reasoning, run backwards from the extinction, gives the probability that the last find is older than the true end by more than a time $g$: it is $e^{-rg}$ (for a species that lived much longer than $g$). The mean gap is

$$
\langle g\rangle = \int_0^\infty e^{-rg}\,\dd g = \frac{1}{r}
$$

With $r = 5\unit{Myr^{-1}}$ the mean gap is $0.2\unit{Myr}$; with $r = 0.5\unit{Myr^{-1}}$ it is $2\unit{Myr}$. Now let many species, common and rare, die out at one instant. Their last fossils are spread over the millions of years *before* that instant, and a sudden extinction looks gradual. This is the **Signor–Lipps effect**, named after the authors of a 1982 paper. First appearances are shifted in the opposite direction: the oldest known fossil is younger than the origin of its lineage.

![Simulated finds of ten species that all die out at the same instant, the vertical line on the right. Each row is a species, with its mean rate of finds on the left; ticks are finds, the large dot is the last one, and the dashed line is the unrecorded end of its history, with its length in Myr on the right. On the whole, the rarer the fossils, the earlier the species seems to vanish.](../../../figures/evolutionary-biology/history-of-life/signor-lipps-effect.svg)

## Worked example: when did the species really die out?

A shelled animal has $n = 12$ separate fossil horizons above a well-dated first appearance, and the highest lies $x = 6.0\unit{Myr}$ after it. Assume that the finds are scattered uniformly over the true duration $\theta$. The highest find lies below $x$ only if all $n$ do, so

$$
P(\text{highest} \le x) = \left(\frac{x}{\theta}\right)^n
$$

Differentiating gives the density $n x^{n-1}/\theta^n$, and the mean position of the highest find is

$$
\int_0^\theta x\,\frac{n x^{n-1}}{\theta^n}\,\dd x = \frac{n}{n+1}\,\theta
$$

The unbiased estimate is therefore $\theta = x(n+1)/n = 6.0 \times 13/12 = 6.5\unit{Myr}$. For a 95 % upper limit, find the $\theta$ for which a highest find as low as this has probability $0.05$:

$$
\theta_{95} = x\,(0.05)^{-1/n} = 6.0 \times (0.05)^{-1/12} = 7.7\unit{Myr}
$$

An extinction $1.5\unit{Myr}$ after the last fossil is compatible with these data; one $3\unit{Myr}$ after it is hard to reconcile with them. With only three horizons the limit would be $16\unit{Myr}$.

**Check.** As $n\to\infty$ both formulas give $\theta = x$: with dense sampling the last fossil marks the extinction. In 200,000 simulated species with twelve random finds each, the 95 % limit covered the true duration in 95.0 % of cases.

## Limits and common mistakes

- **"No fossils means it was not there."** Absence is informative only where similar organisms, equally easy to preserve, are found in the same rocks.
- **"The oldest fossil is the ancestor, or the date of origin."** It gives a minimum age for the group, provided that it is correctly identified and dated.
- **"One bed is one community."** Slow burial mixes remains of successive generations. This **time averaging** can put side by side shells that lived centuries or millennia apart.
- **"The record is too poor to use."** Its biases can be measured and modelled, and comparisons among similar organisms in similar rocks remain sound. Good shelly records are used to correlate strata around the world.
- **Constant sampling is an assumption.** Real finds cluster in favourable layers. If sea level falls and deposition stops, many species seem to vanish together at the gap even though none died out then. The formulas above do not detect this; the geology of the section must.

## Connections

This page builds on the [geological time scale](geological-time-scale.md), which supplies the order and the ages of the rocks. The gap before the last fossil returns in *mass extinctions*, where the question is whether species vanished together, and the gap after the true origin matters in the *Cambrian explosion*, where part of the apparent suddenness may come from the spread of mineralised skeletons. The *colonisation of land*, the *origin of birds* and *human evolution* all rest on records shaped by the same filters.
