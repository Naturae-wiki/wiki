---
id: evolutionary-biology/mechanisms-of-evolution/sexual-selection
title: "Sexual selection"
summary: "Competition for mates and choice of mates, why costly ornaments can evolve, and what sets the difference between the sexes."
prerequisites: [evolutionary-biology/mechanisms-of-evolution/fitness-and-adaptation]
tags: [sexual-selection, mate-choice, fitness, sexual-dimorphism, honest-signals]
aliases: ["selezione sessuale", "scelta del partner", "selezione intrasessuale e intersessuale"]
references:
  - title: "Biology 2e, Adaptive Evolution"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66718/index.cnxml"
    license: "CC-BY-4.0"
    note: "Checked: dimorphism and variance in reproductive success, sex-role reversal, handicap, good genes and Fisherian runaway, sneaking males."
  - title: "Biology 2e, Behavioral Biology: Proximate and Ultimate Causes of Behavior"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66699/index.cnxml"
    license: "CC-BY-4.0"
    note: "Checked: intersexual and intrasexual selection, cues used in choice, costs of competing for mates."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A peacock's train is conspicuous and heavy, and it does not help the bird to feed or to escape. Yet it is inherited and elaborate, as [adaptations](fitness-and-adaptation.md) are. The puzzle dissolves once fitness is counted in descendants: a trait that shortens life can spread if it brings enough additional matings. **Sexual selection** is selection that arises from differences in success at obtaining mates, or at fertilising eggs, among individuals of the same sex. The picture to keep in mind is a queue for a limited resource, in which the resource is the gametes of the other sex.

## Two routes to a mating

Split the fitness of an individual into survival to maturity $\ell$, number of mates $M$ and offspring per mate $F$, taking averages over individuals of one type:

$$
W = \ell \, M \, F .
$$

Sexual selection acts mainly through $M$. It works by two routes, which often act together.

- **Intrasexual selection** is competition between members of the same sex. Rams butt heads, and in other species rivals contest territories or display to each other. It favours size, weapons, endurance and signals of strength.
- **Intersexual selection**, or **mate choice**, occurs when members of one sex mate more readily with some partners than with others. Choice may use sight, sound, touch or smell, and it favours ornaments, songs and displays.

Competition can continue after mating. Where a female mates with several males, their sperm compete for the same eggs, and traits that increase the share of paternity are favoured. Males also differ in tactics: in some species small males that sneak matings coexist with large ones that fight.

## What sets the difference between the sexes

In many animals males carry the weapons and ornaments. The reason is not maleness as such. It starts from an accounting identity. In a sexual species with two sexes each offspring has one mother and one father, so with $N_m$ males and $N_f$ females

$$
N_m \bar R_m = N_f \bar R_f ,
$$

where $\bar R$ is the mean number of offspring per individual of each sex. With equal numbers of males and females the means are equal. What can differ is the *spread*. A useful measure is the **opportunity for selection**, the variance of relative success:

$$
I = \frac{\operatorname{Var}(R)}{\bar R^{\,2}} .
$$

It is a pure number, and sets an upper limit to how strong selection on that component can be. If all individuals leave equally many offspring, $I = 0$ and there is nothing to select.

The spread tends to be greater in one sex for the following reasons.

1. **Gametes differ in size.** An egg is large and a sperm is small, so males can usually make far more gametes than females.
2. **Care may add to the difference.** Pregnancy, incubation or feeding takes the caring parent out of the mating pool for a time.
3. **The sex that returns sooner is in excess** among individuals ready to mate at any one time, a ratio called the **operational sex ratio**.
4. **The sex in excess competes**, and extra matings raise its number of offspring more than they do for the other sex. The scarcer sex can afford to be selective.

The argument concerns rates of reproduction, not the labels "male" and "female". In some species the roles are reversed: females vary more in reproductive success, and they are the larger or more ornamented sex. Where both parents care for the young at similar cost, both may be choosy and look alike. How far gamete size alone, without care and the sex ratio, predicts sex roles is still debated.

### Worked example: same mean, different spread

Take an invented population of 10 males and 10 females producing 40 offspring. The fathers' numbers are $22, 10, 5, 3$ and six zeros; the mothers' are $5, 5, 4, 4, 4, 4, 4, 4, 3, 3$. Both means are $4$. For males the mean of the squares is $(484 + 100 + 25 + 9)/10 = 61.8$, so the variance is $61.8 - 16 = 45.8$ and

$$
I_m = \frac{45.8}{16} = 2.86 .
$$

For females the variance is $0.4$ and $I_f = 0.4/16 = 0.025$, over a hundred times smaller. A heritable trait that puts a male among the top four can spread quickly; the scope for a female trait affecting the number of young is small.

