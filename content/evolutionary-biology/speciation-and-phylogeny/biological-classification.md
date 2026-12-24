---
id: evolutionary-biology/speciation-and-phylogeny/biological-classification
title: "Biological classification"
summary: "Names and ranks from Linnaeus to modern taxonomy, and the change to groups defined by common descent."
prerequisites: [evolutionary-biology/mechanisms-of-evolution/evidence-for-evolution]
tags: [taxonomy, systematics, nomenclature, clades, linnaean-ranks]
aliases: ["Classificazione biologica", "Classificazione dei viventi", "Tassonomia"]
references:
  - title: "Biology 2e, Organizing Life on Earth"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66530/index.cnxml"
    license: "CC-BY-4.0"
    note: "The eight main ranks, binomial names, definitions of taxon, taxonomy and systematics, and revision of groups with new data."
  - title: "Biology 2e, Reptiles"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66591/index.cnxml"
    license: "CC-BY-4.0"
    note: "Reptiles without birds as a paraphyletic group; crocodilians and birds as archosaurs; turtles within the diapsids."
  - title: "Taxonomy (biology)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Taxonomy_(biology)"
    license: "CC-BY-SA-4.0"
    note: "Starting dates 1753 and 1758, the codes of nomenclature, type specimens, three domains, monophyly and the PhyloCode."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A classification does two jobs. It gives every kind of organism a name that means one thing to everybody, and it sorts the kinds into groups, so that knowing the group tells something about its members. The first job is a matter of convention; the second is a matter of biology, because some groupings reflect the history of life and others do not. Three words keep the jobs apart: **nomenclature** decides what a group is called, **taxonomy** decides which groups to recognise and what belongs in them, and **systematics** studies the relationships on which the decision rests.

## Names: two words and a type

A named group of organisms, of any size, is a **taxon** (plural taxa). The name of a species has two parts. In *Ursus arctos*, the brown bear, the first word is the genus, shared with closely related species, and the second is the specific epithet, which identifies the species within the genus. The epithet alone names nothing, since the same epithet can occur in many genera. This is **binomial nomenclature**, applied consistently by the Swedish naturalist Carl Linnaeus in the eighteenth century.

Separate international codes regulate the names of animals, of plants with algae and fungi, and of prokaryotes. [Viruses](../../microbiology/viruses/baltimore-classification.md) have their own system. Three principles do most of the work:

1. **Priority.** When one species has been named twice, the older valid name normally wins. The search needs a starting date: by convention 1753 for most plants, the year of Linnaeus's *Species Plantarum*, and 1758 for most animals, that of the tenth edition of his *Systema Naturae*.
2. **Types.** Each species name is tied to a reference, usually one preserved specimen, the **type**. If a supposed species turns out to be two, the name stays with the one that includes the type, and the other needs another name.
3. **Uniqueness.** Within one code, a genus name can be used for one genus only.

The type does not have to be typical: it fixes the use of the name, not the features of the species.

## Ranks: boxes inside boxes

Linnaeus also arranged species in a hierarchy, later extended with more levels. The main ranks today, from broad to narrow, are domain, kingdom, phylum, class, order, family, genus and species. Intermediate ones, such as subfamily, are added where needed. Each taxon of one rank lies inside a single taxon of the next rank up, so the boxes never overlap partly.

Three mammals show how the ranks are read. The giant panda and the red panda both eat mostly bamboo and share a common name.

| Rank | Brown bear | Giant panda | Red panda |
|---|---|---|---|
| Class | Mammalia | Mammalia | Mammalia |
| Order | Carnivora | Carnivora | Carnivora |
| Family | Ursidae | Ursidae | Ailuridae |
| Genus | *Ursus* | *Ailuropoda* | *Ailurus* |
| Species | *Ursus arctos* | *Ailuropoda melanoleuca* | *Ailurus fulgens* |

Look for the lowest box shared by each pair. The giant panda and the brown bear meet at the family; either of them meets the red panda only at the order. If the boxes follow descent, this is a prediction: DNA sequences, which have nothing to do with bamboo, should place the giant panda nearer to the bear. They do, and the red panda falls closer to raccoons and weasels. The common name records a similarity in diet and habitat, whereas the classification records kinship.

## Why nested boxes fit descent

Linnaeus built his hierarchy long before Darwin, on a small number of visible characters, and did not explain it by descent. Yet a nested arrangement suited organisms remarkably well. Common descent supplies the reason. When a lineage splits, and its branches split again, all the descendants of a late split are also descendants of the earlier ones. A branching history therefore produces groups within groups, one of the patterns discussed in [evidence for evolution](../mechanisms-of-evolution/evidence-for-evolution.md).

