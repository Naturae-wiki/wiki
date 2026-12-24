---
id: botany/plant-structure/flowers
title: "Flowers"
summary: "The parts of the flower, the ABC model of floral organ identity, and the ways flowers are arranged."
prerequisites: [botany/plant-structure/plant-tissues]
tags: [flower, floral-organs, abc-model, inflorescence, plant-development]
aliases: ["fiore", "modello ABC", "infiorescenza"]
references:
  - title: "Biology 2e, Reproductive Development and Structure"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66607/index.cnxml
    license: CC-BY-4.0
    note: "Whorls and organ names, complete and incomplete flowers, monoecious and dioecious species, ovary position, anther and ovule contents."
  - title: "ABC model of flower development"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/ABC_model_of_flower_development
    license: CC-BY-SA-4.0
    note: "A, B and C genes of Arabidopsis, organ combinations, mutant phenotypes, limits of A function in other species, 1988 formulation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A flower is a short shoot that stops growing. Its tip, a meristem like the ones described in [plant tissues](plant-tissues.md), makes a few rings of organs close together and is then used up, whereas a leafy shoot can go on adding leaves. This page first names the parts and then asks how a group of cells in the young bud comes to build a petal rather than a stamen. The answer is a code of three gene activities.

## Four whorls on a receptacle

The flower usually stands on a stalk, the **pedicel**. The widened top of the axis, the **receptacle**, carries the organs. In many species they sit in concentric rings called **whorls**. From the outside inwards:

1. The **calyx**, made of **sepals**, usually green, which covers the bud.
2. The **corolla**, made of **petals**, often coloured or scented in flowers visited by animals. Calyx and corolla together are the **perianth**. Where the two look alike, as in tulips, their members are called **tepals**.
3. The **androecium**, made of **stamens**. Each has a stalk, the **filament**, and an **anther**, typically with four pollen sacs. Cells in the sacs divide by meiosis, and the products develop into pollen grains.
4. The **gynoecium**, made of one or more **carpels**, separate or fused. A carpel, or a group of fused ones, has an **ovary** containing **ovules**, a **stigma** that receives pollen and usually a **style** between them. Meiosis in each ovule leads to an embryo sac with the egg cell.

![Left: lengthwise section of a flower, with sepals and petals outside, stamens (filament and anther) inside them, and the ovary, style and stigma at the centre. Right: the ovary may sit above the attachment of the other organs, stand free inside a cup that carries them, or be sunk below them.](../../../figures/botany/plant-structure/parts-of-a-flower.svg)

The ovary is **superior** when the other organs are attached below it, as in lilies, and **inferior** when they are attached above it, as in *Fuchsia*. In some flowers, such as cherries, the ovary is free at the bottom of a cup that carries the other organs on its rim.

Organ numbers are a useful, imperfect clue to relationship. Monocots tend to have parts in threes, eudicots in fours or fives. Some flowers, such as those of magnolias, have many parts set in a spiral, so the picture of four neat whorls is a common plan and not a definition.

## Complete, perfect, monoecious: words that are easily confused

Two pairs of terms describe a single flower. A **complete** flower has all four kinds of organ; an **incomplete** one lacks at least one. A **perfect** (bisexual) flower has both stamens and carpels, whatever its perianth. A grass flower without ordinary sepals and petals can therefore be perfect and incomplete at once.

Two other terms describe where unisexual flowers grow. In a **monoecious** species, such as maize, the same plant bears staminate and carpellate flowers. In a **dioecious** species, such as willows, they are on different plants. Many species, with bisexual flowers, fit neither word.

## The ABC model of organ identity

In **homeotic mutants** a normal organ develops in the wrong place, for example a sepal where a petal belongs. Position and identity can thus be separated: the mutant bud still makes a second whorl, but gives it the wrong instructions. George Haughn and Chris Somerville drew a model from such mutants in 1988, using thale cress, *Arabidopsis thaliana*. In its classic form it has three rules.

**Rule 1: three functions, each in two neighbouring whorls.** A acts in whorls 1 and 2, B in whorls 2 and 3, C in whorls 3 and 4.

**Rule 2: the combination sets the organ.**

| Active functions | Organ |
|---|---|
| A | sepal |
| A and B | petal |
| B and C | stamen |
| C | carpel |

**Rule 3: A and C exclude each other.** If one is lost, the other spreads over all four whorls. B does not depend on them for its position.

