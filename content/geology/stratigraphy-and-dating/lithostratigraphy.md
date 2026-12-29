---
id: geology/stratigraphy-and-dating/lithostratigraphy
title: "Lithostratigraphy and formations"
summary: "Dividing rock successions into groups, formations and members by rock type, and the rules for naming them."
prerequisites: [geology/stratigraphy-and-dating/principles-of-stratigraphy]
tags: [stratigraphy, formation, facies, geological-mapping]
aliases: ["litostratigrafia", "formazione geologica", "unità litostratigrafiche"]
references:
  - title: "Lithostratigraphy"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lithostratigraphy
    license: CC-BY-SA-4.0
    note: "Checked: definition by observable rock properties, stratotypes, abrupt and gradational contacts, correlation, lithodemic units."
  - title: "Geological formation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Geological_formation
    license: CC-BY-SA-4.0
    note: "Checked: mappability, range of thickness, naming rules, priority, members and groups, Morrison and Kaibab examples, Werner."
  - title: "Facies"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Facies
    license: CC-BY-SA-4.0
    note: "Checked: Gressly 1838, lithofacies and biofacies, statement of Walther's law."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To describe a book one divides it into chapters. To describe a succession of rocks, geologists divide it into bodies that look different from their neighbours: a cliff of red sandstone, a slope of purple mudstone, a band of white limestone. **Lithostratigraphy** is the art of making these divisions by rock type alone, or **lithology**, and of naming them so that everybody means the same thing.

The point of using lithology is practical. Anyone standing at the outcrop, or holding a drill core, can see it. No fossil has to be identified and no age measured. The price is that the units are bodies of *rock*, not intervals of *time*, and much of this page is about that difference.

## Formations, members and groups

The basic unit is the **formation**: a body of rock whose lithology sets it apart from the bodies around it, which holds a definite position in the succession, and which is large enough to be mapped at the surface or traced underground.

Lithology here means what can be observed: composition, texture, colour, sedimentary structures, and fossils treated as grains or rock-forming material. The species of the fossils is not a valid criterion. A formation need not consist of one rock. An alternation of thin sandstones and mudstones is a good formation if the alternation itself is distinctive.

The other units are built around it:

- a **member** is a distinctive part of a formation, and need not be mappable at the same scale;
- a **bed** is the smallest unit; a thin, unmistakable one, such as a layer of volcanic ash, serves as a **marker bed**;
- a **group** joins neighbouring formations that share important features, and groups can be joined in a **supergroup**.

Formations are the only compulsory level. Many are not divided into members, and many do not belong to a group.

**What does "mappable" mean?** Thickness is not part of the definition: formations range from less than a metre to several thousand metres. What matters is the scale of mapping usual in the region. On flat ground a unit of thickness $t$ and dip $\delta$ crops out over a [width](../field-methods/geological-maps.md) $w = t/\sin\delta$. With $\delta = 10^\circ$, a unit $100\unit{m}$ thick has $w = 576\unit{m}$, which on a map at $1:50\,000$ is a band $11.5\unit{mm}$ wide. A unit of $5\unit{m}$ gives $29\unit{m}$, or $0.6\unit{mm}$, about the thickness of a pen line. If a band narrower than $1\unit{mm}$ cannot be drawn clearly, the thinnest unit worth mapping at this dip and scale is $50\sin10^\circ = 8.7\unit{m}$ thick. A thinner layer can be shown as a line, or described as a member.

## Rules for naming

Without rules the same rock would soon have five names. Codes such as the North American Stratigraphic Code set out what a proposal must contain.

1. **A type section.** The author describes a reference outcrop, or **stratotype**, in enough detail for others to recognise the unit. Ideally it shows the full thickness. If no single place does, or if the unit varies laterally, reference sections are added.
2. **Boundaries.** They are placed where the lithology changes. The change may be **abrupt**, or **gradational**, in which case the author must state a criterion, for example "the first bed of limestone thicker than half a metre".
3. **A name.** It joins a geographical feature near the place of first description to "Formation" or to a rock term. The Morrison Formation is named after a town in Colorado, the Kaibab Limestone after a plateau in Arizona.
4. **Uniqueness and priority.** A name already in use cannot be used again, so there can be no "Kaibab Formation" for some other rock. The first name given to a unit takes precedence over later ones.

The word itself is old. Abraham Gottlob Werner used it in his theory of the Earth from the 1770s, when formations were thought of as markers of time. The modern definition dropped that meaning.

