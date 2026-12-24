---
id: evolutionary-biology/history-of-life/cambrian-explosion
title: "Cambrian explosion"
summary: "The appearance of most animal groups in the fossil record within a few tens of millions of years, and the proposed causes."
prerequisites: [evolutionary-biology/history-of-life/fossils-and-taphonomy, evolutionary-biology/speciation-and-phylogeny/phylogenetic-trees]
tags: [cambrian, animal-evolution, fossil-record, macroevolution, ediacaran]
aliases: [Esplosione cambriana, Radiazione cambriana]
references:
  - title: "Biology 2e, The Evolutionary History of the Animal Kingdom"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66586/index.cnxml
    license: CC-BY-4.0
    note: "Checked: Ediacaran fossils, Cambrian groups, Anomalocaris, trilobites, the environmental, ecological and genetic hypotheses, continuation into the Ordovician."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Rocks older than about 540 million years contain few fossils that anyone would recognise as an animal. Rocks some twenty million years younger contain trilobites, molluscs, echinoderms, worms of several kinds and early relatives of the vertebrates. This contrast is the **Cambrian explosion**: the appearance, within a few tens of millions of years, of most of the major animal groups that fossilise well.

"Explosion" describes geological time, not a moment. Twenty million years is several times longer than the separate history of humans and chimpanzees. The scientific questions are how much of the pattern is real, how fast evolution went, and why it happened then and not much earlier or later.

## What exactly appears

Animals are classified in some thirty phyla, such as arthropods, molluscs and chordates. Each phylum has a characteristic arrangement of the body. For any one of them we must separate three events:

1. **The split of the lineage** from its closest living relative. At that moment the two sister populations were probably very similar, and nobody could have called them different phyla.
2. **The assembly of the body plan**, character by character, along the branch that leads to the living group.
3. **The first fossil** that we can recognise.

The part of a [phylogenetic tree](../speciation-and-phylogeny/phylogenetic-trees.md) made of the last common ancestor of the living members and all its descendants is the **crown group**. Extinct branches that left the lineage after its split from the nearest living relative, but before that common ancestor, form the **stem group**. Many strange Cambrian animals are stem members of familiar groups. *Anomalocaris*, a large predator with compound eyes and spiny front appendages, is usually placed on the stem of the arthropods: it has some arthropod characters and lacks others. Stem fossils matter because they show the order in which the characters of a body plan were added.

The explosion is a statement about events 2 and 3. Event 1 can be older, and for several groups it probably is.

## The sequence in the rocks

The Cambrian period begins at about $539\unit{Ma}$ on current charts; its base has been dated again recently, and one study argues for an age below $533\unit{Ma}$. The record around the boundary runs as follows.

- **Late Ediacaran.** Impressions of soft-bodied organisms shaped like fronds, discs and quilted ovals, from a few millimetres to more than a metre long. Some, such as *Dickinsonia*, are widely regarded as animals; the place of others is disputed. Simple surface trails also occur.
- **Earliest Cambrian.** Burrows become more varied and penetrate the sediment. Small mineralised shells, plates and spines become common. Scratched traces attributed to arthropods are known from about $537\unit{Ma}$.
- **About $521\unit{Ma}$.** The first trilobites, already with a segmented mineralised skeleton and eyes.
- **From about $518\unit{Ma}$.** Deposits with exceptional preservation, first in China and later the Burgess Shale of Canada, show soft-bodied animals of many groups.

![Time runs from left to right, in millions of years before present. Bars show the approximate extent of each kind of evidence and an arrow means that it continues; the two circles mark deposits with exceptional preservation. Different kinds of evidence begin at different times: the arthropod traces come about 16 Myr before the first trilobites.](../../../figures/evolutionary-biology/history-of-life/cambrian-fossil-sequence.svg)

The evidence comes in steps, spread over at least twenty million years, and diversity went on increasing in the Ordovician.

## Is it an artefact of preservation?

[Taphonomy](fossils-and-taphonomy.md) offers an obvious objection. If animals had existed for a long time without hard parts, the origin of skeletons would make a long hidden history suddenly visible. This is partly right: skeletons do improve the record. Two observations limit it.

First, burrows do not need skeletons. An animal that moves through sediment by muscular effort can leave a trace even if its body never fossilises, and complex burrows are absent or rare well below the boundary. Secondly, some Ediacaran deposits preserve soft organisms, algae for example, in fine detail, yet lack clear arthropods. An absence where preservation was good carries more weight than an absence where nothing soft survives.

