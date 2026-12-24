---
id: evolutionary-biology/mechanisms-of-evolution/kin-selection
title: "Kin selection"
summary: "Why helping relatives can be favoured: relatedness, Hamilton's rule with its derivation, and social insects."
prerequisites: [evolutionary-biology/mechanisms-of-evolution/fitness-and-adaptation, genetics/classical-genetics/mendels-law-of-segregation]
tags: [kin-selection, hamiltons-rule, relatedness, inclusive-fitness, altruism, eusociality]
aliases: ["selezione di parentela", "selezione parentale", "regola di Hamilton"]
references:
  - title: "Biology 2e, Behavioral Biology: Proximate and Ultimate Causes of Behavior"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66699/index.cnxml"
    license: "CC-BY-4.0"
    note: "Altruism as lower own fitness and higher fitness of another; identity by descent; kin selection in social insects; reciprocity between non-relatives."
  - title: "A quantitative test of Hamilton's rule for the evolution of altruism"
    author: "Markus Waibel, Dario Floreano, Laurent Keller"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3086867/"
    license: "CC-BY-4.0"
    note: "Abstract read: the rule rb - c > 0; simulated foraging robots; the rule predicted the minimum relatedness for altruism to evolve."
  - title: "Biology 2e, Features of the Animal Kingdom"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66577/index.cnxml"
    license: "CC-BY-4.0"
    note: "In bees, wasps and ants males are haploid and develop from unfertilised eggs."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A worker ant spends her life feeding larvae that are not her own. A trait that lowers the reproduction of its bearer should be removed by selection, so how can such behaviour persist? The answer is to follow the allele rather than the individual. An allele that makes its bearer help a relative loses copies through the bearer and may gain copies through the relative, because relatives tend to carry the same alleles. If the gain exceeds the loss, the allele spreads. This process is **kin selection**.

## Altruism and its two quantities

In evolutionary biology a behaviour is called **altruistic** when it lowers the lifetime [fitness](fitness-and-adaptation.md) of the actor and raises that of another individual, the recipient. The word says nothing about intentions: a plant or a bacterium can be altruistic in this sense. Two numbers describe the act:

- $c$, the cost: the fitness the actor loses;
- $b$, the benefit: the fitness the recipient gains.

Both are measured in the same currency, for instance expected offspring.

## Relatedness

The third quantity is the **relatedness** $r$ of the actor to the recipient. Two gene copies are *identical by descent* if they are copies of one ancestral gene in a recent common ancestor. In a diploid population without inbreeding, $r$ is the probability that a gene copy taken at random from the actor has a copy identical by descent in the recipient.

It follows from [segregation](../../genetics/classical-genetics/mendels-law-of-segregation.md). A parent passes a given gene copy to a given child with probability $1/2$, and a copy in the child came from a given parent with probability $1/2$. So each parent–child link on the path between two relatives contributes a factor $1/2$. For a path of $L$ links the contribution is $(1/2)^L$, and contributions of separate paths through different common ancestors are added:

$$
r = \sum_{\text{paths}} \left(\frac12\right)^{L} .
$$

- Parent and child: one path of one link, $r = 1/2$.
- Full siblings: one path of two links through the mother and one through the father, $r = 1/4 + 1/4 = 1/2$.
- Half siblings: one shared parent, $r = 1/4$.
- First cousins: two shared grandparents, four links each, $r = 2/16 = 1/8$.

Relatedness is not "the fraction of DNA in common". Two unrelated members of a species already have most of their sequence in common. What matters is how much more likely than a random member of the population the recipient is to carry the allele.

## Hamilton's rule and its derivation

**Hamilton's rule** says that an allele for helping is favoured when

$$
r b > c .
$$

To derive it, give each individual $i$ a number $g_i$, the fraction of its gene copies at the locus that are the helping allele $A$: $0$, $1/2$ or $1$ in a diploid. The mean of $g$ over the population is the frequency $p$ of $A$. Suppose that individuals interact in pairs, that the tendency to help is proportional to $g$, and that costs and benefits add. If $g_i'$ is the value of the partner of $i$, the fitness of $i$ is

$$
w_i = 1 - c\, g_i + b\, g_i' .
$$

Each individual contributes to the next generation in proportion to $w_i$, and a fraction $g_i$ of the genes it contributes are $A$. With bars for population means, the new frequency is $p' = \overline{w g}/\bar w$, so

$$
\Delta p = p' - p = \frac{\overline{w g} - \bar w\, p}{\bar w} = \frac{\operatorname{Cov}(w, g)}{\bar w} .
$$

Insert the expression for $w_i$. The constant $1$ has no covariance with anything, and

