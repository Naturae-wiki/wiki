---
id: evolutionary-biology/mechanisms-of-evolution/fitness-and-adaptation
title: "Fitness and adaptation"
summary: "How fitness is defined and measured, what counts as an adaptation, and why organisms are not perfectly adapted."
prerequisites: [evolutionary-biology/mechanisms-of-evolution/natural-selection]
tags: [fitness, adaptation, natural-selection, trade-offs, experimental-evolution]
aliases: ["fitness", "idoneità biologica", "adattamento"]
references:
  - title: "Biology 2e, Adaptive Evolution"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66718/index.cnxml"
    license: "CC-BY-4.0"
    note: "Relative fitness as what matters for change; limits to perfection: existing variation, linkage, less fit intermediates, drift and gene flow."
  - title: "A Comparison of Methods to Measure Fitness in Escherichia coli"
    author: "Michael J. Wiser, Richard E. Lenski"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4427439/"
    license: "CC-BY-4.0"
    note: "Fitness components as proxies; competition assay and its formula; 1:100 daily dilution, 6.64 doublings; fitness 1.88 in one population after 50,000 generations."
  - title: "Biology 2e, Birds"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66592/index.cnxml"
    license: "CC-BY-4.0"
    note: "Feathers probably already present in the common ancestor of the two main dinosaur lineages, before birds."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Natural selection](natural-selection.md) needs heritable differences in reproduction. **Fitness** is the number that measures those differences, and an **adaptation** is a kind of trait that selection leaves behind when it acts for many generations. The picture to keep in mind is an account book. Each type of organism pays in some individuals at the start of a generation and draws out some at the start of the next. Strength, speed and long life enter the book insofar as they change that final count.

## Absolute and relative fitness

Take a population with separate generations, counted at the same stage of life each time, for example as newborns. The **absolute fitness** $W$ of a type is the expected number of newborns that one newborn of that type contributes to the next generation. For a type that breeds true and reproduces without a partner it is a product of two components:

$$
W = \ell\, m ,
$$

where $\ell$ is the probability of surviving to reproduce and $m$ the mean number of offspring of a survivor. Both are pure numbers. In a sexual species each parent supplies half of the genes of a child, so each is credited with half of it. The type grows in number if $W > 1$ and shrinks if $W < 1$.

The word *expected* matters. Of two genetically identical seeds, one may fall on rock and the other on soil. They leave different numbers of descendants but have the same fitness, because fitness describes the average result of a type in an environment, not the luck of an individual.

The **relative fitness** $w$ divides every $W$ by that of a reference type, often the best one:

$$
w_i = \frac{W_i}{W_\text{ref}}, \qquad s_i = 1 - w_i ,
$$

where $s_i$ is the **selection coefficient** against type $i$. If $w = 0.95$, then $s = 0.05$: the type leaves 5% fewer descendants per generation than the reference.

## Why only ratios change the composition

Let types $A$ and $B$ have numbers $N_A$ and $N_B$, and frequencies $p$ and $q = 1 - p$. After one generation the numbers are $W_A N_A$ and $W_B N_B$. Dividing both by the total number $N$ of the starting generation, the new frequency of $A$ is

$$
p' = \frac{W_A\, p}{W_A\, p + W_B\, q} = \frac{w_A\, p}{\bar w}, \qquad \bar w = w_A\, p + w_B\, q .
$$

In the second form $W_\text{ref}$ has cancelled from numerator and denominator. A drought that halves both absolute fitnesses halves the population but gives the same $p'$. The change is

$$
p' - p = \frac{p\,(w_A - \bar w)}{\bar w} ,
$$

so a type becomes more common exactly when its fitness is above the mean of the population. The ratio of the two types is simpler still, because the mean cancels:

$$
\frac{p'}{q'} = \frac{w_A}{w_B}\,\frac{p}{q} \quad\Longrightarrow\quad \ln\frac{p_t}{q_t} = \ln\frac{p_0}{q_0} + t \ln\frac{w_A}{w_B} .
$$

With constant fitnesses, the logarithm of the ratio is a straight line in time, and its slope measures relative fitness. These equations hold for types that breed true. When genotypes are reshuffled by sex, *selection at one locus* adds the rules of inheritance.

## Worked example: the better survivor loses

Consider an invented annual plant that fertilises itself, with two true-breeding types counted as seedlings.

| Type | Seedlings | Adults | $\ell$ | Seedlings per adult, $m$ | $W$ | $w$ |
|---|---|---|---|---|---|---|
| $A$ | 500 | 150 | 0.30 | 8 | 2.40 | 1 |
| $B$ | 500 | 200 | 0.40 | 5 | 2.00 | 0.833 |

Type $B$ survives better, yet $A$ has the higher fitness, because its larger number of offspring more than makes up for its deaths. The selection coefficient against $B$ is $s = 0.167$. If $A$ starts at $p = 0.10$, after one generation

$$
p' = \frac{2.40 \times 0.10}{2.40 \times 0.10 + 2.00 \times 0.90} = \frac{0.24}{2.04} = 0.118 .
$$

