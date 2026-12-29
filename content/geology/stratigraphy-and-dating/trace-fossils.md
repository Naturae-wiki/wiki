---
id: geology/stratigraphy-and-dating/trace-fossils
title: Trace fossils
summary: Tracks, trails, burrows and borings preserved in rock as records of how ancient animals behaved, how they are classified by behaviour, the ichnofacies that link them to environments, and what the degree of bioturbation reveals about past sea floors.
prerequisites: [evolutionary-biology/history-of-life/fossils-and-taphonomy]
tags: [geology, palaeontology, sedimentology, ichnology]
aliases: [icnofossili, tracce fossili, bioturbazione]
references:
  - title: "Trace fossil"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Trace_fossil
    license: CC-BY-SA-4.0
    note: Checked the definition, separate naming, behavioural classes, Seilacher's ichnofacies and their controls, Skolithos in shallow-water sands and Treptichnus pedum at the Cambrian base.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A shell or a bone tells us what an animal was; a footprint or a burrow tells us what it did. Trace fossils are the second kind of record: marks left in sediment or rock by living organisms as they walked, crawled, rested, dug, fed or bored. They are made in place, so unlike shells they cannot be swept in from elsewhere after death, and they are often preserved in rocks that contain no body fossils at all. Read with care, they reveal how animals moved, how they found food, how firm the sea floor was, how much oxygen it held and how fast sediment piled up. The study of traces, ichnology, therefore sits between palaeontology and sedimentology.

## What counts as a trace fossil

A trace fossil is any structure produced in a substrate by the activity of an organism: tracks and trackways of legged animals, trails of crawling ones, burrows dug in soft sediment, borings cut into hard rock, shell or wood, and also feeding marks, nests and faecal pellets. As the page on [fossils and taphonomy](../../evolutionary-biology/history-of-life/fossils-and-taphonomy.md) notes, one animal can leave many traces in its life, and one kind of trace can be made by quite different animals that behaved alike. For this reason traces are named on their own, by their form, with names such as *Skolithos* or *Cruziana* that are separate from the names of the animals that may have made them. A trace name describes a behaviour fixed in sediment, not a species.

Traces are preserved because they change the sediment: a burrow is filled with material of a different grain size or colour from its host, or its wall is lined with mucus or pellets, or a footprint is filled by the next layer of sand. Many are best seen on the bases of beds, where sand has cast the impression left in the mud below.

## Behaviour written in sediment

The most widely used classification sorts traces by the behaviour they record. Resting traces are shallow hollows left where an animal settled, such as a starfish-shaped impression. Crawling traces and trackways record locomotion from one place to another, and are usually straight or gently curved because a travelling animal heads somewhere. Dwelling burrows are permanent shelters, commonly vertical tubes or U-shaped burrows, lined to keep them open. Feeding burrows are dug by animals that mine sediment for organic matter, and grazing trails are left by animals that feed at or just below the surface. Escape traces record a buried animal digging upwards after a sudden influx of sediment. Further categories cover farming burrows, borings for predation and others.

Behaviour has a geometry that can be understood from simple foraging logic. An animal that grazes a thin film of food on the sea floor gains nothing by crossing ground already eaten, so efficient grazers produce tightly meandering or spiral trails that cover an area without overlap. An animal living where waves and currents keep shifting the sand does best to dig a deep vertical burrow and filter food from the water above. Where food is buried in the sediment and the bottom is calm, horizontal mining burrows, sometimes with a series of back-filled tunnels called spreite, pay off. These contrasts make traces sensitive recorders of environment.

## Ichnofacies

Because behaviour responds to water energy, food supply, oxygen and the firmness of the substrate, assemblages of traces recur in similar settings at all ages. Seilacher grouped them into **ichnofacies**, each named after a characteristic trace. On soft sediment the classic sequence of four runs, broadly, from energetic shallow water towards quieter and usually deeper settings. The *Skolithos* ichnofacies is dominated by vertical dwelling burrows of the kind found in shallow-water sands since the Cambrian, where shifting sand favours deep, fixed shelters. The *Cruziana* ichnofacies, named after the furrowed trails of trilobites and related arthropods, mixes horizontal crawling and feeding traces. The *Zoophycos* ichnofacies is named for a spreite-bearing feeding trace, and the *Nereites* ichnofacies for elaborate grazing trails; following the foraging logic above, both point to calm bottoms where food is buried or spread thinly over the sea floor. Other ichnofacies describe firm, hard or woody substrates, where borings and firmground burrows take over.