$$
\operatorname{Cov}(w,g) = -c \operatorname{Var}(g) + b \operatorname{Cov}(g', g) .
$$

Now use relatedness. A gene of the partner is identical by descent to one of the actor's genes with probability $r$, and otherwise is like a random draw from the population. The expected value for the partner is therefore

$$
E[g' \mid g] = r g + (1 - r) p ,
$$

which gives $\operatorname{Cov}(g', g) = r \operatorname{Var}(g)$. Substituting,

$$
\Delta p = \frac{\operatorname{Var}(g)}{\bar w}\,(r b - c) .
$$

The first factor is positive as long as both alleles are present, so the sign of the change is the sign of $rb - c$.

## Worked example: full and half siblings

Take $p = 0.1$, $c = 0.1$ and $b = 0.3$, with random mating. Then $\operatorname{Var}(g) = p(1-p)/2 = 0.045$ and $\bar w = 1 + (b - c)p = 1.02$.

If partners are full siblings, $rb - c = 0.15 - 0.10 = 0.05$ and

$$
\Delta p = \frac{0.045}{1.02} \times 0.05 \approx +0.0022 .
$$

If they are half siblings, $rb - c = 0.075 - 0.10 = -0.025$ and $\Delta p \approx -0.0011$. The act is unchanged, with a benefit three times its cost, yet the allele spreads in one case and declines in the other. The threshold is $b/c > 1/r$: more than 2 for full siblings, 4 for half siblings, 8 for first cousins.

![Left: the smallest benefit-to-cost ratio at which helping is favoured, 1/r, against relatedness r; above the curve the helping allele spreads, below it declines, and dots mark cousins, half siblings and full siblings. Right: relatedness of a worker to her sisters in an ant, bee or wasp colony against the number of males the queen mated with, each fathering an equal share; it falls from 0.75 towards 0.25 and is already 0.5 with two males.](../../../figures/evolutionary-biology/mechanisms-of-evolution/hamilton-threshold-and-sister-relatedness.svg)

## Checks on the rule

**Limiting cases.** For $r = 0$ the condition becomes $0 > c$: costly help to random members of the population is not favoured. For $r = 1$, as between cells of one clone, it becomes $b > c$: any help with a net gain is favoured. This is one reason why most cells of an animal body can give up having descendants beyond it.

**An experiment.** Waibel and colleagues let simulated foraging robots evolve for hundreds of generations, setting cost, benefit and relatedness themselves. The rule predicted accurately the minimum relatedness at which altruism evolved, although the "genes" acted on behaviour in complicated ways that the derivation above leaves out.

## Social insects

In **eusocial** species, such as ants, termites and many bees and wasps, some individuals reproduce little or not at all and rear the offspring of others. Ants, bees and wasps are *haplodiploid*: females come from fertilised eggs and are diploid, males from unfertilised eggs and are haploid.

This changes relatedness. A haploid father gives the same complete set of genes to every daughter. A gene of a worker is paternal with probability $1/2$, and then a full sister certainly has it; it is maternal with probability $1/2$, and then she has it with probability $1/2$:

$$
r_\text{sister} = \tfrac12 \times 1 + \tfrac12 \times \tfrac12 = \tfrac34 .
$$

A worker is thus closer to a full sister than to a daughter ($1/2$). It is tempting to stop here and declare the puzzle solved, but three facts stand in the way.

1. A brother receives genes from the mother alone, so $r_\text{brother} = \frac12 \times \frac12 = \frac14$. With equal numbers of sisters and brothers the average is $1/2$, no better than for the worker's own offspring.
2. If the queen mates with $n$ males that father equal shares, two sisters have the same father with probability $1/n$, and $r_\text{sister} = \frac14 + \frac{1}{2n}$. In honeybees, whose queens mate with many males, it is not far above $1/4$.
3. Termites are eusocial with two diploid sexes, while many haplodiploid species are solitary.

Many biologists now give more weight to strict monogamy of the founding pair in the ancestors of eusocial lineages. With one father, a helper is on average as related to siblings as to offspring, $1/2$ in both cases, so that any advantage in the *number* reared at home, thanks to a defended nest or a food store, can tip the balance.

## Common mistakes and limits

- **"Animals must calculate $r$."** They need no such knowledge. A simple rule, such as feeding whatever begs in the nest, directs help to kin if nest-mates usually are kin. Cuckoos exploit exactly this.
- **"Kin selection is for the good of the species."** The rule compares alleles in one population. A helping allele can spread or vanish whatever happens to the species.
- **"All cooperation is kin selection."** Unrelated individuals also cooperate, for example through reciprocity or because helping benefits the helper directly.
- **Forgetting competition.** If the helped relative takes the place of another relative, the net benefit $b$ shrinks. Living near kin is therefore not sufficient by itself.
- **Limits of the derivation.** It assumes that costs and benefits simply add. If the effect of helping depends on what the partner does, $b$ and $c$ are no longer constants. They can be redefined as averages (regression coefficients), but then they vary with $p$. How useful this general form is remains debated.

## Connections

The page extends [fitness](fitness-and-adaptation.md) from an individual's own offspring to effects on relatives. **Inclusive fitness** adds to the offspring an individual would have without help from others the extra offspring that its own help gives to relatives, each weighted by $r$. The covariance form of $\Delta p$ is the argument of [natural selection](natural-selection.md) written for any trait. When success depends on what others do and relatedness is absent, the tool is *evolutionary game theory*.
