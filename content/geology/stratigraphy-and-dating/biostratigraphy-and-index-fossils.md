---
id: geology/stratigraphy-and-dating/biostratigraphy-and-index-fossils
title: "Biostratigraphy and index fossils"
summary: "Ordering and correlating rocks by their fossils, biozones, the qualities of a good index fossil and microfossil biostratigraphy."
prerequisites: [geology/stratigraphy-and-dating/principles-of-stratigraphy, evolutionary-biology/history-of-life/fossils-and-taphonomy]
tags: [biostratigraphy, index-fossils, biozone, microfossils, correlation]
aliases: ["biostratigrafia", "fossili guida", "biozona"]
references:
  - title: "Biostratigraphy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Biostratigraphy
    license: CC-BY-SA-4.0
    note: "Checked: faunal succession and William Smith, d'Orbigny's stages, Oppel's zones of 1856, qualities and groups of index fossils, Treptichnus pedum, criticism of the vole clock."
  - title: "Biozone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Biozone
    license: CC-BY-SA-4.0
    note: "Checked: types of biozone, biohorizon and biochron, first and last appearance, 33 Jurassic ammonite zones of Oppel against 60 today, incomplete ranges and the Signor-Lipps effect."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two layers of clay may look identical and differ in age by a hundred million years, while a limestone and a mudstone that look nothing alike may have formed in the same year on different parts of one sea floor. Rock type tells you about the place, not the time. Fossils do tell the time, because each species appears once, lives for a while and dies out for good. **Biostratigraphy** uses this one-way history to put layers in order and to match them between distant places, which is called correlation. It gives a *relative* age: older than, younger than, or roughly the same as.

## Faunal succession

Around 1800 the English surveyor William Smith noticed that layers which looked alike could be told apart by their fossils, and that the fossils followed one another in the same order wherever he looked. This is the **principle of faunal succession**. It rests on two steps.

1. In undisturbed sections, [superposition](principles-of-stratigraphy.md) gives the order of the layers, and so of the fossils in them.
2. If the same order is found again and again, a fossil of known position can date a layer on its own, even where the sequence is incomplete.

The method worked for decades before Darwin explained why it should. Evolution does not repeat a species after extinction, so the sequence cannot run backwards or start again.

Is this circular, dating rocks by fossils and fossils by rocks? No. The order was first established from superposition, without any theory of evolution, and it can be tested in every new section. The numbers in years come from elsewhere, mainly from [radiometric dating](radiometric-dating-principles.md) of volcanic ash beds between the fossil-bearing layers.

## What makes a good index fossil

An **index fossil** (also guide or zone fossil) identifies a narrow interval of time. The ideal species is

- **short-lived**, so that its presence means little uncertainty;
- **widespread**, so that distant sections can be compared;
- **independent of the type of sea floor**, as are swimmers and floaters, whose remains sink into every kind of sediment;
- **abundant and easily preserved**, with hard parts;
- **easy to recognise**, and distinct from its relatives.

Few species meet all these. *Lingula*-like brachiopods and nautiloids changed slowly and are poor clocks. Ammonites evolved fast, swam in open water and left distinctive shells. Different groups serve different times:

| Group | Main use |
|---|---|
| trilobites | Cambrian especially |
| graptolites | Ordovician and Silurian |
| conodonts | much of the Paleozoic, and the Triassic |
| ammonites | Mesozoic |
| planktonic foraminifera | Cretaceous and Cenozoic |
| pollen and spores | land deposits, from the time of the first land plants |

The base of the [Triassic](../earth-history/mesozoic-era.md) is defined by the first appearance of a conodont, *Hindeodus parvus*, at Meishan in China.

## Biozones

The basic unit is the **biozone**: a body of rock defined by its fossils. The German palaeontologist Albert Oppel introduced the zone in 1856; Alcide d'Orbigny had already defined larger units, the *stages*. The boundary between zones is a **biohorizon**, usually the lowest or highest occurrence of a species. The time that a zone represents is its *biochron*. A zone is rock; a biochron is time.

- **Taxon-range zone**: from the lowest to the highest occurrence of one species.
- **Concurrent-range zone**: where the ranges of two species overlap. It is usually shorter than either range, so two long-lived species can give a precise date together.
- **Interval zone**: between two chosen biohorizons, for example from the first appearance of one species to that of another.
- **Lineage zone**: a segment of one evolving line, for example from the appearance of a species to that of its descendant.
- **Assemblage zone**: a characteristic association of three or more species.
- **Abundance zone**: where a species is unusually common. It is the least reliable, because local conditions control abundance.

