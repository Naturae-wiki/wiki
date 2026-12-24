---
id: botany/plant-physiology/plant-hormones
title: "Plant hormones"
summary: "Auxin, cytokinins, gibberellins, abscisic acid, ethylene and others: what each does and how they act together."
prerequisites: [botany/plant-structure/plant-tissues]
tags: [plant-hormones, auxin, gibberellin, abscisic-acid, ethylene, signalling]
aliases: ["ormoni vegetali", "fitormoni"]
references:
  - title: "Biology 2e, Plant Sensory Systems and Responses"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66601/index.cnxml
    license: CC-BY-4.0
    note: "Main effects of the five classical hormones, jasmonates, strigolactones and brassinosteroids; horticultural uses."
  - title: "Polar auxin transport"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Polar_auxin_transport
    license: CC-BY-SA-4.0
    note: "Wall pH about 5.5, cytosol about 7, about 17% of IAA undissociated in the wall, trapping of the anion, polar PIN carriers."
  - title: "Plant hormone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Plant_hormone
    license: CC-BY-SA-4.0
    note: "Classes of hormones, chemical nature, salicylic acid, ethylene from methionine, BRI1 receptor, absence of glands."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A plant has no nervous system and no glands like the thyroid, yet its parts act in step: buds stay closed while the shoot tip grows, leaves shut their pores when the roots run dry, a fruit ripens as a whole. Much of this coordination depends on **plant hormones**, small molecules made by the plant that change growth or physiology at low concentration. The picture to keep in mind is not one messenger for one task but a vote: each cell reads several hormones at once, and what it does depends on their balance, on the kind of cell and on its age.

## What counts as a plant hormone

A plant hormone, or phytohormone, is a compound that the plant itself makes, that acts at concentrations far below those of nutrients (often micromolar or less), and that works by binding a receptor and not by being used as fuel or building material.

Compared with the hormones of vertebrates, three differences stand out. Many tissues can make a given hormone, although some, such as young leaves and [meristems](../plant-structure/plant-tissues.md), make more. The hormone may act in the cell that made it, in its neighbours, or far away after travelling in xylem or phloem. And one hormone has many effects: auxin influences vascular tissue, roots, buds and fruits. "The hormone of X" is nearly always too narrow a label.

## The five classical hormones and some others

| Hormone | Chemical nature | Typical effects |
|---|---|---|
| Auxins, mainly indole-3-acetic acid (IAA) | weak acid | elongation of shoot cells, start of new roots, vascular differentiation, restraint of side buds |
| Cytokinins | modified adenines | cell division, shoot formation, release of side buds, delay of leaf ageing |
| Gibberellins | diterpenoid acids | stem elongation, germination, growth of some fruits |
| Abscisic acid (ABA) | a terpenoid acid | closure of stomata in drought, seed maturation and dormancy |
| Ethylene | a gas, $\mathrm{C_2H_4}$ | ripening of many fruits, shedding of leaves, shorter and thicker seedlings under mechanical stress |

Later additions include **brassinosteroids**, steroids needed for normal cell expansion; **jasmonates**, made from fatty acids and prominent in defence against chewing insects; **salicylic acid**, important against many pathogens that feed on living cells; and **strigolactones**, which restrain shoot branching and, released from roots, attract the fungi of mycorrhizae. Small secreted peptides also carry signals between cells.

Two names mislead. Abscisic acid was linked at first to abscission, the shedding of organs, but its part there is small and ethylene matters more. And "growth hormone" suits no single one: auxin speeds the elongation of shoot cells, yet at concentrations that do so it generally slows that of root cells.

## Moving auxin: a trap and an exit door

Auxin illustrates how a small molecule can be sent in one direction. IAA is a weak acid that loses a proton:

$$
\mathrm{IAAH} \rightleftharpoons \mathrm{IAA^-} + \mathrm{H^+}
$$

Proton pumps keep the cell wall acidic, at about pH 5.5, while the cytosol is near pH 7.0. The neutral form IAAH crosses the membrane by itself; the anion hardly does. The mass-action law gives the ratio of the forms, $[\mathrm{IAA^-}]/[\mathrm{IAAH}] = 10^{\mathrm{pH}-\mathrm{p}K_\text{a}}$, so the neutral fraction is

$$
f = \frac{1}{1+10^{\mathrm{pH}-\mathrm{p}K_\text{a}}}
$$

Take $\mathrm{p}K_\text{a} = 4.8$. In the wall $f = 1/(1+10^{0.7}) = 0.17$; in the cytosol $f = 1/(1+10^{2.2}) = 0.0063$. About one molecule in six can enter, and once inside more than 99% are anions that cannot leave the same way.

