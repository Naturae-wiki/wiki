---
id: evolutionary-biology/mechanisms-of-evolution/natural-selection
title: "Natural selection"
summary: "Variation, inheritance and unequal reproduction are enough to change a population: the logic of the argument and measured examples."
prerequisites: [evolutionary-biology/mechanisms-of-evolution/evidence-for-evolution]
tags: [evolution, natural-selection, inheritance, variation, peppered-moth]
aliases: [selezione naturale]
references:
  - title: "Selective bird predation on the peppered moth: the last experiment of Michael Majerus"
    author: "L. M. Cook, B. S. Grant, I. J. Saccheri, J. Mallet"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3391436/"
    license: "CC-BY-3.0"
    note: "Counts of moths released and eaten 2002-2007, daily selection 0.091 (0.028-0.157), local melanic frequency, single dominant allele."
  - title: "Biology 2e, Understanding Evolution"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66518/index.cnxml"
    license: "CC-BY-4.0"
    note: "Darwin and Wallace 1858, Malthus, the three principles, Grants' finches on Daphne Major, resistance not caused by the antibiotic."
  - title: "Peppered moth evolution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Peppered_moth_evolution"
    license: "CC-BY-SA-4.0"
    note: "First live dark specimen in Manchester 1848, 98 % dark in 1895; inserted mobile element at the cortex gene."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Take a population whose members differ from one another. Suppose that some of the differences are passed on to offspring, and that individuals with certain characteristics leave more offspring than the others. Then the next generation cannot have quite the same composition as this one: the characteristics of the more prolific parents will be more common in it. This is **natural selection**. Nothing chooses, plans or aims. The word names a consequence of differences in reproduction.

Charles Darwin and Alfred Russel Wallace reached the idea independently, and their papers were presented together in London in 1858. Both had been struck by Thomas Malthus's essay on human population: more young are produced than can survive, so survivors are a subset, and not necessarily a random one.

## Three conditions

Selection changes a population in a character when three conditions hold together.

1. **Variation.** Individuals differ in the character.
2. **Inheritance.** Offspring resemble their parents in it more than they resemble the population at large.
3. **Unequal reproduction.** The character is associated, for a causal reason, with the number of offspring left.

The third includes survival, because an animal that dies before breeding leaves no offspring, but it also includes finding a mate and fertility. If the association with offspring number is accidental, the population may still change, but the process is *genetic drift* and not selection.

Scarce resources, the "struggle for existence", are a common cause of the third condition rather than a fourth one. In a population growing without limits, a type that breeds faster still increases its share.

## From words to a formula

The argument can be made exact with the simplest population: two types, A and B, that reproduce once and die. Let $p$ be the fraction of type A, and let $w_1$ and $w_2$ be the average numbers of offspring left by an A and by a B. In a population of $N$ parents, those of type A leave $Npw_1$ offspring and those of type B leave $N(1-p)w_2$. The average per parent is

$$
\bar w = p\,w_1+(1-p)\,w_2 ,
$$

and the fraction of the offspring that have an A parent is

$$
p_\mathrm{s}=\frac{Npw_1}{N\bar w}=\frac{p\,w_1}{\bar w}.
$$

Now include inheritance. Suppose that an offspring takes its parent's type with probability $h$, and otherwise has a type drawn at random with the old frequencies, so that it is A with probability $p$. Then $h=1$ is perfect inheritance and $h=0$ is none. The new fraction of A is

$$
p'=h\,p_\mathrm{s}+(1-h)\,p \quad\Longrightarrow\quad \Delta p=p'-p=h\,(p_\mathrm{s}-p).
$$

To find the bracket, write $p_\mathrm{s}-p=p\,(w_1-\bar w)/\bar w$ and note that $w_1-\bar w=(1-p)(w_1-w_2)$. Therefore

$$
\boxed{\;\Delta p = h\;p(1-p)\;\frac{w_1-w_2}{\bar w}\;}
$$

The three conditions are the three factors: inheritance $h$, variation $p(1-p)$, and unequal reproduction $w_1-w_2$. If any one is zero there is no change, and if all three differ from zero there must be. All the quantities are pure numbers, and multiplying both $w$ by the same constant changes nothing: only relative reproduction counts. The formula gives the expected change; in a finite population chance is added to it.

**Example.** Let 300 of 1,000 parents be of type A, with $w_1=1.5$ and $w_2=1.0$. Then $\bar w=0.3\times1.5+0.7\times1.0=1.15$. With $h=1$,

$$
\Delta p=0.3\times0.7\times\frac{0.5}{1.15}=0.091,
$$

and A rises from 30% to 39.1%. The direct count agrees: 450 of the 1,150 offspring have an A parent, and $450/1150=0.391$. With $h=0.5$ the rise is half as large, to 34.6%. With $h=0$ the parents still reproduce unequally, but nothing is transmitted and the next generation again has 30%.

## A measured case: the peppered moth

