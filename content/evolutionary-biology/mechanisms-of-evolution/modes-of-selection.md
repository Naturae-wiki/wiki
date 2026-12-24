---
id: evolutionary-biology/mechanisms-of-evolution/modes-of-selection
title: "Modes of selection"
summary: "Directional, stabilising and disruptive selection, their effect on the mean and variance of a trait, and frequency-dependent selection."
prerequisites: [evolutionary-biology/mechanisms-of-evolution/fitness-and-adaptation, probability-and-statistics/probability/gaussian-distribution]
tags: [natural-selection, quantitative-traits, fitness, frequency-dependence]
aliases: ["selezione direzionale, stabilizzante e divergente", "modelli di selezione naturale", "selezione dipendente dalla frequenza"]
references:
  - title: "Biology 2e, Adaptive Evolution"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66718/index.cnxml"
    license: "CC-BY-4.0"
    note: "Checked: the three modes and diversifying as a name; peppered moth; negative and positive frequency dependence; the three male forms of side-blotched lizards."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many traits, such as body mass or flowering date, vary continuously. For them the useful question is not "which type is fitter?" but "how does fitness change along the scale of the trait?". The picture to keep in mind is a hump of individuals with a fitness curve drawn above it. Selection reweights the hump: it grows where the curve is high and shrinks where it is low. A slope moves the hump sideways, a peak at its centre makes it narrower, and a valley there makes it wider.

## The three modes defined

Let $z$ be the value of the trait and $w(z)$ the mean relative [fitness](fitness-and-adaptation.md) of individuals with that value.

- **Directional selection**: $w$ rises, or falls, across the range of values present. One end of the distribution is favoured, and the mean shifts towards it.
- **Stabilising selection**: $w$ has a maximum at an intermediate value within that range. Extremes on both sides are selected against, and the variance falls.
- **Disruptive selection**, also called *diversifying*: $w$ has a minimum at an intermediate value. Both extremes do better than the middle, and the variance rises.

The mode describes the curve *where the population is*. One and the same humped curve selects directionally on a population lying far to one side of the peak, and stabilises a population centred on it. In the classic case of the peppered moth, soot darkened the trees on which the moths rested and dark moths became harder for birds to find: the environment changed and selection became directional. That trait comes in distinct forms, but the logic is the same.

## Effect on mean and variance

Suppose that before selection $z$ is [normally distributed](../../probability-and-statistics/probability/gaussian-distribution.md) with variance $V$, and measure $z$ from the mean, so that the mean is $0$. Take a fitness function whose logarithm has slope $b$ at $z = 0$ and curvature $c$:

$$
w(z) \propto \exp\!\left(b z + \tfrac12 c z^2\right).
$$

Here $b$ has the units of $1/z$ and $c$ those of $1/z^2$. After selection, the density of each value is the old density times $w(z)$, divided by a constant that makes the total $1$:

$$
f'(z) \propto \exp\!\left(-\frac{z^2}{2V} + b z + \frac{c z^2}{2}\right)
= \exp\!\left(-\frac12\left(\frac1V - c\right) z^2 + b z\right).
$$

Define $V'$ by $1/V' = 1/V - c$ and complete the square:

$$
-\frac{z^2}{2V'} + b z = -\frac{(z - bV')^2}{2V'} + \frac{b^2 V'}{2}.
$$

The last term does not depend on $z$ and is absorbed into the constant. The survivors are therefore again normally distributed, with

$$
V' = \frac{V}{1 - cV}, \qquad \text{mean}' = bV' = \frac{bV}{1 - cV}.
$$

This needs $cV < 1$; otherwise fitness grows so fast in the tails that the total diverges. The formulas separate the modes:

- $c = 0$, $b \neq 0$ (directional): the mean moves by $bV$ and the variance does not change;
- $b = 0$, $c < 0$ (stabilising): the mean stays and $V' < V$;
- $b = 0$, $0 < c < 1/V$ (disruptive): the mean stays and $V' > V$.

The shift $bV$ also shows that selection needs variation. With $V = 0$ nothing happens, however steep the curve. The change in the mean within a generation is called the **selection differential**, $S$.

![Three panels, one for each mode. Top: the fitness curve, rising, humped or U-shaped. Bottom: the trait distribution before (dashed) and after (solid) one round of selection, computed from the formulas in the text. Directional selection moves the mean from 0 to 0.5 and keeps the variance at 1; stabilising selection halves the variance; disruptive selection doubles it.](../../../figures/evolutionary-biology/mechanisms-of-evolution/three-modes-on-a-normal-trait.svg)

## Worked example: beak depth in a bird

Take an invented population with mean beak depth $10.0\unit{mm}$ and $V = 1.0\unit{mm^2}$.

*Hard seeds only.* Deep beaks are favoured with $b = 0.5\unit{mm^{-1}}$ and $c = 0$. The mean among survivors is $10.0 + 0.5 \times 1.0 = 10.5\unit{mm}$, and the variance is still $1.0\unit{mm^2}$.