How much would accumulate? Suppose that only IAAH crosses. Net entry stops when its concentration, $fc$ with $c$ the total auxin concentration, is equal on both sides: $f_\text{in}c_\text{in} = f_\text{out}c_\text{out}$. Hence

$$
\frac{c_\text{in}}{c_\text{out}} = \frac{f_\text{out}}{f_\text{in}} = \frac{1+10^{\mathrm{pH_{in}}-\mathrm{p}K_\text{a}}}{1+10^{\mathrm{pH_{out}}-\mathrm{p}K_\text{a}}} = \frac{159.5}{6.01} \approx 27
$$

If the two pH values were equal, the ratio would be 1: the trap is driven by the proton pumps, not by the membrane alone.

![Left: ratio of auxin inside to outside a cell against wall pH, falling from above 100 at pH 4.5 to 27 at pH 5.5 and to 1 when wall and cytosol both have pH 7. Right: a file of cells with PIN carriers at the lower end of each; auxin leaves there, becomes partly neutral in the wall and enters the next cell.](../../../figures/botany/plant-physiology/auxin-acid-trap-and-polar-transport.svg)

The trap by itself has no direction. That comes from **PIN proteins**, carriers that let the anion out and that in many cells sit mostly at one end. If every cell in a file has them at its lower end, auxin enters from any side but leaves downwards, and a stream flows from the shoot tip towards the root. Real cells also have uptake carriers and other exporters, so 27 is an estimate for the trap alone and not a measured concentration ratio.

## From receptor to response

Several hormones act by removing a brake. With auxin, the genes for the response are held silent by repressor proteins. Auxin fits between its receptor, TIR1 or a relative, and a repressor, and holds them together. The receptor belongs to an enzyme complex that attaches ubiquitin to the repressor, the marked repressor is destroyed by the proteasome, and the genes are switched on. Gibberellin follows a similar logic: with its receptor it leads to the destruction of **DELLA proteins**, which restrain growth. A plant that cannot make gibberellin keeps its DELLAs and stays dwarf; a plant that lacks functional DELLAs grows tall even with little gibberellin. Jasmonates and strigolactones also cause repressors to be degraded.

Other routes exist. ABA with its receptor blocks phosphatases, which frees kinases to act. In guard cells the result is a loss of ions, then of water by osmosis, and the pore closes within minutes, too fast to depend on new genes alone. Ethylene receptors are active when *no* ethylene is present and hold the response off; binding silences them. Cytokinins and brassinosteroids are sensed at membranes and act through chains of phosphorylation.

## How hormones act together

**Auxin and cytokinin.** Plant tissue in culture often forms roots when the medium has a high ratio of auxin to cytokinin, shoots when the ratio is low, and an unorganised callus at intermediate ratios. The *ratio* carries information that neither concentration gives alone. In the whole plant, auxin from the shoot tip restrains side buds and cytokinin releases them. Auxin does this largely without entering the buds: it lowers cytokinin supply and raises strigolactone in the stem. Competition for sugar contributes too. Cutting off the tip therefore makes many plants bushy, as gardeners know.

**Gibberellin and ABA.** In many seeds ABA keeps the embryo dormant and gibberellin promotes germination. Again the balance matters: a seed may germinate because ABA falls, because gibberellin rises, or because the tissue becomes more or less sensitive to either.

**Ethylene with itself.** In fruits such as bananas, tomatoes and avocados, ethylene stimulates the production of more ethylene. This positive feedback makes ripening rapid, and because the hormone is a gas, one ripe fruit can start its neighbours in a closed bag. Other fruits, among them grapes and citrus, do not ripen by such a burst.

## Checking a claim about a hormone

Correlation is weak evidence, since hormone levels change with almost everything. Stronger support comes from three observations together. Removing the hormone, by a mutation or an inhibitor, should abolish the response. Supplying it should restore the response. And a mutant that cannot perceive the hormone should *not* be rescued by adding it. Dwarf plants show the logic: if gibberellin restores their height, synthesis is probably at fault; if it does not, perception or a later step is suspect.

## Common mistakes

- **"More hormone, more response."** Dose curves often rise and then fall.
- **Reading a concentration without the tissue.** The same auxin level can promote growth in a shoot and inhibit it in a root.
- **Seeing hormones as orders with a fixed meaning.** The signal is simple; the cell's own set of receptors and genes decides the response.

## Connections

The targets of these signals are the cells and meristems of [plant tissues](../plant-structure/plant-tissues.md). *Tropisms* uses uneven auxin distribution to explain bending, *Photoperiodism* adds light and the clock to the control of flowering, *Seeds and germination* follows ABA and gibberellin through the life of a seed, and *Transpiration and cohesion-tension* shows what stomatal closure by ABA saves.
