---
id: botany/plant-reproduction-and-diversity/alternation-of-generations
title: "Alternation of generations"
summary: "The life cycle that swaps a haploid and a diploid plant body, and how the balance between the two shifted in evolution."
prerequisites: [cell-biology/cell-division/meiosis]
tags: [life-cycle, sporophyte, gametophyte, spores, ploidy, land-plants]
aliases: ["Alternanza di generazioni", "Ciclo vitale aplodiplonte", "Alternanza di sporofito e gametofito"]
references:
  - title: "Biology 2e, Early Plant Life"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66566/index.cnxml"
    license: "CC-BY-4.0"
    note: "Haplontic, diplontic and haplodiplontic cycles, sporangia, gametangia, homospory and heterospory, protection of the embryo."
  - title: "Biology 2e, Green Algae: Precursors of Land Plants"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66567/index.cnxml"
    license: "CC-BY-4.0"
    note: "Haplontic cycle of Chara, alternation in Ulva, charophytes as closest relatives of land plants and without alternation."
  - title: "Alternation of generations"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Alternation_of_generations"
    license: "CC-BY-SA-4.0"
    note: "Hofmeister 1851, antithetic and homologous views, Ulva, early Devonian plants, dispute on masking, asexual ferns."
  - title: "Deleterious Mutation Accumulation in Arabidopsis thaliana Pollen Genes: A Role for a Recent Relaxation of Selection"
    author: "Mark C. Harrison, Eamonn B. Mallon, Dave Twell, Robert L. Hammond"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6640295/"
    license: "CC-BY-4.0"
    note: "Conflicting tests of selection on pollen genes; relaxed selection in self-fertilising thale cress, stronger in outcrossing Capsella; pollen competition."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In animals the haploid stage is usually a single cell. Meiosis makes an egg or a sperm, and the next thing that happens to it, if anything does, is fertilisation. Plants do something else. The haploid product of meiosis divides by mitosis and grows into a body, often green and self-supporting, and that body makes the gametes. After fertilisation the zygote grows into a second body, which is diploid and makes the next haploid cells.

A plant species therefore exists in two forms that take turns, each the offspring of the other. This is the **alternation of generations**. The picture to keep in mind is a relay between two bodies, with fertilisation and meiosis as the two handovers.

## Where mitosis falls in the cycle

Every sexual life cycle contains the same two events. Fertilisation takes the cell from one set of chromosomes to two ($n \rightarrow 2n$), and [meiosis](../../cell-biology/cell-division/meiosis.md) takes it back ($2n \rightarrow n$). What differs between organisms is where the mitoses that build a many-celled body are placed.

- **Haplontic cycle:** mitosis only in the haploid phase. The zygote is the only diploid cell, and it goes through meiosis directly. The green alga *Chara* is an example.
- **Diplontic cycle:** the body is built only in the diploid phase, and the gametes are the only haploid cells. Humans and most other animals are examples.
- **Haplodiplontic cycle:** mitosis builds a many-celled body in both phases. This is alternation of generations.

The haploid body is the **gametophyte**, "gamete plant". The diploid one is the **sporophyte**, "spore plant".

![Six life cycles unrolled from one fertilisation to the next. A double line marks cells with two chromosome sets, a single line cells with one, and a box marks a body built by mitosis. Only the middle four rows have a box on both sides, which is what alternation of generations means. From moss to fern to flowering plant the larger box changes sides. Box heights are rough ranks, not measurements.](../../../figures/botany/plant-reproduction-and-diversity/life-cycles-haploid-and-diploid-phases.svg)

## One full turn, step by step

1. **The sporophyte makes spores.** In its **sporangia**, diploid cells called sporocytes undergo meiosis. Each gives, as a rule, four haploid **spores**. In land plants the spore wall contains sporopollenin, a very resistant polymer.
2. **A spore germinates.** It needs no partner. It divides by mitosis and grows into a gametophyte.
3. **The gametophyte makes gametes.** It does so by *mitosis*, since it is already haploid. In plants without seeds the sperm form in **antheridia** and the eggs, one each, in **archegonia**.
4. **Sperm and egg fuse.** The zygote is diploid.
5. **The zygote grows into a sporophyte.** In land plants it starts as an **embryo** kept inside the tissue of the gametophyte and fed by it. For this reason land plants are also called embryophytes.

Two kinds of single haploid cell appear in this list, and the difference between them is the key to the subject. A *gamete* must fuse to go on developing. A *spore* develops alone.

Genetically, the two steps also do different jobs. Meiosis recombines and assorts the alleles, so the spores of one sporophyte differ. Mitosis copies, so all the gametes of one gametophyte carry the same genome, apart from new mutations.

## Same shape or different shapes

Nothing in the definition says that the two bodies must look different. In the sea lettuce *Ulva lactuca* both are thin green sheets that can't be told apart by eye. Such a cycle is **isomorphic**. In land plants the two bodies always differ clearly, and the cycle is **heteromorphic**.

Biologists call *dominant* the phase that is larger and longer-lived.

