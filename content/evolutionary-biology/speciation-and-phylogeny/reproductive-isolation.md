---
id: evolutionary-biology/speciation-and-phylogeny/reproductive-isolation
title: "Reproductive isolation"
summary: "The barriers before and after fertilisation that keep species apart, and how incompatibilities between genes can accumulate."
prerequisites: [evolutionary-biology/speciation-and-phylogeny/species-concepts, evolutionary-biology/mechanisms-of-evolution/natural-selection]
tags: [reproductive-isolation, speciation, hybrids, prezygotic-barriers, postzygotic-barriers]
aliases: ["Isolamento riproduttivo", "Barriere riproduttive", "Barriere prezigotiche e postzigotiche"]
references:
  - title: "Biology 2e, Formation of New Species"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66520/index.cnxml
    license: CC-BY-4.0
    note: "Classes of prezygotic and postzygotic barriers; breeding seasons of the two Rana frogs; firefly, damselfly and flower examples."
  - title: "Reproductive isolation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Reproductive_isolation
    license: CC-BY-SA-4.0
    note: "Sea urchin fertilisation, horse and donkey chromosomes, hybrid breakdown, Haldane's rule, Hmr and Lhr, Koopman's selection experiment."
  - title: "Bateson–Dobzhansky–Muller model"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Bateson%E2%80%93Dobzhansky%E2%80%93Muller_model
    license: CC-BY-SA-4.0
    note: "The two-locus model from aabb to AAbb and aaBB, and who described it when."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two related species of frog may live around the same ponds for thousands of years and remain two species. Something prevents their genes from mixing. Usually it is not one wall but a series of leaky fences: they breed in different months, the calls do not attract the other species, few eggs are fertilised, the hybrids are weak. Each fence stops a part of the exchange, and together they may stop nearly all of it.

**Reproductive isolation** is the reduction of gene exchange between populations caused by inherited differences between them. The [biological species concept](species-concepts.md) rests on it. The word *inherited* matters: a mountain range between two populations prevents mating, but if they would mix freely when brought together, they are separated and not reproductively isolated in this sense.

## Barriers before fertilisation

A fertilised egg is a zygote, so barriers that act earlier are called **prezygotic**. In the order in which a pair would meet them:

- **Habitat.** The two groups live or mate in different places within the same region, for example on different soils or different host plants.
- **Time.** They reproduce at different seasons or hours. Of two related American frogs, *Rana aurora* breeds from about January to March and *Rana boylii* from March to May.
- **Behaviour.** Courtship signals are not recognised. Fireflies of different species flash in different patterns, and a female tends to answer her own.
- **Mechanics.** Reproductive parts do not fit, as in some damselflies, or a flower's shape places its pollen on one kind of pollinator and not on another.
- **Gametes.** Sperm and egg, or pollen and stigma, meet but do not fuse. This is important in animals that release gametes into the sea. In one comparison of sea urchins, sperm that fertilised all the eggs of their own species fertilised only $1.5\%$ of those of another.

## Barriers after fertilisation

**Postzygotic** barriers act on the hybrid or its descendants.

- **Hybrid inviability:** the embryo dies or the hybrid survives poorly.
- **Hybrid sterility:** the hybrid lives but produces few or no working gametes. A mule receives $32$ chromosomes from the horse and $31$ from the donkey, $63$ in all, and they fail to pair properly when gametes form. Fertile mules are rare exceptions.
- **Hybrid breakdown:** the first generation is healthy, but its offspring, which inherit new mixtures of the two genomes, are weak or sterile.
- **Ecological failure:** the hybrid is healthy in the laboratory but, being intermediate, does badly in the habitats of both parents.

Postzygotic barriers waste more: the parents have already spent gametes, time and care on offspring that leave few descendants.

## Measuring barriers that act in sequence

Let $b_i$ be the strength of barrier $i$: the fraction by which it reduces success between species, compared with success within a species, among the cases that got past the earlier barriers. A value of $0$ means no barrier and $1$ a complete one. The fraction that passes barrier $i$ is $1-b_i$, so after $n$ barriers the remaining fraction is a product, and the total isolation is

$$
B = 1 - \prod_{i=1}^{n} (1-b_i).
$$

Take two imaginary plants with barriers $0.6$ (habitat), $0.5$ (flowering season), $0.7$ (pollinator), $0.3$ (pollen on the stigma) and $0.4$ (hybrid sterility). The exchange left is

$$
0.4 \times 0.5 \times 0.3 \times 0.7 \times 0.6 = 0.0252,
$$

so $B = 0.975$. No single barrier exceeds $0.7$, yet $97.5\%$ of the potential exchange is stopped.

The contributions are unequal. Habitat removes $60$ percentage points, while hybrid sterility, with a strength of $0.4$, removes only $0.4 \times 4.2 = 1.7$ points, because just $4.2\%$ reached it. If it acted alone it would remove $40$. Early barriers therefore tend to account for most of the *present* isolation, but this does not show that they evolved first.