A large $I$ only permits selection. If the successful males were picked by luck, $I$ would be just as large and no trait would be favoured.

![Left: offspring of ten males (filled bars) and ten females (open bars) in the example. Both sexes total 40, but one male has 22 and six have none. Right: male fitness against ornament size in the model of the next section. The peak lies at 5 cm for males in good condition (solid) and at 1.8 cm for males in poor condition (dashed).](../../../figures/evolutionary-biology/mechanisms-of-evolution/variance-in-success-and-costly-ornament.svg)

## Why a costly ornament can spread

Let an ornament have size $z$, in centimetres beyond the size best for survival. Suppose that the number of matings grows as $e^{bz}$, while survival falls as $e^{-z^2/2k^2}$. Here $b$ is the strength of the preference and $k$ measures how well the male bears the cost. Relative fitness is the product:

$$
W(z) = \exp\!\left(bz - \frac{z^2}{2k^2}\right), \qquad
\frac{\dd \ln W}{\dd z} = b - \frac{z}{k^2} = 0 \;\Rightarrow\; z^* = b k^2 .
$$

The second derivative of $\ln W$, $-1/k^2$, is negative, so $z^*$ is a maximum. At $z = 0$ the slope is $b > 0$: a small ornament pays because its first increments cost almost nothing in survival and already bring matings. Growth stops being favoured where the marginal loss of survival balances the marginal gain in matings.

With $b = 0.2\unit{cm^{-1}}$ and $k = 5\unit{cm}$, $z^* = 5\unit{cm}$. Relative to a male without the ornament, survival is $e^{-0.5} = 0.61$, mating success $e^{1} = 2.72$ and fitness $1.65$. Sexual selection maintains a trait that kills 39% of the males who would otherwise have survived.

**Checks.** If the preference vanishes ($b = 0$), $z^* = 0$ and only survival counts. If the ornament is nearly free ($k \to \infty$), $z^*$ grows without limit, which signals that some cost must always be included.

## Why choose the ornamented male?

The model takes the preference for granted. Why should it exist? Several explanations have been proposed, and they do not exclude one another.

- **Direct benefits.** The preferred male offers a better territory, food, care or a lower risk of infection. The chooser gains at once.
- **Honest signals: handicap and good genes.** If a large ornament is affordable only to males in good condition, its size carries information. In the model, let males in poor condition have $k = 3\unit{cm}$. Their optimum is $z^* = 0.2 \times 9 = 1.8\unit{cm}$, with fitness $1.20$. If such a male grew a $5\unit{cm}$ ornament, his survival would be $e^{-25/18} = 0.25$ and his fitness $2.72 \times 0.25 = 0.68$. Cheating does not pay, and size reveals condition. If condition is partly heritable, choosers have offspring in better condition.
- **Fisherian runaway.** Suppose that the preference and the ornament both vary genetically. Females with the preference mate with ornamented males, so their offspring tend to inherit the alleles for both. When ornamented sons succeed, the preference spreads along with them, which strengthens selection for the ornament. The process can reinforce itself until costs stop it, without the ornament indicating any quality.
- **Sensory bias.** The preference already existed for another reason, such as sensitivity to the colour of a food, and the ornament exploited it.

Which explanation matters most varies between species and is often disputed. Under strong choice, heritable differences among males should also be used up, leaving little reason to choose; this difficulty is called the *lek paradox*. A proposed answer is that condition depends on very many genes, so that mutation keeps renewing its variation.

## Common mistakes and limits

- **"Females choose, males compete."** This is a frequent pattern, not a rule. Males choose in many species, females compete too, and roles can be reversed.
- **"The animal knows it is choosing good genes."** A preference spreads through its effects on descendants; no reasoning about genes is implied.
- **"Any difference between the sexes is due to sexual selection."** Females may be larger because larger females carry more eggs, and the sexes may differ because they feed differently.
- **"Honest signals mean that the best males live longest."** In the example the males in good condition survive less at their optimum ($0.61$) than those in poor condition at theirs ($0.84$), because they invest more.
- **"Sexual selection is good for the species."** It acts through differences between individuals and can lower the mean survival of a population.

The model has fixed $b$ and $k$, whereas real preferences also evolve and depend on the available partners.

## Connections

This page examines one component of [fitness](fitness-and-adaptation.md), itself part of the argument of [natural selection](natural-selection.md); some authors treat sexual selection as a form of natural selection and others as a contrast to it. *Mating systems and parental care* explores how care and the distribution of mates shape behaviour. *Evolutionary game theory* analyses contests and alternative tactics, and preferences that diverge between populations contribute to *reproductive isolation*.
