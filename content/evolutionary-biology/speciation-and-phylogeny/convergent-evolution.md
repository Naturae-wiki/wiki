---
id: evolutionary-biology/speciation-and-phylogeny/convergent-evolution
title: "Convergent evolution"
summary: "Similar solutions reached independently by distant lineages, and how to tell them from similarity by descent."
prerequisites: [evolutionary-biology/speciation-and-phylogeny/phylogenetic-trees, evolutionary-biology/mechanisms-of-evolution/natural-selection]
tags: [convergence, homoplasy, homology, parsimony, adaptation]
aliases: ["Convergenza evolutiva", "Evoluzione convergente"]
references:
  - title: "Biology 2e, Determining Evolutionary Relationships"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66531/index.cnxml"
    license: "CC-BY-4.0"
    note: "Homologous and analogous traits, homoplasy, bat and bird wings, dolphins and fish, parsimony."
  - title: "Concepts of Biology, Evidence of Evolution"
    author: "Samantha Fowler, Rebecca Roush, James Wise"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m45491/index.cnxml"
    license: "CC-BY-4.0"
    note: "White winter coats of the arctic fox and ptarmigan as convergence under similar selection."
  - title: "Biology 2e, Reptiles"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66591/index.cnxml"
    license: "CC-BY-4.0"
    note: "Pterosaur wing on the fourth finger; hollow bones of pterosaurs and birds as convergence; place of dinosaurs and birds."
  - title: "Biology 2e, Mammals"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66593/index.cnxml"
    license: "CC-BY-4.0"
    note: "Four-chambered hearts of birds and mammals as convergent."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two species can resemble each other for two quite different reasons. They may have inherited the likeness from a common ancestor, or their lineages may have arrived at it separately. The second case is convergent evolution. The picture to keep in mind is two walkers who start in different valleys and reach the same pass: meeting there says something about the shape of the land, not about where they came from.

## Homology, analogy and homoplasy

A similarity between two species is **homologous** if their most recent common ancestor already had the feature and both inherited it, perhaps with modifications. It is a **homoplasy** if the feature, in the form they share, was absent from that ancestor or was lost and regained on the way. Convergence is the main source of homoplasy; the return of a lineage to an older state, called reversal, is another. **Analogous** structures are those that serve a similar function without being inherited as such from a common ancestor.

The statement is always about a feature at a given level of description. The wing of a bat and the wing of a bird are homologous *as forelimbs*: both contain a humerus, a radius and an ulna, inherited from an early four-limbed ancestor. They are convergent *as wings*, because that ancestor did not fly. The question "are these homologous?" has no answer until one adds "as what?".

Some authors reserve **parallel evolution** for similar changes that start from similar ancestors or use the same genes, and convergence for changes from different starting points. The boundary is not sharp, and usage varies.

## Why distant lineages arrive at similar forms

Three ingredients act together.

1. **Similar selection.** If two populations face the same problem, [natural selection](../mechanisms-of-evolution/natural-selection.md) can favour the same kind of variant in both. The arctic fox and the ptarmigan, a mammal and a bird, both turn white in winter. One covering is fur and the other feathers, but on snow each conceals its owner.
2. **Few workable solutions.** Physics narrows the choice. A body moving fast through water loses energy to drag, and a smooth body that tapers towards the tail loses less. Tunas and dolphins share this outline, although dolphins descend from land mammals.
3. **Shared raw material.** Related organisms inherit similar genes and patterns of development, so some variants arise more readily than others. This makes repeated change more likely among relatives and blurs the boundary with parallel evolution.

None of this is foresight. In each lineage, variants that happened to leave more descendants became common; the likeness is a by-product of two separate histories. Chance also produces matches, above all in characters with few possible states, so a similarity is not proof of adaptation.

## Recognising convergence on a tree

The main test uses [phylogenetic trees](phylogenetic-trees.md). Build the tree from other evidence, place the character on its tips, and ask how many changes are needed. If the smallest number includes several separate gains, the trait is inferred to be convergent.