This suggests a criterion for choosing groups. Similarity alone is ambiguous, because teeth and diet may give different boxes. Under the approach called **cladistics**, associated above all with the German entomologist Willi Hennig and widely adopted from the second half of the twentieth century, a group deserves a formal name if it is **monophyletic**: it contains an ancestor and all of its descendants. Such a group is a **clade**. Two kinds of group fail the test:

- a **paraphyletic** group contains an ancestor and some of its descendants, with at least one branch left out;
- a **polyphyletic** group joins members of separate branches and leaves out their common ancestor, usually because of a feature acquired more than once.

## A test case: where are the birds?

Traditional classifications put the living amniotes, vertebrates whose embryos develop inside a membrane called the amnion, into three classes: mammals, reptiles and birds. The figure compares them with the tree.

![On the left, the tree of five groups of living amniotes: crocodilians and birds share the most recent split, turtles branch before them, then lizards and snakes, then mammals. In the middle, the three traditional classes, with Reptilia dashed because birds are left out. On the right, three nested clades, each containing every descendant of one node.](../../../figures/evolutionary-biology/speciation-and-phylogeny/classes-and-clades-of-amniotes.svg)

Crocodilians and birds descend from an ancestor that is not an ancestor of lizards. A crocodile is therefore more closely related to a pigeon than to a lizard, however much it resembles the lizard. The class of reptiles without birds contains the ancestor of the whole branch but omits one of its descendants, so it is paraphyletic. The usual remedy is to widen the group: birds are placed inside the reptiles, in a clade that many authors call Sauropsida. Mammals and birds pass the test as they are. "Warm-blooded animals", mammals plus birds, would be polyphyletic, since the two lineages acquired a high body temperature independently.

How strict is the criterion? With $n$ kinds of organism, the number of possible groups of two or more is

$$2^n - 1 - n,$$

because there are $2^n$ subsets, one of which is empty and $n$ of which have a single member. For the five kinds in the figure this gives $32 - 1 - 5 = 26$. A rooted tree that always splits in two has $n - 1$ nodes, and each node defines one clade: here 4. Descent keeps 4 groups out of 26, and any two of them are either nested or have no member in common. This is why a tree can be turned into boxes without conflict.

## From kingdoms to domains

The highest levels changed most. An early division into plants and animals left fungi and microbes badly placed, and later schemes used several kingdoms. In the 1970s Carl Woese and colleagues compared the sequences of ribosomal RNA, a molecule found in all cellular organisms, and discovered that organisms without a nucleus form two deeply different sets. The result was the rank of domain, with Bacteria, Archaea and Eukarya, described in [microbial diversity and classification](../../microbiology/bacteria/microbial-diversity-and-classification.md). The word "prokaryote" remains useful for a type of cell, but it does not name a clade: archaea share a more recent ancestor with eukaryotes than with bacteria. Whether eukaryotes arose from within the archaea, which would leave two primary domains, is still under discussion, with much recent evidence in favour.

## Limits and common mistakes

**Ranks are not units of measurement.** Being a family means only being placed between an order and a genus. The aardvark is the single living species of its family, while the weevil family has tens of thousands. Counting families is a rough way to compare diversity, and two families in distant groups need not have the same age.

**There are more nodes than ranks.** A tree of only 100 species can have up to 99 nodes, some nested dozens deep. Eight ranks cannot label them all. Many clades, among them Amniota, are therefore often used without a rank, and the PhyloCode, a separate code not yet generally adopted, defines the names of clades by descent alone.

**A name is stable by rule, a group by evidence.** When a species moves to another genus, the first word of its name changes. The lion, described by Linnaeus as *Felis leo*, is now *Panthera leo*. Such changes usually correct a hypothesis about kinship, although taxonomists may agree on a tree and still disagree on how finely to divide it.

**Paraphyletic words can still be useful.** "Fish", "invertebrate" and "protist" describe ways of life or levels of organisation. The mistake is to treat them as branches and to infer kinship from them.

**High and low ranks are not high and low organisms.** The hierarchy orders the size of groups. It says nothing about progress, and every living species has behind it an equally long history.

## Connections

The page takes from [evidence for evolution](../mechanisms-of-evolution/evidence-for-evolution.md) the idea that similarities can be inherited, and turns it into a rule for making groups. What a species is, the unit on which every other rank stands, is discussed in *species concepts*. How to read the tree behind a classification, and which characters reveal a clade, is the subject of *phylogenetic trees*; how the tree is estimated from sequences belongs to *phylogenetic inference*. Independent acquisition of the same feature, the source of polyphyletic groups, returns in *convergent evolution*.