*Medium seeds.* Fitness peaks at $10.0\unit{mm}$ with $c = -1.0\unit{mm^{-2}}$. Then $V' = 1.0/(1 + 1.0) = 0.5\unit{mm^2}$, and the standard deviation falls from $1.0$ to $0.71\unit{mm}$.

*Small and large seeds, few medium ones.* With $c = +0.5\unit{mm^{-2}}$, $V' = 1.0/(1 - 0.5) = 2.0\unit{mm^2}$, and the standard deviation rises to $1.41\unit{mm}$.

*Peak off centre.* Let $c = -1.0\unit{mm^{-2}}$ and $b = 1.0\unit{mm^{-1}}$. Fitness is greatest where $b + cz = 0$, at $z = 1.0$, that is $11.0\unit{mm}$. The mean becomes $10.5\unit{mm}$, half-way to the optimum, while the variance is halved. Shift and narrowing occur together, as they often do in nature.

## A check with a different fitness curve

Does directional selection always leave the variance alone? No: that is a property of the exponential curve. Suppose instead that every individual below the mean dies and all those above survive equally. The survivors form half of a normal curve, whose mean is $\sqrt{2V/\pi} = 0.80\sqrt V$ and whose variance is $V(1 - 2/\pi) = 0.36V$. The mean moves up, but the variance falls by almost two thirds. The safe statement is that directional selection moves the mean; its effect on the variance depends on the shape of $w(z)$.

Disruptive selection need not split the population in two either. In the model the hump becomes wider and keeps a single peak. Two peaks appear if the middle is penalised strongly enough relative to values on both sides.

## From survivors to the next generation

So far only one generation has been sorted. The offspring resemble the survivors only as far as the differences are inherited. If part of the variation in beak depth is due to food during growth, that part of the shift is lost; the *breeder's equation* makes this quantitative. The variance too is partly restored, since mating and recombination bring together new combinations of alleles and mutation adds new ones. This is one reason why a trait under stabilising selection still varies. Under disruptive selection, random mating between the extremes regenerates intermediates, unless individuals mate with their like or the trait is controlled by few genes.

## When fitness depends on frequency

In all these cases $w(z)$ was fixed. Under **frequency-dependent selection** the fitness of a type depends on how common it is. Let type $A$, at frequency $p$, breed true and have fitness

$$
w_A = 1 + a\,(\hat p - p), \qquad w_B = 1,
$$

where $a$ and $\hat p$ are constants, with $0 < \hat p < 1$ and $|a|$ small enough that $w_A > 0$. The mean fitness is $\bar w = 1 + a p(\hat p - p)$, and the rule $p' - p = p(w_A - \bar w)/\bar w$ gives

$$
p' - p = \frac{a\, p(1-p)(\hat p - p)}{\bar w}.
$$

- **Negative frequency dependence** ($a > 0$): $A$ increases when below $\hat p$ and decreases when above it. Rare types gain, and with moderate $a$ both persist at the stable frequency $\hat p$.
- **Positive frequency dependence** ($a < 0$): now $\hat p$ is a threshold. Above it $A$ goes to fixation; below it $A$ disappears. The common type wins, and variation is lost.

For example, with $a = 0.5$, $\hat p = 0.3$ and $p = 0.10$, $w_A = 1.10$, $\bar w = 1.01$ and $p' = 0.110/1.01 = 0.109$. With $a = -0.5$ the same start gives $w_A = 0.90$, $\bar w = 0.99$ and $p' = 0.091$.

A real case is the common side-blotched lizard (*Uta stansburiana*), whose males have orange, blue or yellow throats. Orange males take females from blue ones, blue males guard their mates against yellow ones, and yellow males, which resemble females, sneak matings from orange ones. Each form does well when the one it beats is common, so the frequencies cycle instead of settling on one winner.

## Common mistakes and limits

- **"Stabilising selection means no selection."** The mean is constant, but individuals at the extremes leave fewer descendants.
- **"Disruptive selection creates new species."** It may contribute, but splitting also requires a reduction of gene flow between the groups.
- **"Frequency dependence is a fourth shape of the curve."** It answers a different question: whether the curve itself changes as the population changes.
- **"A change in the mean proves selection."** Better nutrition can shift a mean without any genetic change, and *genetic drift* can shift it by chance.
- The model treats one trait. Selection on a correlated trait can move the mean of a trait that has no effect on fitness itself.

## Connections

The page extends [fitness](fitness-and-adaptation.md) from discrete types to a continuous trait. The *breeder's equation* turns $S$ into a response across generations. *Evolutionary game theory* develops frequency dependence, with strategies in place of types, and *speciation* discusses when disruptive selection can help to divide a population. *Selection at one locus* gives the corresponding account for genotypes, where an advantage of heterozygotes also maintains variation.