| Group | Dominant phase | The other phase |
|---|---|---|
| mosses, liverworts, hornworts | gametophyte | sporophyte attached to it and fed by it, at least in part |
| ferns, lycophytes | sporophyte | small gametophyte, usually living on its own |
| seed plants | sporophyte | gametophyte of a few cells up to thousands, inside sporophyte tissue or a pollen grain |

In most seedless plants the spores are of one kind (**homospory**). In seed plants, and in some lycophytes and ferns, there are two (**heterospory**): small **microspores** that grow into male gametophytes and large **megaspores** that grow into female ones.

## Worked example: what an extra body buys

The closest algal relatives of land plants, the charophytes, have no many-celled diploid phase. Suppose their common ancestor with land plants was similar. What changes if a zygote divides by mitosis before meiosis?

Without mitosis, one fertilisation gives one meiosis and four spores. If the zygote first goes through $k$ rounds of mitosis and every resulting cell then enters meiosis, the number of spores is

$$
S = 4 \times 2^{k}.
$$

- $k = 0$ gives $S = 4$.
- $k = 10$ gives $S = 4 \times 1024 = 4096$.
- $k = 20$ gives $S = 4 \times 1\,048\,576 = 4\,194\,304$.

Now let half of the cells stay sterile, to build a stalk and a protective wall. Ten rounds still give 2048 spores. The loss of a factor of 2 equals the loss of a single round of division, while growth multiplies the yield a thousandfold.

This matters where fertilisation is rare. Sperm that swim need a film of water, and on land that film is there only some of the time. A diploid body turns each success into many dispersing spores, which travel dry. *Check:* a sporangium of many ferns holds 64 spores, which fits $4 \times 2^4$, that is 16 sporocytes made by four rounds of division from one cell.

The calculation shows that a sporophyte *can* pay, not that this is how it evolved. It also ignores the cost of feeding the extra cells, which at first falls on the gametophyte.

## How the balance shifted

Two views of the origin of the sporophyte go back to the nineteenth century. In the **antithetic** view, the sporophyte is a new phase, inserted into a haplontic cycle when meiosis was delayed. In the **homologous** view, the two generations began as similar bodies, as in *Ulva*, and later diverged. The absence of alternation in living charophytes favours the first for land plants. *Ulva* belongs to another branch of the green algae, so its alternation is most simply explained as a separate origin.

Fossils complicate the simple story of a sporophyte that grew steadily. Some early Devonian relatives of vascular plants had gametophytes and sporophytes of roughly equal complexity. From such a state, or one near it, the balance could move either way. In the line of vascular plants the sporophyte became large and branched, and the gametophyte small. In bryophytes the gametophyte is the persistent body.

Several advantages of a large sporophyte have been proposed:

- **Dispersal.** Spores released from higher up are carried farther. A gametophyte that relies on swimming sperm does better low down, where water collects.
- **Masking.** A diploid cell with one faulty copy of a gene often works with the other. If each of 1000 genes is faulty in a fraction $q = 0.001$ of gene copies, a haploid carries no faulty gene with probability $0.999^{1000} = 0.37$. A diploid formed at random has no gene with *both* copies faulty with probability $(1 - q^2)^{1000} = 0.999$. This explanation is debated. It predicts that selection removes faulty genes more effectively in the haploid phase, and tests disagree: a comparison in a moss and in thale cress found no such effect, while genes active only in pollen did show stronger selection in an outcrossing relative of thale cress, perhaps because pollen grains compete. Thale cress mostly fertilises itself, which weakens that competition.
- **Independence from free water.** The smaller the gametophyte, the more easily it can be sheltered within the sporophyte. In seed plants this is complete, and pollen carries the male gametophyte to the female one.

## Common mistakes and limits

- **"Plants make gametes by meiosis."** They make *spores* by meiosis and gametes by mitosis.
- **"The gametophyte is a gamete."** It is an organism, or a small group of cells, that produces gametes.
- **"Generations means parents and children of the same kind."** Parent and offspring here are of different kinds. A moss capsule is the child of the leafy shoot it stands on.
- **"Ploidy decides the form."** It usually goes with it, but does not dictate it. Some ferns that have lost sexual reproduction still alternate between the two bodies without any change in chromosome number.
- **"Haploid means primitive."** A living moss is as distant in time from the first land plants as an oak is.
- $n$ is the number of chromosomes made by meiosis. In a polyploid species a "haploid" gametophyte may hold several ancestral sets.

## Connections

The two handovers rest on [meiosis](../../cell-biology/cell-division/meiosis.md) and on fertilisation, and the body-building between them on [mitosis](../../cell-biology/cell-division/mitosis.md). Wilhelm Hofmeister showed the alternation of forms across plants in 1851, and later in the century Eduard Strasburger and others linked it to nuclei with one and two chromosome sets. The next pages follow the balance between the phases: *Bryophytes*, where the gametophyte is the plant one sees; *Ferns and lycophytes*, where both can live alone; *Gymnosperms* and *Angiosperms*, where the gametophyte is hidden in cones, pollen and flowers.