In *A. thaliana*, A function involves the genes *APETALA1* and *APETALA2*, B needs both *APETALA3* and *PISTILLATA*, and C is supplied by *AGAMOUS*. All five encode transcription factors, proteins that switch other genes on or off. All but *APETALA2* belong to the MADS-box family. Each combination turns on a different programme of growth and cell differentiation in organs that start as similar bumps on the meristem.

C has a second job. It helps to stop the meristem once the carpels have begun, and so makes the flower finite.

## Deriving the mutants

The rules can be tested by removing one function at a time.

![Four panels for whorls 1 to 4. Wild type: sepal, petal, stamen, carpel. Without A, C spreads and gives carpel, stamen, stamen, carpel. Without B: sepal, sepal, carpel, carpel. Without C, A spreads and gives sepal, petal, petal, sepal.](../../../figures/botany/plant-structure/abc-model-of-floral-organs.svg)

- **B lost.** The codes from outside in are A, A, C, C, so the flower has sepals in two whorls and carpels in two whorls.
- **A lost.** C spreads outwards. The codes are C, BC, BC, C: carpel, stamen, stamen, carpel.
- **C lost.** A spreads inwards. The codes are A, AB, AB, A: sepal, petal, petal, sepal. Because C no longer stops the meristem, the last whorl is the start of another flower inside the first, and the series repeats.

Now a count. A normal flower of *A. thaliana* has 4 sepals, 4 petals, 6 stamens and 2 fused carpels, 16 organs. Suppose C is lost and organ positions are unchanged. The six stamen positions become petals, so before the inner flower begins there should be $4$ sepals and $4+6=10$ petals, with no stamens or carpels. If B is lost instead, there should be $4+4=8$ sepals. The predicted identities are those reported for *agamous* mutants and for *apetala3* or *pistillata* mutants. The counts are less strict, since organs may fuse or fail to form.

A harder test is to combine mutations. With B and C both lost, A acts everywhere and each whorl should consist of sepals. With all three lost, no code remains, and the organs should resemble leaves. That is the pattern seen, and it supports the old idea, put forward by Goethe in 1790, that floral organs are modified leaves.

## What the simple model leaves out

The three functions are necessary but not sufficient. A further group of MADS-box genes, called *SEPALLATA* or **E function**, is needed too: when several of them are lost together, petals, stamens and carpels are replaced by sepal-like organs. The proteins are thought to act in complexes of four, each complex recognising its own set of target genes.

The model also travels unevenly. B and C functions are recognisable in a wide range of flowering plants. A function as defined in *A. thaliana* is not: in petunia, for instance, no gene that fits it fully has been found, and C is kept out of the outer whorls in another way. Even in *A. thaliana* itself, loss of *APETALA1* does not give the textbook A mutant, because the gene also helps to establish the flower itself. In tulips, B genes are active in whorl 1 as well, which fits a first whorl that looks like petals.

## How flowers are arranged

Some plants bear flowers singly. Others group them in an **inflorescence**, and the main distinction is what the tip of the axis does.

In an **indeterminate** (racemose) inflorescence the tip keeps growing and produces flowers on its flanks. The oldest are at the base, or at the outside when the axis is flat. The types differ in which parts lengthen:

- **raceme**: stalked flowers along an axis (foxglove); **spike**: the same without stalks (plantain);
- **corymb**: lower stalks longer, so the flowers reach about the same level;
- **umbel**: stalks of similar length from one point; carrots have umbels of umbels;
- **panicle**: a branched raceme (oat);
- **head** or capitulum: stalkless flowers on a broad disc (daisy, sunflower).

In a **determinate** (cymose) inflorescence the tip itself becomes a flower. Growth passes to side branches below it, so the oldest flower is at the tip or centre.

## Common mistakes

- **Taking a head for a flower.** Each "petal" at the rim of a daisy is a whole small flower with a joined corolla, and the yellow centre is made of many others.
- **Reading B as "the petal gene".** B gives petals only together with A. With C it gives stamens.
- **Thinking that a mutant has lost a whorl.** In the model the positions stay and their identity changes.

## Connections

The flower is built by meristems and from the dermal, ground and vascular tissues met in [plant tissues](plant-tissues.md). *Pollination* follows pollen from anther to stigma, *Angiosperms* takes up fertilisation and the change of ovary into fruit, and *Seeds and germination* starts from the fertilised ovule. When a shoot switches from leaves to flowers is the subject of *Photoperiodism*.