The argument can be put in numbers. If a lineage leaves recognisable finds at a mean rate $r$, the probability of finding none in a time $g$ is $e^{-rg}$. For a hidden history of $g = 60\unit{Myr}$:

- with $r = 0.02\unit{Myr^{-1}}$, the probability is $e^{-1.2} = 0.30$, so the silence says little;
- with $r = 0.1\unit{Myr^{-1}}$, it is $e^{-6} = 0.0025$, so the silence is strong evidence against such a history.

The conclusion depends on $r$, which was lower for small animals without skeletons than for trilobites. A long history of tiny, rare, soft-bodied ancestors is hard to exclude; a long history of large burrowing arthropods is not.

**Molecular clocks**, which estimate the ages of splits from differences between sequences, often place the first splits among animals well before the Cambrian. This need not contradict the fossils, because clocks date event 1 and fossils date event 3. The estimates also have wide uncertainties. How long the hidden interval was remains debated.

## Worked example: how fast is "explosive"?

Suppose that one ancestral lineage gives rise to $N = 30$ lineages that will become phyla. If each lineage branches at a constant net rate $\lambda$, the expected number grows according to

$$
\frac{\dd N}{\dd t} = \lambda N
\quad\Longrightarrow\quad
N(t) = e^{\lambda t}
\quad\Longrightarrow\quad
\lambda = \frac{\ln N}{t}
$$

With all branching packed into $t = 20\unit{Myr}$,

$$
\lambda = \frac{\ln 30}{20\unit{Myr}} = 0.17\unit{Myr^{-1}},
\qquad
t_2 = \frac{\ln 2}{\lambda} = 4.1\unit{Myr}
$$

One doubling every four million years is enough: $\log_2 30 = 4.9$ doublings. If the splits were instead spread over $100\unit{Myr}$, the rate would be $0.034\unit{Myr^{-1}}$ and the doubling time $20\unit{Myr}$.

**Check.** Five doublings give $2^5 = 32$, close to 30, and $5 \times 4.1 = 20\unit{Myr}$. The number of *splits* is therefore no mystery: a species that divides once in four million years is not extraordinary. What needs explaining is the amount of change in form along the branches, and why so many surviving lineages diverged so far in the same interval. The model counts only lineages and says nothing about form; it also leaves out branches that died out.

## Proposed causes

A good explanation must account for both the diversification and its date. The proposals fall into three families.

- **Environment.** Large, active animals need oxygen, and collagen and muscle work need it too. A rise in oxygen could have removed a limit. The timing and size of the rise in the late Precambrian sea are uncertain, however, and small animals can live with little oxygen. Higher calcium concentrations in sea water may have made mineral skeletons easier to build, and flooded continental margins offered wide shallow habitats.
- **Development.** Animal bodies are patterned by regulatory genes, among them the Hox genes, which specify regions along the main axis. Changes in their use can alter body regions. But much of this genetic toolkit is shared by distantly related phyla, so it was present in their common ancestor, before the body plans appeared. It looks like a precondition more than a trigger.
- **Ecology.** Once some animals eat others, armour, burrowing, speed and better senses can all be favoured, and each change alters selection on other species. Burrowers also stirred and aerated the sea floor, destroying some habitats and creating others. Such feedback can speed up change after it starts, but does not by itself fix the starting date.

These are not exclusive. A common view is that the genetic potential existed, the environment became permissive, and ecological feedback amplified the change. The weight of each part is not settled.

## Common mistakes and limits

- **"Animals began in the Cambrian."** Ediacaran fossils and molecular data indicate older animals.
- **"All phyla appear at once."** First appearances are staggered, and some phyla with small soft bodies have a very poor or much later record.
- **"Cambrian animals were the modern groups."** Many were stem forms, and most classes and orders of today arose later. There were no land vertebrates, for example.
- **"The explosion contradicts gradual evolution."** A million years holds about a million generations of an animal that breeds once a year, and stem fossils show characters accumulating in steps.
- **Reading rank as a natural unit.** "Phylum" is a label given afterwards to lineages that survived and became distinct. Counting phyla partly builds the pattern into the question.

## Connections

The page applies two earlier ideas: the biased sample described in [fossils and taphonomy](fossils-and-taphonomy.md), and the difference between a split and a character change on [phylogenetic trees](../speciation-and-phylogeny/phylogenetic-trees.md). The later history of the groups that appear here includes the *colonisation of land* by arthropods and vertebrates and the *mass extinctions* that removed many of their branches, trilobites among them.
