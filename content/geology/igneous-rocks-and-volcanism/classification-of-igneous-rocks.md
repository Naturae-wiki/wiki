---
id: geology/igneous-rocks-and-volcanism/classification-of-igneous-rocks
title: "Classification of igneous rocks"
summary: "Naming igneous rocks by texture and composition with the QAPF and TAS diagrams, from granite and rhyolite to gabbro, basalt and peridotite."
prerequisites: [geology/igneous-rocks-and-volcanism/igneous-textures, geology/igneous-rocks-and-volcanism/bowens-reaction-series]
tags: [igneous-petrology, rock-classification, granite, basalt, silica]
aliases: ["classificazione delle rocce magmatiche", "diagramma QAPF", "diagramma TAS"]
references:
  - title: "QAPF diagram"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/QAPF_diagram
    license: CC-BY-SA-4.0
    note: "Checked: meaning of Q, A, P, F, normalisation to 100 per cent, exclusion of Q with F, use for plutonic rocks, the 90 per cent mafic limit."
  - title: "TAS classification"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/TAS_classification
    license: CC-BY-SA-4.0
    note: "Checked: names and codes of the fields, recalculation without water and carbon dioxide, use when the mode cannot be determined."
  - title: "Igneous rock"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Igneous_rock
    license: CC-BY-SA-4.0
    note: "Checked: silica limits 45, 52, 63 per cent, intrusive and extrusive pairs, history of the schemes, 1637 and 316 names."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

By 1958 geologists had at least 1637 names for igneous rocks and some twelve competing systems for using them. Many names recorded little more than the village where the rock was first described. The scheme in use today rests on two questions. How coarse is the rock? And what is it made of? The first tells how it cooled, the second what kind of magma it came from. A name such as *granite* or *basalt* answers both at once.

## Texture first, then composition

[Texture](igneous-textures.md) separates two families. **Plutonic** rocks cooled slowly at depth and are *phaneritic*: the grains can be seen with the naked eye. **Volcanic** rocks cooled quickly at the surface and are *aphanitic*, with grains too small to see, or partly glassy.

Composition is ordered most simply by silica, $\mathrm{SiO_2}$, the most abundant oxide in common magmas. The same magma gives one name if it crystallises at depth and another if it erupts.

| Class | Silica (weight per cent) | Plutonic | Volcanic |
|---|---|---|---|
| Felsic | above 63 | granite | rhyolite |
| Intermediate | 52 to 63 | diorite | andesite |
| Mafic | 45 to 52 | gabbro | basalt |
| Ultramafic | below 45 | peridotite | komatiite |

