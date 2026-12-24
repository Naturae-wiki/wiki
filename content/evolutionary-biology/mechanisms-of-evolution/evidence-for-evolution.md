---
id: evolutionary-biology/mechanisms-of-evolution/evidence-for-evolution
title: "Evidence for evolution"
summary: "Independent lines of evidence for common descent: fossils, anatomy, distribution, DNA and changes observed directly."
prerequisites: [anatomy/body-organization/levels-of-organization]
tags: [evolution, common-descent, fossils, homology, biogeography]
aliases: [prove dell'evoluzione, discendenza comune]
references:
  - title: "Biology 2e, Understanding Evolution"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66518/index.cnxml"
    license: "CC-BY-4.0"
    note: "Lines of evidence: fossils, homologous and vestigial structures, embryos, biogeography and Pangaea, DNA; meaning of theory."
  - title: "Biology 2e, Amphibians"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66590/index.cnxml"
    license: "CC-BY-4.0"
    note: "Tiktaalik: about 375 million years old, gills and lungs, neck, weight-bearing fins."
  - title: "Concepts of Biology, Biological Molecules"
    author: "Samantha Fowler, Rebecca Roush, James Wise"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m45426/index.cnxml"
    license: "CC-BY-4.0"
    note: "Cytochrome c: 104 amino acids in humans; 0, 1 and 44 differences from chimpanzee, rhesus monkey and yeast."
  - title: "Evidence of common descent"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Evidence_of_common_descent"
    license: "CC-BY-SA-4.0"
    note: "Fusion of human chromosome 2, GULO, shared viral insertions, laryngeal nerve, search for Tiktaalik, Antarctic marsupial fossil."
  - title: "Selective bird predation on the peppered moth: the last experiment of Michael Majerus"
    author: "L. M. Cook, B. S. Grant, I. J. Saccheri, J. Mallet"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3391436/"
    license: "CC-BY-3.0"
    note: "Fall of the melanic form near Cambridge from 12 % (2001) to 1 % (2007); dominant allele at one locus."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
**Evolution** is change in the inherited characteristics of a population over generations. **Common descent** is the further claim that different species are branches of the same family tree: go back far enough along the ancestry of a human and of a trout and the two lines meet in one ancestral population. Nobody watched those ancient branchings, so the claim is tested by asking what traces they should have left, and then looking.

The strength of the case lies in the *independence* of the traces. Rocks, skeletons, maps and DNA sequences are studied by different methods, with different sources of error. If common descent were false, there would be no reason for them to agree on the same tree.

## What common descent predicts

Suppose that lineages split and that, after a split, each branch goes on accumulating its own inherited changes. A new character that arises on one branch is handed down to the descendants of that branch and not to the others. Three consequences follow.

1. Shared characters form **groups within groups**, because later branches lie inside earlier ones.
2. Different sets of characters should give **the same grouping**, apart from errors and explainable exceptions, because there was one history.
3. Descendants carry **traces of the past** which their present way of life does not require, because each generation inherits a modified version of what the previous one had.

The figure shows the first consequence with five characters in seven living vertebrates.

![Left, a branching tree of trout, frog, lizard, kangaroo, mouse, macaque and human. Right, a table of five characters in the same species. The "yes" cells form a staircase: every species with flat nails also has a complex placenta, every species with that placenta has hair and milk, and so on. A numbered dot on the tree marks the branch on which each character can have arisen once.](../../../figures/evolutionary-biology/mechanisms-of-evolution/nested-characters.svg)

## Worked example: is the staircase an accident?

The five characters occur in 6, 5, 4, 3 and 2 of the seven species. If characters were handed out to species independently of one another, a column with $k$ entries could be filled in $\binom{7}{k}$ equally likely ways, and the whole table in

$$
\binom{7}{6}\binom{7}{5}\binom{7}{4}\binom{7}{3}\binom{7}{2}=7\cdot21\cdot35\cdot35\cdot21=3\,781\,575
$$

ways. Count the tables in which every column lies inside the previous one. The species missing from the first column can be chosen in 7 ways, the next one to drop out in 6, then 5, 4 and 3: in all $7\cdot6\cdot5\cdot4\cdot3=2520$. The probability is

$$
\frac{2520}{3\,781\,575}\approx 6.7\times10^{-4},
$$

about 1 in 1,500, with only five characters. Listing every table by computer gives the same count.

This calculation needs an honest reading. The characters were picked because they illustrate the pattern well, so the number is not a measured significance. It shows how little freedom a nested pattern leaves. A serious test takes many characters that were *not* chosen in advance, and asks whether separate sets of them give matching trees. Here chance has even less room: seven species can be joined in 10,395 different rooted trees with two branches at each split, and ten species in 34,459,425.

## Fossils

If land vertebrates descend from fish, there should have been animals with a mixture of the two sets of characters, and they should lie in rocks of the right age. Before 2004 the known remains of early four-limbed vertebrates were at most about 365 million years old, while rocks older than about 385 million years had yielded no vertebrates except fish. Palaeontologists therefore searched sediments of intermediate age in the Canadian Arctic and found *Tiktaalik roseae*, about 375 million years (Ma) old. It had gills and fins, but also a mobile neck and fin bones that suggest the fins could bear weight.

*Tiktaalik* need not be the direct ancestor of any living animal. Footprints reported from older rocks in Poland suggest that four-limbed animals already existed when it lived. It shows an intermediate combination of characters, not a missing rung.

## Anatomy and leftovers

The forelimbs of a human, a dog, a bird and a whale do different jobs with the same arrangement: one bone, then two, then a group of small bones, then digits. Structures that are similar because they were inherited from a common ancestor are **homologous**. Similarity can also arise separately, when similar conditions favour similar forms; it is then called **analogous**. The wings of birds and insects are analogous. Bird and bat wings are homologous as forelimbs, but analogous as wings, because flight evolved separately in the two groups.

Leftovers are especially telling, since usefulness does not explain them. Whales have small pelvic bones buried in muscle, with no hind legs to support. In mammals the recurrent laryngeal nerve runs from the brain down to the chest, loops round a great artery and climbs back to the larynx. In a giraffe that detour can reach about 4 m, although the two ends are only a short distance apart. The path makes sense as an inheritance from fish-like ancestors without a neck. A **vestigial** structure is one that has lost its original main function; it may still have another.

## Geographical distribution

Species are not distributed simply according to climate. Oceanic islands have many species found nowhere else, and these resemble the inhabitants of the nearest mainland more than those of similar islands far away. The Galápagos finches, for example, are related to South American birds. Descent from a few colonists, followed by change, accounts for this.

Movements of the continents add another test. Most living marsupials are found in Australia and its surroundings or in the Americas. If the two groups are related by descent and once spread overland, there should be fossil marsupials in Antarctica, which used to join the two regions. One was found on Seymour Island, off the Antarctic Peninsula, in 1982.

## DNA and proteins

DNA is the molecule whose sequence of four kinds of unit is copied from parent to offspring, and in which the composition of proteins is written. The nearly universal code relating the two is itself evidence of shared ancestry. Sequences also allow relationships to be measured. The protein cytochrome *c* has 104 amino acids in humans. The human version differs from that of the chimpanzee at 0 positions, from that of the rhesus macaque at 1 (about 1%), and from that of yeast at 44 (about 42%). This is the order expected from anatomy, obtained without looking at a single bone. One short protein is a coarse ruler, however: zero differences does not mean that two species are identical.

DNA has its leftovers too:

- **A fused chromosome.** Humans normally have 23 pairs of chromosomes, while chimpanzees, gorillas and orangutans have 24. If the ancestor had 24, two must have joined in the human line. Human chromosome 2 matches two separate ape chromosomes, and contains end-type sequences in its middle and the remains of a second centromere, the region by which a chromosome is pulled during cell division.
- **A broken gene.** Humans and other apes and monkeys cannot make vitamin C, because the gene *GULO* is disabled; its remains are still in the genome.
- **Shared viral insertions.** Some viruses insert their DNA into a host chromosome and are occasionally inherited. Humans and chimpanzees carry several of these at matching places. Separate infections would rarely hit the same place, so a single insertion in a common ancestor is the simpler explanation.

## Change observed directly

Evolution within populations can be followed over a human lifetime. Bacterial populations exposed to antibiotics become resistant. Near Cambridge the dark form of the peppered moth (*Biston betularia*), a difference controlled mainly by one gene, fell from about 12% of the moths trapped in 2001 to about 1% in 2007. Such observations show that inherited change happens and how fast. By themselves they do not prove that all living things are related; for that, the historical evidence above is needed.

## Could the evidence have gone the other way?

Yes, and this is what makes it a test. Mammal fossils firmly dated to rocks far older than the first vertebrates would contradict the tree, and so would genes that consistently grouped humans with trout rather than with macaques. Individual conflicts do occur: characters evolve twice or are lost, as limbs were in snakes, and genes sometimes pass between species, especially among bacteria. These exceptions have known mechanisms, which can be checked with further data.

## Common mistakes

- **"It is only a theory."** In science a theory is a tested explanation of many facts, not a guess.
- **"Humans descend from chimpanzees."** The two share an ancestor that lived roughly six million years ago and was neither.
- **"Living species form a ladder."** The trout in the figure is not an ancestor of the frog. Its lineage has been evolving for just as long.
- **"Evolution explains how life began."** It describes what happens once there are entities that reproduce with inheritance.

## Connections

The page starts from the [levels of organisation](../../anatomy/body-organization/levels-of-organization.md), since descent leaves traces at every level, from molecules to whole organisms. It says *that* populations change and share ancestors. The next page, *Natural selection*, asks what drives much of that change. *Species concepts* and *Biological classification* use common descent to define species and groups, *Phylogenetic trees* explains how to read a figure like the one above, and *Fossils and taphonomy* discusses the gaps in the record.