![Two panels. Left, bars showing the exchange left after each barrier of the example: 100, 40, 20, 6, 4.2 and 2.52 per cent, with a dashed line between barriers before and after fertilisation. Right, the expected number of incompatible gene pairs against the number K of substitutions: the curve rises from 0.50 at K equal to 100 to 1.99 at 200, four times as much, while a straight line only doubles.](../../../figures/evolutionary-biology/speciation-and-phylogeny/barriers-in-sequence-and-snowball.svg)

## How can hybrid failure evolve?

Hybrid death or sterility poses a puzzle for [natural selection](../mechanisms-of-evolution/natural-selection.md). Suppose one gene with versions $A_1$ and $A_2$ made the mixed type $A_1A_2$ sterile. A population of $A_1A_1$ could hardly change to $A_2A_2$: the first carriers of $A_2$ would be sterile $A_1A_2$ individuals.

The way out needs at least two genes. It was described by William Bateson in 1909 and independently by Theodosius Dobzhansky in 1934, and was later developed by Hermann Muller.

1. The ancestral population is $aabb$. It splits in two.
2. In population 1 a new version $A$ arises and spreads until all are $AAbb$. Every step, $aabb \rightarrow Aabb \rightarrow AAbb$, is healthy, because $A$ works well with $b$.
3. In population 2 a new version $B$ spreads until all are $aaBB$. It works well with $a$.
4. A cross gives $AaBb$. Here $A$ and $B$ meet in one body for the first time. Selection has never tested this combination, and it may fail.

Neither population passed through an unfit state, and nothing favoured hybrid failure as such. It is a by-product of separate change, whether $A$ and $B$ spread by selection or by chance. In fruit flies, the genes *Hmr* of *Drosophila melanogaster* and *Lhr* of *Drosophila simulans* are a known case: each functions in its own species, and together they contribute to the death of hybrid males.

## Why incompatibilities can snowball

Let $K$ be the total number of genes at which one population or the other has replaced its old version. Consider any two of these genes and ask how many untested combinations they offer.

- If the replacements happened in different populations, new $A$ has never met new $B$: one combination.
- If both happened in population 1, first $A$ and then $B$, then $B$ spread when $a$ was already gone. New $B$ has never met old $a$, which population 2 still carries: again one combination.

So each pair gives one untested combination, and there are $K(K-1)/2$ pairs. If each is harmful with a small probability $p$, the expected number of incompatibilities is

$$
I = p\,\frac{K(K-1)}{2} \approx \frac{pK^2}{2}\quad\text{for large } K .
$$

With $p = 10^{-4}$, $K = 100$ gives $I = 10^{-4} \times 4950 = 0.50$, and $K = 200$ gives $10^{-4} \times 19\,900 = 1.99$. Twice the divergence brings four times the incompatibilities, hence the name *snowball*.

**Check.** For $K = 1$ the formula gives zero, as the argument requires: one changed gene has no changed partner. If only new-with-new combinations counted, with $K/2$ changes on each side, there would be $K^2/4$ pairs: about half as many, but still growing as the square.

The model leaves things out. It assumes a constant $p$, independent pairs, and no exchange during divergence. It counts incompatibilities, not their effects: one may kill every hybrid while another is barely noticeable, so isolation itself need not follow a square law.

## Haldane's rule and reinforcement

When only one sex of the hybrids is missing, rare or sterile, it is usually the sex with two different sex chromosomes: males in mammals and fruit flies, females in birds and butterflies. This is **Haldane's rule**. A leading explanation is that many incompatible versions are recessive, that is, hidden by a second working copy. An XX hybrid has two X chromosomes and can mask a harmful X-linked version; an XY hybrid cannot. Other causes contribute, and their weight varies among groups.

If hybrids do poorly, individuals that mate within their own group leave more descendants, so selection can strengthen prezygotic barriers where the two groups meet. This is **reinforcement**. In a laboratory experiment with two fruit fly species, hybrids were removed every generation; their share fell from about half to below $5\%$ within a few generations.

## Common mistakes

- **"Barriers exist to keep species pure."** They mostly arise as side effects of divergence. Only reinforcement involves selection against hybridising itself.
- **"Isolation is all or nothing."** Strengths range from $0$ to $1$ and may differ between the two directions of a cross.
- **"Barrier strengths add up."** They multiply as leftovers: $0.6$ and $0.5$ give $0.8$, not $1.1$.
- **"A fertile hybrid in a zoo proves a single species."** Captivity removes barriers of habitat, season and choice.
- **"Isolation is permanent."** Barriers that depend on the environment can weaken. If murky water hides the colours by which fish choose mates, two species may merge again.

## Connections

The page builds on [species concepts](species-concepts.md) and [natural selection](../mechanisms-of-evolution/natural-selection.md). *Speciation* uses these barriers to explain how one species becomes two, with and without geographic separation, and treats hybrid zones and polyploidy. *Gene flow and population structure* describes the exchange that barriers reduce, and *meiosis* explains the chromosome pairing that fails in many sterile hybrids.