Granites and highly deformed metamorphic rocks have no layers to which [superposition](principles-of-stratigraphy.md) could be applied. The North American code treats them separately, as **lithodemic** units, whose basic unit is the *lithodeme*. The International Stratigraphic Guide of 1994 keeps them within lithostratigraphy as special cases.

## Why formations cross time

In 1838 Amanz Gressly introduced the term **facies** for the features that a rock takes from its place of formation. At any moment several facies form side by side: sand near a beach, mud farther out. **Walther's law** says that when these environments migrate, the deposit of one comes to lie on that of its neighbour. In a succession without breaks, facies that lie one above another were once side by side.

A formation made of beach and nearshore sand and spread over a wide area is therefore usually the track of a moving shoreline, and it does not have the same age everywhere. Such a unit is called **diachronous**, or time-transgressive.

**A model.** Let the sea rise at a rate $R$ relative to a ramp of slope $s$. The shoreline moves inland at a speed

$$
V = \frac Rs .
$$

Take $R = 0.1\unit{mm}$ per year and $s = 5\times10^{-4}$, half a metre per kilometre. Then $V = 0.2\unit{m}$ per year, or $200\unit{km}$ per million years. Suppose the sea floor slopes seawards by $0.2\unit{m}$ per kilometre and sand is found down to a depth of $6\unit{m}$. The sand belt is then $30\unit{km}$ wide, and mud lies beyond it.

![A computed model with invented but plausible values and strong vertical exaggeration. The sea advances to the right over older rock and leaves a sheet of sandstone 9 m thick, covered by mudstone. The dashed lines of equal age pass from mudstone into sandstone: the rock boundaries are not time lines](../../../figures/geology/stratigraphy-and-dating/diachronous-sandstone-model.svg)

How thick is the sand? At the outer edge of the belt, $30\unit{km}$ from the shore, the ramp lies $0.5\times30 = 15\unit{m}$ below sea level and the sea floor only $6\unit{m}$ below it. The sand fills the difference, $9\unit{m}$. The belt passes a fixed site in $30/200 = 0.15$ million years, so the sand builds up at $9/0.15 = 60\unit{m}$ per million years.

Two boreholes, A and B, are $150\unit{km}$ apart along the ramp. Both find $9\unit{m}$ of sandstone under mudstone. The succession is identical, yet the base of the sandstone at B is $150/200 = 0.75$ million years younger than at A. At A the last sand was laid down $0.6$ million years before the first sand arrived at B. The two sandstones are the same formation, and in this model they do not overlap in time at all.

## Correlating units

Lithostratigraphic correlation asks whether rocks seen in two places belong to the same body. The evidence is the lithology, the order of the units, their thickness, and marker beds. In boreholes the comparison often uses electrical, density or gamma-ray logs instead of samples. Confidence falls with distance and rises when new sections are added in between.

It does not follow that the correlated rocks have the same age. That needs independent evidence, such as [fossils](biostratigraphy-and-index-fossils.md), [magnetic reversals](magnetostratigraphy.md) or a bed of ash that fell over the whole area in a few days. If time surfaces found in this way cut across the formation boundary, the boundary is diachronous. The page on [stratigraphic correlation](stratigraphic-correlation.md) compares the methods.

## Common mistakes and limits

- **Treating a formation as a time interval.** "Jurassic" is a time; "Morrison Formation" is a body of rock. The first belongs to the [geological time scale](../../evolutionary-biology/history-of-life/geological-time-scale.md), the second to a region.
- **Assuming that every boundary is strongly diachronous.** An ash bed is nearly a time line, and rapid flooding of a flat shelf can shift facies far in a short time.
- **Defining a unit by its fossils or its age.** That makes a biostratigraphic or chronostratigraphic unit, with rules of its own.
- **Ignoring gaps.** Walther's law fails across an [unconformity](unconformities.md): the facies above and below were not necessarily neighbours.
- **Confusing two uses of the word.** Tourist guides call an oddly shaped rock or a stalactite a "formation". That is a landform, not a stratigraphic unit.

Formations are the units coloured on [geological maps](../field-methods/geological-maps.md) and drilled for in the search for water and [petroleum](../resources/petroleum-reservoirs-and-traps.md). [Sequence stratigraphy](sequence-stratigraphy.md) offers another division of the same rocks, by surfaces linked to changes of sea level.
