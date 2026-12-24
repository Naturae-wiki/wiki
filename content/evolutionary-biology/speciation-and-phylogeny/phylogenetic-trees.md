---
id: evolutionary-biology/speciation-and-phylogeny/phylogenetic-trees
title: "Phylogenetic trees"
summary: "How to read a tree of descent: nodes, sister groups, monophyly, homology and shared derived characters."
prerequisites: [evolutionary-biology/speciation-and-phylogeny/biological-classification]
tags: [phylogeny, cladistics, homology, synapomorphy, sister-groups]
aliases: ["Alberi filogenetici", "Albero filogenetico", "Cladogramma"]
references:
  - title: "Biology 2e, Organizing Life on Earth"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66530/index.cnxml"
    license: "CC-BY-4.0"
    note: "Rooted and unrooted trees, branch points, sister taxa, polytomies, rotation at nodes and the meaning of branch length."
  - title: "Biology 2e, Determining Evolutionary Relationships"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66531/index.cnxml"
    license: "CC-BY-4.0"
    note: "Homology and homoplasy, bat and bird wings, clades, shared ancestral and shared derived characters, parsimony."
  - title: "Biology 2e, Reptiles"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66591/index.cnxml"
    license: "CC-BY-4.0"
    note: "Diapsid skull with two openings, strongly modified in birds; separate amniote branches leading to mammals and to birds."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A phylogenetic tree is a diagram of who shares ancestors with whom. It works like a family tree in which the individuals are replaced by lineages: populations that persist through time, occasionally split in two, and go their separate ways. The picture to keep in mind is a branching path walked from the past to the present. What a tree says about kinship lies in the order of the separations, not in where the names happen to be printed.

## The parts of a tree

- **Tips** (or leaves) are the things compared: living species, fossils, larger groups or single genes.
- **Branches** are lineages through time.
- An internal **node** is a split, and stands for the last common ancestor of all the tips beyond it. That ancestor was a population, usually unknown as a fossil.
- The **root** is the oldest node, the last common ancestor of everything on the tree. It gives the tree a direction in time.

In an unrooted tree the direction is missing: it shows which tips group together, but not which split came first. A common way to place the root is to add an **outgroup**, a lineage known from other evidence to have separated before the others separated among themselves.

Two lineages that arise from the same node are **sister groups**. A node with three or more descending branches is a **polytomy**; it usually means that the order of the splits is not known, more rarely that they followed one another too quickly to separate.

## A precise meaning of "more closely related"

Write $\text{MRCA}(X,Y)$ for the most recent common ancestor of $X$ and $Y$. Then $X$ is more closely related to $Y$ than to $Z$ if $\text{MRCA}(X,Y)$ is a descendant of $\text{MRCA}(X,Z)$, that is, if it lies further from the root on the path to $X$.

The definition uses neither resemblance nor the number of nodes between two tips. It also defines the groups. For every node, the ancestor together with all its descendants is a **clade**, or monophyletic group, as in [biological classification](biological-classification.md). A useful test is an imaginary pair of scissors: if one cut through a single branch separates exactly the chosen tips from the root, they form a clade.

![Left: a tree of seven vertebrates with nine numbered characters marked on the branches where they changed. Eight change once; the ninth, a high regulated body temperature, appears separately on the mouse and pigeon branches. Right: the same tree after turning four nodes, with a different order of names and identical relationships.](../../../figures/evolutionary-biology/speciation-and-phylogeny/character-changes-on-a-vertebrate-tree.svg)

## Reading the example

Take the left-hand tree and ask whether the lungfish is closer to the salmon or to the frog. From the lungfish go back to the first node that is also an ancestor of the frog: it is the node just to the left of both. To reach an ancestor of the salmon, one must go back one node more. So the lungfish is more closely related to the frog, and also to the mouse and the pigeon, than to the salmon. "Fish" in the everyday sense, lamprey plus salmon plus lungfish, cannot be separated by one cut: it is paraphyletic.

Is the salmon closer to the lungfish or to the mouse? The names suggest the first, but the most recent common ancestor of salmon and lungfish is the same node as that of salmon and mouse. The two are equally close to the salmon.

The right-hand drawing looks different, and yet it is the same tree. The two branches at a node have no order, so each node can be turned like the joint of a hanging mobile. A tree with $n$ tips that always splits in two has $n-1$ nodes, each with two orientations, hence

$$2^{\,n-1} = 2^{6} = 64$$

drawings of this one tree of seven species. The two in the figure contain the same six clades: the whole set, the jawed vertebrates, lungfish with tetrapods, tetrapods, amniotes, and lizard with pigeon. Four nodes have been turned, and in the second drawing the frog is printed beside the lizard without becoming its closest relative.