The table follows [Bowen's reaction series](bowens-reaction-series.md) from the bottom up. Peridotite is mostly olivine with pyroxene. Gabbro has pyroxene and calcium-rich plagioclase. Diorite has sodium-richer plagioclase, often with amphibole. Granite has quartz and alkali feldspar. Going up the table the rocks generally become paler and less dense. But the table is only a first guess: silica alone cannot tell granite from tonalite, or basalt from an alkali-rich lava with equal silica.

## The QAPF diagram

For rocks whose minerals can be identified, the International Union of Geological Sciences (IUGS) uses the **mode**, the volume percentage of each mineral. Four groups count:

- **Q**, quartz;
- **A**, alkali feldspar;
- **P**, plagioclase;
- **F**, feldspathoids ("foids") such as nepheline and leucite.

All other minerals are left out and the four are rescaled to $100\%$. If $q$, $a$, $p$ are the measured percentages in a rock without foids,

$$
Q = \frac{100\,q}{q + a + p}, \qquad r = \frac{100\,p}{a + p}.
$$

$Q$ gives the height in the diagram, and $r$, the share of plagioclase in the feldspar, the position from left to right.

**Why there are two triangles.** Quartz and foids do not coexist at equilibrium, because foids are feldspars short of silica and react with it:

$$
\mathrm{NaAlSiO_4\,(nepheline) + 2\,SiO_2 \rightarrow NaAlSi_3O_8\,(albite)} .
$$

Each gram of nepheline takes up $120.2/142.1 = 0.85\unit{g}$ of silica. A magma has either silica to spare, and then quartz can form, or too little, and then foids can. So the diagram is two triangles joined along the line AP.

![QAPF diagram for plutonic rocks. Numbers inside are the fields listed in the table; numbers on the left edge are percentages of Q or F. The lines inside separate different shares of plagioclase in the total feldspar: 10, 35, 65 and 90 per cent in the upper part, 10, 50 and 90 in the large lower fields. The dot is the worked example.](../../../figures/geology/igneous-rocks-and-volcanism/qapf-plutonic-diagram.svg)

| Field | Plutonic rock | Volcanic counterpart |
|---|---|---|
| 1a, 1b | quartzolite, quartz-rich granitoid (rare) | none in common use |
| 2 | alkali feldspar granite | alkali feldspar rhyolite |
| 3a, 3b | granite: syenogranite, monzogranite | rhyolite |
| 4, 5 | granodiorite, tonalite | dacite |
| 6\* to 9\* | quartz alkali feldspar syenite, quartz syenite, quartz monzonite, quartz monzodiorite | quartz alkali feldspar trachyte, quartz trachyte, quartz latite, andesite or basalt |
| 10\* | quartz diorite, quartz gabbro | andesite, basalt |
| 6 to 10 (below 5% Q, left to right, not numbered in the figure) | alkali feldspar syenite, syenite, monzonite, monzodiorite, diorite or gabbro | alkali feldspar trachyte, trachyte, latite, basalt or andesite |
| 11 to 14 | foid syenite to foid gabbro | phonolite, tephrite, basanite |
| 15 | foidolite | foidite |

**Example.** Counting points on a slab gives $26\%$ quartz, $18\%$ alkali feldspar, $42\%$ plagioclase, $14\%$ biotite and hornblende. Drop the dark minerals: $26 + 18 + 42 = 86$. Then $Q = 26/86 = 30\%$ and $r = 42/60 = 70\%$. Between $20$ and $60\%$ quartz, with $r$ between $65$ and $90\%$, the rock is a **granodiorite**.

How safe is the name? Suppose $500$ points were counted, about $300$ of them on feldspar. The [binomial](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) standard error of $r$ is $\sqrt{0.70\times0.30/300} = 2.6\%$. The limit at $65\%$ is about two standard errors away, so granodiorite is likely but not beyond doubt.

Some rocks need more than their position. At the corner P, *gabbro* has plagioclase with more than $50\%$ anorthite and *diorite* less, while *anorthosite* consists of at least $90\%$ plagioclase. When mafic minerals exceed $90\%$, Q, A, P and F are too scarce to be useful. Such **ultramafic** rocks are named from their olivine and pyroxenes: with more than $40\%$ olivine they are *peridotites*, with less, *pyroxenites*.

## The TAS diagram

A lava may be too fine-grained for a mode, or contain glass, which has no minerals to count. Then a chemical analysis is used. The **TAS** diagram plots **t**otal **a**lkalis, $\mathrm{Na_2O + K_2O}$, against **s**ilica, both in weight per cent. The two together largely decide which minerals would have formed: silica controls quartz against foids, alkalis control the feldspars.

![TAS diagram for volcanic rocks. S1 is trachybasalt, S2 basaltic trachyandesite, S3 trachyandesite; U1 is tephrite or basanite, U2 phonotephrite, U3 tephriphonolite. The open circle is the analysis of the example as measured, the filled circle the same rock recalculated without water and carbon dioxide.](../../../figures/geology/igneous-rocks-and-volcanism/tas-volcanic-diagram.svg)

Rocks high in the diagram for their silica are **alkaline**; the lower ones, from basalt through andesite and dacite to rhyolite, are **subalkaline**.

**Example (illustrative numbers).** An analysis gives $\mathrm{SiO_2}$ $50.6$, $\mathrm{Na_2O}$ $3.1$, $\mathrm{K_2O}$ $1.0$, other oxides $41.5$, water and carbon dioxide $2.9$, total $99.1\%$. Read directly, $50.6\%$ silica means basalt. But volatiles must be removed first, because they are easily added by weathering. The dry total is $96.2$, so silica is $50.6/0.962 = 52.6\%$ and alkalis are $4.1/0.962 = 4.3\%$. The rock is a **basaltic andesite**. Three per cent of water was enough to change the name.

## Common mistakes and limits

- **Forgetting to renormalise.** Plotting $26\%$ quartz instead of $30\%$ puts a point in the wrong place, and near a limit gives the wrong name.
- **Reading colour as composition.** Obsidian is black, yet most of it has the composition of rhyolite. A little finely dispersed iron oxide darkens glass.
- **"Granite" for any coarse pale rock.** Many large "granite" massifs are mostly granodiorite or tonalite. *Granitoid* is the safe field term.
- **Taking limits for natural gaps.** Magmas vary continuously. The lines are agreements that make names comparable.
- **Using the diagrams everywhere.** Pyroclastic rocks are named first by fragment size, and carbonatites, with over $50\%$ carbonate, and lamprophyres have their own rules. Lavas altered by hot water lose or gain alkalis, and TAS then misleads.
- **Reading an origin into a name.** The scheme describes. Granite can form by [differentiation](magmatic-differentiation.md) or by melting of crust, and its name does not say which.

## Connections

With names fixed, one can ask where each rock occurs. The page on [igneous rocks and tectonic setting](igneous-rocks-and-tectonic-setting.md) shows that basalt dominates ridges and hotspots, while andesite is typical of arcs. Plutonic names return in [igneous intrusions](igneous-intrusions.md). Volcanic ones matter for [eruption styles](volcanic-eruption-styles.md), since silica controls [viscosity](magma-properties-and-viscosity.md).