![Left: invented ranges of four species A to D in one section, with three kinds of zone built from them; dotted lines are biohorizons, and C and D continue above the section. Right: calculated chance of finding no specimen in a given thickness of rock laid down while the species was still alive, for finds scattered at random every 2 metres on average.](../../../figures/geology/stratigraphy-and-dating/biozones-and-last-occurrence.svg)

**How fine is the clock?** Oppel divided the Jurassic into $33$ zones, mostly by ammonites; today there are about $60$. The Jurassic lasted from $201.4$ to $143.1\ \mathrm{Ma}$, or $58.3$ million years. The mean length of a zone is therefore

$$
\frac{58.3}{33} = 1.8\ \text{million years for Oppel},\qquad \frac{58.3}{60} = 0.97\ \text{million years today}.
$$

A radiometric date of a Jurassic rock with an error of $1\%$ is uncertain by about $1.7$ million years. A single well-chosen fossil can place a layer more finely than such a date, though only as a position in a sequence. The best dates of volcanic ash are now about ten times more precise, but suitable ash beds are rare. This is why both are used: ash beds supply numbers for a few levels, and fossils connect them to everywhere else.

## The last fossil is not the last animal

Fossilisation is rare, so the highest specimen found is almost never the last that lived. How large is the gap? Suppose finds of a species are scattered at random through the rock, with mean spacing $L$. Divide a thickness $x$ into $n$ thin slices. The chance of a find in one slice is $x/(nL)$, so the chance of finding nothing in all of them is

$$
P = \left(1 - \frac{x}{nL}\right)^n \rightarrow e^{-x/L}.
$$

If the species really lived on through a further thickness $x$, this is the probability of having missed it. Extensions with $P$ below $0.05$ can be considered unlikely, which sets the limit

$$
x_{95} = L\ln 20 = 3.0\,L.
$$

For $L = 2\unit{m}$ the true end may be up to $6.0\unit{m}$ above the last find. At a sedimentation rate of $20\unit{m}$ per million years this is $0.3$ million years. For a common microfossil with $L = 0.1\unit{m}$ the limit is only $0.3\unit{m}$. The formula assumes a constant chance of finding the fossil; if the species became rare before it died out, the gap is larger.

At a mass extinction the gaps differ from species to species. A sudden event then looks gradual, because rare species seem to vanish early. This is the **Signor-Lipps effect**, and it must be considered before calling an [extinction](../../evolutionary-biology/history-of-life/mass-extinctions.md) slow. First appearances suffer from the opposite error: the lowest find is later than the true beginning.

## Microfossils

A drill bit crushes an ammonite to powder, but a chip of rock can still hold many whole **microfossils**, small enough to survive intact. Foraminifera, dinoflagellate cysts, ostracods, conodonts, pollen and spores can be extracted, counted and identified under a microscope. They are numerous even in very small samples, many evolve quickly, and floating forms spread across whole oceans. That is why they are the working tool of oil drilling and deep-sea cores.

Drilling also reverses the usual preference. Chips from higher levels fall down the hole and contaminate deeper samples, so a species may seem to begin too early. The *highest* occurrence, met first by the drill, is the safer marker in rock chips. Cores do not have this problem.

## Common mistakes and limits

- **"Same fossil, same instant."** A species spreads and disappears at different times in different regions. Its appearance can be *diachronous*, and correlation is good to within that delay.
- **"The absence of a fossil dates the rock."** Absence may only mean the wrong environment or poor preservation.
- **Reworking.** A fossil eroded from an old rock and buried again makes the new layer look too old.
- **Treating ranges as final.** The base of the Cambrian was tied to the trace fossil *Treptichnus pedum*, which was later found in older strata.
- **Relying on size trends.** Vole teeth are used for young land deposits, but changes in their size have reversed more than once, so the "vole clock" is criticised.
- **Older rocks.** In most of the Precambrian there are few useful fossils, and other methods must take over.

## Connections

Biozones are one of several tools of [stratigraphic correlation](stratigraphic-correlation.md), next to [magnetostratigraphy](magnetostratigraphy.md) and rock units ([lithostratigraphy](lithostratigraphy.md)). How remains enter the rock is covered in [fossils and taphonomy](../../evolutionary-biology/history-of-life/fossils-and-taphonomy.md), and the scale built with their help in [geological time scale](../../evolutionary-biology/history-of-life/geological-time-scale.md).