## What branch lengths mean

A drawing in which only the order of the splits counts is a **cladogram**, and its branch lengths carry no information. The figure is of this kind. In a **phylogram** the length of a branch is proportional to the amount of change, for example substitutions per site in a gene. In a **chronogram** it is proportional to time, so all living tips lie at the same distance from the root.

A small invented phylogram shows why the distinction matters. Let $A$ and $B$ be sisters, with branches of 0.10 and 0.02 substitutions per site after their split. Let their common stem be 0.01 long, and let $C$, which left at the root, have a branch of 0.03. The distances along the branches are

$$d_{AB} = 0.10 + 0.02 = 0.12, \qquad d_{BC} = 0.02 + 0.01 + 0.03 = 0.06.$$

$B$ differs less from $C$ than from its own sister $A$, because the lineage of $A$ changed quickly. Overall similarity would give the wrong group. Closest and most similar relative coincide reliably only when all lineages change at similar rates.

## Characters: which similarities count

If raw similarity can mislead, what reveals a clade? First, the similarity must be a **homology**: a feature shared because it was inherited from a common ancestor. A similarity that arose separately, or by the loss of a feature in separate lineages, is a **homoplasy**. Homology always refers to a level. The bones in the wing of a bat and in that of a bird are homologous as forelimbs, since the common ancestor had such limbs; as wings they are not, since that ancestor did not fly.

Second, the homology must be new at the right point. Compared with a given ancestor, a character state is either ancestral (**plesiomorphic**) or derived (**apomorphic**). Hennig's rule is that only **shared derived characters**, or **synapomorphies**, are evidence for a clade. The reasoning takes three steps:

1. A change occurs on one branch and is inherited by the lineages beyond it.
2. Tips that share the changed state therefore descend from that branch, unless the change happened again or was reversed.
3. Tips that share the old state have merely kept what an earlier ancestor had. This says nothing about a special relation between them.

In the figure, the amnion (5) unites mouse, lizard and pigeon. Its absence does not unite frog, lungfish and salmon, since absence is the ancestral state. The labels are relative: jaws (1) are derived among all vertebrates and support the clade of six, but within that clade everyone has them and they decide nothing. Hair (8), found here in a single tip, defines that lineage and is equally silent about its relatives. In practice the ancestral state is often inferred by looking at the outgroup, here the lamprey.

## Checking the tree against the characters

Mouse and pigeon share a high, regulated body temperature (9). Could they be sisters? Test the idea by counting the smallest number of changes that each tree needs. On the tree drawn, characters 1 to 8 need one change each and character 9 needs two, which makes 10. On the rival tree, with mouse and pigeon as sisters and the lizard outside, character 9 needs one, but the diapsid skull (6) and uric acid as the main nitrogenous waste (7) now need two each. The total is $6 + 1 + 4 = 11$.

The first tree needs fewer changes, so on these data the shared temperature is best explained as homoplasy. The margin is a single step, and it would vanish if character 7 were removed. Nine characters are only an illustration; the conclusion is accepted because fossils of the two lineages and long DNA sequences agree with it.

## Mistakes and limits

- **Reading along the tips.** Neighbouring names need not be close relatives. Trace back to the nodes.
- **Living species as ancestors.** The lungfish is not an ancestor of the frog. The two share an ancestor that was neither, and both lineages have been changing ever since for the same length of time.
- **"Basal" as "primitive".** The lamprey's lineage left first among these seven, but it carries its own novelties. Which branch looks like a side branch depends on which species were sampled.
- **Trees as facts.** A tree is a hypothesis supported by data to a stated degree.
- **History that is not a tree.** Bacteria exchange genes between distant lineages, and related species may hybridise. The history is then partly a network, and the tree of one gene can differ from the tree of the species, even without exchange, when old variants are sorted differently into the descendants.

Fossils need one more distinction. The **crown group** is the last common ancestor of the living members of a group and all its descendants; the **stem group** consists of extinct relatives closer to that crown than to any other living group. *Archaeopteryx*, usually placed outside the crown of birds, is thus on the bird stem and need not be the ancestor of any bird.

## Connections

This page turns the clades of [biological classification](biological-classification.md) into something that can be read and tested. *Phylogenetic inference* explains how trees are estimated from sequences and how much support each branch has. The *molecular clock* converts branch lengths into dates, and *convergent evolution* studies homoplasies for what they reveal about selection. The *origin of eukaryotes*, the *Cambrian explosion*, *dinosaurs and the origin of birds* and *human evolution* all argue from trees, with stem groups and exchange between lineages playing a large part.
