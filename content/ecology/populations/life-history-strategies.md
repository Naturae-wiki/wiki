---
id: ecology/populations/life-history-strategies
title: "Life-history strategies"
summary: "Trade-offs between growth, survival and reproduction: many small offspring or a few large ones, once or repeatedly."
prerequisites: [ecology/populations/survivorship-and-life-tables, evolutionary-biology/mechanisms-of-evolution/natural-selection]
tags: [ecology, life-history, trade-offs, reproduction, natural-selection]
aliases: [strategie vitali, cicli vitali e compromessi, semelparità e iteroparità]
references:
  - title: "Biology 2e, Life Histories and Natural Selection"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66688/index.cnxml"
    license: "CC-BY-4.0"
    note: "Energy budgets, fecundity against care, seeds of orchids and coconuts, Chinook salmon and bamboo as semelparous, shorter life of mating male fruit flies (1981 study)."
  - title: "Biology 2e, Population Dynamics and Regulation"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66691/index.cnxml"
    license: "CC-BY-4.0"
    note: "The r- and K-selection scheme, the mixed case of oaks, and why the scheme gave way to models based on age-specific mortality."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An orchid releases a multitude of tiny seeds with almost no food reserve; a coconut palm makes far fewer, each with a large store. A Chinook salmon (*Oncorhynchus tshawytscha*) breeds once and dies; a pronghorn (*Antilocapra americana*) breeds in one season after another. An organism that matured at birth, bred without pause, had many large young and never died would leave more descendants than any of them. None exists, because energy, time and tissue used for one purpose are not available for another. The **life history** of an organism is its schedule of growth, reproduction and death, and the study of life histories asks which compromises [natural selection](../../evolutionary-biology/mechanisms-of-evolution/natural-selection.md) favours in given conditions.

"Strategy" is a technical word here. It means an inherited pattern of allocation, not a plan. Variants whose schedules leave more descendants become more common; no individual chooses, and nothing is done for the good of the species.

## Fitness from a life table

A schedule can be described by the columns of a [life table](survivorship-and-life-tables.md): $l_x$, the probability of surviving to age $x$, and $m_x$, the daughters born at that age. If a heritable variant has its own $l_x$ and $m_x$, its numbers eventually multiply each year by the factor $\lambda$ that solves

$$
\sum_x \lambda^{-x}\, l_x m_x = 1 .
$$

In a constant environment without crowding, the variant with the largest $\lambda$ spreads. This gives a common currency: a lower survival can be weighed against a higher fecundity. In a population that is neither growing nor shrinking, $\lambda = 1$, and under simple forms of density dependence the comparison reduces to the net reproductive rate $R_0 = \sum_x l_x m_x$.

A **trade-off** is a constraint that links the terms: an increase in one lowers another. There are three main ones, between present reproduction and later survival, between number and size of offspring, and between early and late reproduction. In *Drosophila melanogaster*, for example, males kept with females that would mate lived shorter lives than males kept with females that would not.

## How many offspring at a time

Consider an invented bird that lays $n$ eggs a year. The parents can collect only a certain amount of food, so the more chicks there are, the less each gets. Suppose that a chick survives to breed at age one with probability $0.3\,(1 - n/16)$. Half of the chicks are female, so the daughters recruited per mother each year are

$$
b(n) = \tfrac12\, n \times 0.3\left(1 - \frac{n}{16}\right) = 0.15\,n - 0.009375\,n^2 .
$$

Setting $\dd b/\dd n = 0.15 - 0.01875\,n = 0$ gives $n = 8$, with $b = 0.60$. A clutch of 12 yields only $0.45$: more eggs, fewer survivors. The clutch that maximises the recruits from one brood is called the **Lack clutch**, after the ornithologist David Lack.

This takes account of the chicks only. Suppose that feeding them also costs the mother, whose chance of surviving to the next year is $0.6 - 0.03\,n$. When breeding starts at age one, and an adult's survival and fecundity do not depend on her age, each female is replaced next year by $b(n)$ daughters plus herself if alive:

$$
\lambda(n) = b(n) + 0.6 - 0.03\,n .
$$

The derivative is now $0.12 - 0.01875\,n$, and the maximum moves to $n = 6.4$. Among whole numbers, $\lambda(6) = 0.983$, $\lambda(7) = 0.981$ and $\lambda(8) = 0.960$. The best clutch is 6, smaller than the most productive one. The two extra eggs would gain $0.0375$ daughters and cost $0.06$ of the mother's survival.