![Schematic profile from energetic shallow water to calm, usually deeper water showing the four classic softground ichnofacies, not to scale: vertical dwelling burrows of the Skolithos ichnofacies in shallow, high-energy sands, horizontal trails of the Cruziana ichnofacies in quieter water, layered spreite burrows of the Zoophycos ichnofacies where food is buried in calm sediment and meandering grazing trails of the Nereites ichnofacies on calm floors with thinly spread food](../../../figures/geology/stratigraphy-and-dating/ichnofacies-profile.svg)

Ichnofacies are not depth gauges. They respond to the conditions that usually change with depth, chiefly energy and food, together with salinity, oxygen and the firmness of the bottom, so an assemblage can turn up at an unusual depth wherever these local conditions depart from the usual pattern. The names describe environments, and depth is only a frequent correlate.

## Bioturbation and how fast sediment accumulated

Burrowing animals mix the top layer of sediment, and the extent of that mixing, **bioturbation**, is recorded in the rock. Geologists describe it on a semi-quantitative scale from no bioturbation, where primary laminations are intact, to complete bioturbation, where no lamination survives and the rock looks uniform. Low bioturbation points to conditions hostile to animals, such as oxygen-poor bottom water or very rapid deposition; complete bioturbation points to well-oxygenated, slowly accumulating sediment.

Why sedimentation rate matters can be shown with a simple estimate. Suppose that animals mix the top $L$ of sediment, the mixed layer, and that sediment accumulates at a steady rate $w$. A thin bed laid down on the sea floor stays within the mixed layer for a time

$$
T = \frac{L}{w},
$$

after which it is buried below the reach of burrowers. If mixing is described as diffusion with a biodiffusion coefficient $D_\text{b}$, the time needed to smear out a bed of thickness $h$ is of order $t_\text{mix} \approx h^2/D_\text{b}$, since diffusion spreads material over a distance $\sqrt{D_\text{b}t}$ in time $t$. The bed survives only if $t_\text{mix}$ is much longer than $T$.

## A worked example

Take illustrative values typical in magnitude for a shelf: a mixed layer $L = 10\unit{cm}$, a sedimentation rate $w = 2\unit{cm}$ per thousand years and a biodiffusion coefficient $D_\text{b} = 1\unit{cm^2}$ per year. A storm deposits a sand bed $h = 3\unit{cm}$ thick.

```python
L, w, Db = 10.0, 2.0e-3, 1.0     # cm, cm/yr, cm^2/yr (illustrative)
h = 3.0                          # storm bed thickness, cm
T = L / w                        # time spent inside the mixed layer, yr
t_mix = h**2 / Db                # time to smear the bed out, yr
print(f"T = {T:.0f} yr, t_mix = {t_mix:.0f} yr, ratio = {T/t_mix:.0f}")
```

```output
T = 5000 yr, t_mix = 9 yr, ratio = 556
```

The bed spends about five thousand years within reach of burrowers but could be homogenised in about a decade, so it will almost certainly be destroyed and leave no trace in the rock. A $50\unit{cm}$ turbidite is different: only its top fifth lies within the mixed layer at first, and the rest is buried below the reach of the animals at once. This is why thick event beds often show sharp, laminated bases and bioturbated tops, and why well-preserved thin laminae imply either rapid burial or an absence of burrowers.

As a check, letting $w$ become very large makes $T$ tiny and every bed survives, as in rapidly filled basins; setting $D_\text{b} = 0$, no animals at all, makes $t_\text{mix}$ infinite and preserves every lamina, as in oxygen-free basins.

## Common misconceptions

A trace name is not a species name, and one animal may produce several different named traces as it rests, walks and burrows. Trace fossils are not rare curiosities: in many sandstones and mudstones they are the commonest fossils present. Mottled, structureless rock is not necessarily rock that formed without layers; it may be rock whose layers were churned by animals. Finally, ichnofacies record conditions on the sea floor, not water depth directly, even though the profile above is drawn against depth for convenience.

## Connections

This page extends the taphonomy of body fossils to the record of behaviour. Traces also play a part in correlation: the base of the Cambrian is defined by the first appearance of the burrow *Treptichnus pedum*, and the use of fossils for correlation is the subject of *biostratigraphy and index fossils*. The sedimentary settings named here, from shoreface to turbidite basin, are treated in the sedimentology pages, and the way stacked ichnofacies record changing sea level is one of the tools of *sequence stratigraphy*.