![Tree of nine tetrapods. Bat, pterosaur and pigeon (filled circles) fly under their own power. Numbered bars mark three separate gains of flight. Open circles are lineages that would need to have lost flight if it had been gained only once, in the ancestor of all amniotes.](../../../figures/evolutionary-biology/speciation-and-phylogeny/powered-flight-gains-on-a-tetrapod-tree.svg)

Take powered flight on the tree in the figure. Three tips fly: bat, pterosaur and pigeon.

- **Separate gains.** One change on each of the three branches: $3$ changes.
- **One gain in the ancestor of all three.** That ancestor is also the ancestor of the mouse, lizard, crocodile, *Triceratops* and *Apatosaurus*, each on its own branch. All five lineages must then lose flight: $1 + 5 = 6$ changes.
- **One gain for pterosaurs and birds, another for bats.** The two dinosaur branches must lose flight: $1 + 2 + 1 = 4$ changes.

A computer search through all assignments of states to the ancestors confirms that three is the minimum. Parsimony alone is a modest argument, since it weighs gains and losses equally. If a gain counted $w$ times as much as a loss, the three histories would cost $3w$, $w + 5$ and $2w + 2$. Two gains would become cheaper than three when $w > 2$, and a single origin would become the cheapest of all when

$$w + 5 < 2w + 2 \quad\Rightarrow\quad w > 3 .$$

The conclusion therefore needs independent support, and anatomy gives it.

## Differences in detail

Convergent structures tend to agree in what the function demands and to differ in how they are built. The bat wing is a membrane stretched over several long fingers. The pterosaur wing was a membrane carried mainly by one enormously long fourth finger. The bird wing is a surface of feathers on an arm whose hand bones are reduced and partly fused. Three constructions of one aerofoil are what separate origins predict; inheritance from one flying ancestor would lead us to expect a common plan.

Three kinds of evidence are therefore combined: the position on the tree, the structure and its development, and fossils, which may show relatives of each group without the trait. The four-chambered hearts of birds and mammals, for instance, look alike, but the two groups descend from separate lines of early amniotes.

## Convergence in sequences

Molecules converge too, and here chance can be estimated. Suppose two lineages each have a probability $p = 0.02$ of a substitution at a given DNA site since they separated, independently, with the three possible new bases equally likely. The probability that both change to the same base is

$$P = p^2 \times \tfrac13 = \frac{0.0004}{3} \approx 1.3\times10^{-4} .$$

Over $3000$ sites that gives about $0.4$ matching changes without any selection. One shared substitution is thus weak evidence of adaptation. If $p$ rises to $0.2$, the same formula gives $40$: matches grow with the square of the divergence. This is why long, fast-changing branches can be drawn together wrongly on a tree, an error called long-branch attraction. The model ignores repeated changes at a site, so it holds only for small $p$.

## Repetition as a natural experiment

Because convergent origins are independent, they work as replicates. Suppose that six lineages have separately entered caves and that eye size has decreased in all six. If increase and decrease were equally likely, the probability of six changes in one direction, whichever it is, would be

$$2 \times \left(\tfrac12\right)^6 = \tfrac{1}{32} \approx 0.031 .$$

Six cave *species* descended from one cave ancestor would count as a single case, however many there were. The unit of evidence is the origin, not the species. The result also does not say why eyes shrink: selection against a costly organ and the accumulation of mutations no longer removed by selection both predict it.

## Common mistakes

- **"Similar means related."** Dolphins resemble tunas in outline, but share with other mammals lungs, milk and warm blood.
- **"Convergent means identical."** The likeness is partial, and the details betray the separate origins.
- **"A trait is either homologous or convergent."** Wings show that both can be true at different levels.
- **"Convergence shows evolution is predictable."** Some solutions recur; many occur once. Counting only the repeated ones is a biased sample.

The test also depends on the tree. If the tree is wrong, a homologous trait can look convergent, or the reverse; characters suspected of convergence should not be the only ones used to build it.

## Connections

Convergence is the main complication in reading [phylogenetic trees](phylogenetic-trees.md) and one of the clearest signs of [natural selection](../mechanisms-of-evolution/natural-selection.md) at work, because it links a form to a circumstance more than once. The statistical treatment of homoplasy belongs to *building phylogenetic trees*. The three origins of flight lead to the history of one of them, told in *dinosaurs and the origin of birds*.