The peppered moth (*Biston betularia*) flies at night and spends the day resting on trees. It has a pale speckled form and a dark one, called *carbonaria*. In industrial Britain, where soot blackened the bark, the dark form went from a first live specimen caught in Manchester in 1848 to about 98% of the moths there in 1895. When the air became cleaner the trend reversed.

- **Variation:** the two forms occur in the same populations.
- **Inheritance:** the difference is controlled mainly by one gene, with the dark allele dominant. The dark allele carries a stretch of mobile DNA inserted in the gene *cortex*.
- **Unequal reproduction:** the proposed cause was that birds find more easily the moths that do not match the bark.

The third point was tested by Michael Majerus near Cambridge, in unpolluted countryside, between 2002 and 2007. Moths were released at night, at low density, on branches of the kind they naturally use, and those missing four hours after sunrise were counted as eaten. Birds were seen taking about a quarter of the missing ones. Adding up the six years gives this table.

| Form | Released | Eaten | Survived |
|---|---|---|---|
| Pale | 4,522 | 963 | 78.7% |
| Dark | 342 | 100 | 70.8% |

The ratio of the survivals is $0.708/0.787=0.90$: on each day dark moths had about 10% less chance of surviving. The published analysis, which allows for differences between years, gives a reduction of 9.1%, with a 95% confidence interval from 2.8% to 15.7%. The interval excludes zero, though it is wide, because few dark moths were released. In 2006 dark moths even survived slightly better; with only 34 of them, that is within the play of chance.

![Left, daily survival of pale and dark moths in each year from 2002 to 2007: pale moths survive better in five of the six years, and 2006 is the exception. Right, the formula of the text iterated for 60 generations from p = 0.1 with a reproductive ratio of 1.2. With perfect inheritance the favoured type exceeds 0.9 after 25 generations, with h = 0.5 it takes about twice as long, and without inheritance it stays at 0.1.](../../../figures/evolutionary-biology/mechanisms-of-evolution/moth-survival-and-spread.svg)

**Check against the wild population.** If selection acts as measured, the dark form should have been declining nearby, and it was: from about 12% of trapped moths in 2001 to about 1% in 2007. The size is harder to compare. The authors estimate a disadvantage of 0.1 to 0.2 per generation from the longer decline. With one generation a year, breeding true, a disadvantage of 0.2 would bring 12% down to 3.5% in six years, and 0.1 to 6.8%. The observed fall was steeper, but when dark moths are few the trap frequencies are uncertain, and moths also arrive from elsewhere. Direction and order of magnitude agree; a precise match should not be claimed.

## Two more examples

**Finches in changing conditions.** Peter and Rosemary Grant followed the medium ground finch on the Galápagos island of Daphne Major for decades. Beak size varies and is inherited. After a very wet El Niño period, small soft seeds were abundant and large hard ones scarce; birds with smaller beaks did better and the average beak became smaller. When larger seeds became more available the trend stopped. The favoured form depends on the circumstances, not on a general scale of quality.

**Antibiotic resistance.** Imagine $10^8$ bacteria, of which 10 happen to carry a mutation that makes them resistant. A drug spares the resistant cells and one in a million of the others. About 10 resistant and 100 sensitive cells are left, so the resistant fraction has jumped from $10^{-7}$ to $10/110\approx9\%$ in one treatment. After regrowth, a second identical treatment would leave a population that is more than 99.99% resistant. In this example the drug did not produce the resistance: it changed which cells had descendants. Experiments have shown that such mutations are present before exposure. Bacteria can also receive resistance genes from other cells.

## What selection does and does not do

Selection by itself sorts existing variation; new variants come from mutation, and sexual reproduction recombines them. Mutations arise without regard to whether they would be useful, while their fate is far from random. Cumulative selection can therefore build complex structures in many steps, provided that the intermediate steps are not eliminated on the way.

The simple model has limits. It assumes separate generations, constant $w_1$ and $w_2$, and types that pass from one parent to its offspring. With two parents and dominance, as in the moth, the frequency of the *allele* has to be followed. Selection may also favour a type only while it is rare, or favour intermediate individuals. Finally, natural selection is one cause of evolution among several: mutation, drift and migration also change populations.

## Common mistakes

- **"Individuals adapt by evolving."** No moth became darker. The proportions in the population changed.
- **"Organisms change because they need to."** Need does not create variation. A population without suitable variants may decline or disappear.
- **"The strongest survive."** What counts is offspring left. A long-lived animal that never breeds, and helps no relatives to breed, contributes nothing to later generations.
- **"Selection acts for the good of the species."** A variant can spread although it makes the population as a whole less numerous.
- **"Selection always means evolution."** Without inheritance, survivors differ from the dead and the next generation is unchanged.

## Connections

The [evidence for evolution](evidence-for-evolution.md) shows that populations change and share ancestors; this page gives one mechanism, the one that explains the fit between organisms and their surroundings. *Fitness and adaptation* defines $w$ with care and asks which characters are really adaptations. *Modes of selection* extends the argument to continuous characters such as beak size, and *Selection at one locus* replaces the two types with alleles in organisms with two parents. *Coevolution* considers the case in which the environment that selects is another evolving species.