![Left: daughters recruited per mother against clutch size form a hump with its top at 8 eggs; when the mother's survival is added, the top of the dashed curve lies at 6.4. Right: surviving offspring per brood against investment per offspring are zero at 2 units, highest at 4 and then decline slowly.](../../../figures/ecology/populations/clutch-and-offspring-size-optima.svg)

## Many small or a few large

Now fix the energy spent on a brood, $R$, and divide it into offspring that receive $m$ each. Their number is $R/m$. Below some minimum $m_0$ an offspring cannot live; above it, more provisions improve survival, but with diminishing returns. A simple function with these properties is $S(m) = 1 - m_0/m$. The survivors of the brood number

$$
W(m) = \frac{R}{m}\left(1 - \frac{m_0}{m}\right), \qquad
\frac{\dd W}{\dd m} = \frac{R}{m^3}\,(2m_0 - m) .
$$

The best investment is $m = 2m_0$. With $R = 100$ and $m_0 = 2$ energy units:

| $m$ | offspring | survival | survivors |
|---|---|---|---|
| 3 | 33.3 | 0.33 | 11.1 |
| 4 | 25 | 0.50 | 12.5 |
| 8 | 12.5 | 0.75 | 9.4 |

The best size does not contain $R$. In this model a mother with twice the resources should make twice as many offspring, not larger ones. The result fails if survival also depends on the number of siblings, as it often does where parents feed the young.

What shifts the optimum is $S(m)$. Where a small reserve makes little difference, because survival depends mostly on landing in a suitable place, a small $m_0$ favours huge numbers of tiny offspring. Where seedlings must grow in deep shade or young must compete with established neighbours, the minimum is high and a few well-provisioned offspring do better. Neither end is superior: in a population of constant size, each female of either kind leaves on average one daughter that breeds.

## Once or repeatedly

**Semelparous** organisms reproduce in a single episode and then die: annual plants, many bamboos, Chinook salmon. **Iteroparous** ones survive to breed again, as most mammals and birds do. When is it worth surviving?

Compare two variants that first breed at age one and whose young survive the first year with probability $s_0$. The semelparous one has $B_s$ daughters and dies, so $\lambda_s = s_0 B_s$. The iteroparous one has $B_i$ daughters every year and survives each year with probability $S$, so $\lambda_i = s_0 B_i + S$. They are equal when

$$
B_s = B_i + \frac{S}{s_0} .
$$

The extra daughters that must compensate for death are the ratio of adult to juvenile survival. With $S = 0.8$ and $s_0 = 0.5$, the difference is $1.6$ daughters, which a total effort could easily provide. With $s_0 = 0.05$ it is 16. High and reliable adult survival with risky youth favours iteroparity; low adult survival favours a single large effort. If a salmon has little chance of completing the migration a second time, holding back energy for it gains little.

**Check.** If adults never survive to a second season whatever they do, $S = 0$ and the condition becomes $B_s > B_i$: any gain in present fecundity is favoured, as expected.

## Early or late

Breeding early has two advantages. Fewer individuals die before they begin, and in a growing population daughters born sooner start their own families sooner. Suppose that all births occur at one age $x$; then $\lambda = R_0^{1/x}$. With $R_0 = 2$, breeding at age 1 gives $\lambda = 2$ and at age 2 only $1.41$. To match early breeding, delay would have to raise $R_0$ to $4$.

Delay is nevertheless common where growth pays. In many fishes a larger female carries many more eggs, and a larger body has fewer predators. High adult mortality reduces that benefit, and selection then tends to favour earlier maturity at a smaller size.

## The r–K scheme and what replaced it

An influential scheme placed species between two poles. **r-selected** species, from environments where populations are often far below their limit, would mature early, have many small young and live briefly. **K-selected** species, from crowded and stable environments, would mature late, have few large young and live long. The letters come from *logistic population growth*.

The contrast between fast and slow life histories describes a real tendency, but the traits do not always go together. An oak lives long and matures late, yet produces great numbers of acorns without further care. Nor did tests consistently support the proposed cause. Present models start instead from mortality at each age, as in the examples above, and include density as one of the factors that alter it.

## Common mistakes and limits

- **Comparing individuals and expecting a negative correlation.** Well-fed individuals may both breed more and live longer than poor ones. The trade-off concerns the division of a given budget, and is best revealed by experiments, such as adding or removing eggs, or by genetic correlations.
- **Equating high fecundity with success.** Most of the young of highly fecund species die; numbers of eggs say little without $l_x$.
- **Treating the categories as sharp.** Many species are intermediate, and one species may vary between populations or with conditions.
- **Assuming an optimum has been reached.** Heritable variation may be lacking, environments change, and the curves used here are illustrations, not measured laws.

## Connections

This page adds selection to the bookkeeping of [life tables](survivorship-and-life-tables.md). *Age-structured populations* calculates how strongly the growth factor responds to survival or fecundity at each age, which measures the pressure of selection on each. The same reasoning helps to explain ageing: effects that appear late in life touch few survivors, so selection acts on them weakly.