After ten generations the ratio $p/q$ has been multiplied by $1.2^{10} = 6.19$, from $0.111$ to $0.688$, so $p = 0.688/1.688 = 0.41$. Counting survivors alone would have predicted the opposite result.

![Left: logarithm of the ratio of type A to type B, with A starting at 10%. The lines are straight; the lower the relative fitness of B, the steeper they rise, and equal fitness gives a flat line. Right: young reared for each clutch size in a model where every extra egg lowers the survival of all the chicks. The solid curve peaks at 5 eggs, well below the dashed line on which every chick would survive.](../../../figures/evolutionary-biology/mechanisms-of-evolution/relative-fitness-and-trade-off.svg)

## Measuring fitness

In the field, researchers usually record **fitness components**, such as seeds produced or young fledged. A component is a stand-in for fitness, and the example above shows how one component alone can mislead.

Microbes allow a direct measurement, the **competition assay**. Two strains that can be told apart, for instance by the colour of their colonies, are mixed in one flask and counted at the start and at the end. In work on *Escherichia coli* the result is often given as a ratio of growth rates:

$$
w = \frac{\ln (A_f/A_i)}{\ln (B_f/B_i)} ,
$$

where the subscripts mean initial and final. Suppose (invented counts) that 150 colonies of each strain are found at the start, and 210 of $A$ and 90 of $B$ after three daily cycles in which the culture is diluted 100-fold and regrows. The cells must have multiplied by a further $100^3$ to replace those discarded, so

$$
w = \frac{\ln (210/150) + 3\ln 100}{\ln (90/150) + 3\ln 100} = \frac{14.15}{13.30} = 1.064 .
$$

This $w$ is a ratio of *rates*, not of numbers of descendants per generation, so papers must be read with care. The two scales agree closely here: three cycles are about $3\log_2 100 = 19.9$ doublings, and the log ratio rises by $\ln(210/90)/19.9 = 0.043$ per doubling, near $0.064 \times \ln 2 = 0.044$.

In a long-running experiment with this species, one population reached $w = 1.88$ against its ancestor after 50 000 generations. The figure belongs to that environment, a flask with little glucose; it does not say how the bacteria would do in a gut.

## What counts as an adaptation

An **adaptation** is a heritable trait that spread or is maintained because it raised the fitness of its bearers in a certain environment. The definition contains a claim about history, and so usefulness alone is not enough evidence. Three alternatives must be considered.

- **By-product.** The blood of nearly all vertebrates is red because of how haemoglobin absorbs light. Selection acted on oxygen transport, and the colour came with it.
- **Change of function.** Feathers were probably present in dinosaurs long before birds flew, so flight cannot explain their origin. A trait taken over for a new role is called an **exaptation**; later selection can then refine it for that role.
- **Chance.** Alleles with little effect on fitness can become fixed by *genetic drift*.

Evidence comes from experiments that alter the trait and measure fitness, from comparing the trait with what its supposed function requires, and from independent lineages that evolved similar traits under similar conditions. Some authors use a looser definition, any heritable trait useful in the present environment; it is worth checking which one a text adopts.

## Why organisms are not perfect

- **Trade-offs.** Resources spent on one function are not available for another. Suppose that a bird lays $n$ eggs and each chick survives with probability $1 - n/10$. The young reared are $n(1 - n/10)$, which is greatest at $n = 5$, with $2.5$ survivors. Eight eggs give only $1.6$. The best clutch is neither the largest nor the one with the safest chicks.
- **Available variation.** Selection sorts the variants that exist; it does not produce those that would be useful.
- **History.** New forms are modifications of old ones. If every path to a better design passes through less fit intermediates, selection alone tends to keep the population where it is.
- **Genetic links.** Neighbouring genes are inherited together, and one gene often affects several traits, so a harmful effect can be carried along by a beneficial one.
- **Changing conditions.** Present traits reflect past environments, and other species evolve too.
- **Drift and gene flow** can raise the frequency of alleles that lower fitness locally.

## Common mistakes and limits

- **"The fittest are the strongest."** Fitness counts descendants. A strong animal that leaves none has contributed nothing directly.
- **"Survival of the fittest is circular."** It would be, if fitness were merely the number of offspring observed. As an expected value tied to measurable traits, it gives predictions that can fail.
- **"Fitness is a fixed property."** It depends on the environment, and may depend on how common each type is.
- **"Selection acts for the good of the species."** The equations compare types within a population; a type can spread while the population declines.
- **Averaging over time.** When $W$ varies between generations, growth multiplies. A type with $W = 1.5$ and $0.5$ in alternate years has mean $1$, but every two years its number is multiplied by $0.75$. The geometric mean is the relevant one.

## Connections

This page puts a number on the argument of [natural selection](natural-selection.md). *Modes of selection* treats fitness as a function of a continuous trait, and *selection at one locus* applies $p' = p\,w_A/\bar w$ to diploid genotypes. *Sexual selection* studies the component due to mating success. *Kin selection* extends the account to the descendants of relatives, and *evolution of sex* asks how sexual reproduction persists despite its cost in fitness.
