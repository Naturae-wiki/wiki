---
id: genetics/quantitative-genetics/breeders-equation
title: "Breeder's equation"
summary: "The response of a trait to selection as heritability times the selection differential, with its derivation and limits."
prerequisites: [genetics/quantitative-genetics/heritability]
tags: [genetics, quantitative-genetics, artificial-selection, response-to-selection]
aliases: ["equazione del selezionatore", "equazione del breeder", "risposta alla selezione"]
references:
  - title: "Biology 2e, Population Genetics"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66524/index.cnxml"
    license: "CC-BY-4.0"
    note: "Supports only the statement that greater heritability makes a population more responsive to selection. The equation is derived and simulated by us."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A breeder keeps the tallest plants of a field and sows only their seed. The next generation is taller than the last, but not as tall as the chosen parents. How much of the parents' advantage is passed on? The answer is the fraction $h^2$, the narrow-sense heritability. Chosen plants are tall partly because of alleles they transmit and partly because of good soil or lucky combinations of alleles, which they do not transmit intact. Selection acts on what is seen; inheritance passes on only the additive part.

## Statement

Let $\bar P$ be the mean of the trait in the whole population before selection, $\bar P_s$ the mean of the individuals that become parents, and $\bar P_o$ the mean of their offspring, raised in the same conditions. Define

$$
S = \bar P_s - \bar P , \qquad R = \bar P_o - \bar P .
$$

$S$ is the **selection differential** and $R$ the **response to selection**. The breeder's equation is

$$
R = h^2 S , \qquad h^2 = \frac{V_A}{V_P} .
$$

$R$ and $S$ have the unit of the trait, for example centimetres, and $h^2$ is a pure number. If parents contribute unequal numbers of offspring, $\bar P_s$ is an average weighted by those numbers.

## Derivation from the offspring regression

1. **One family.** In the [heritability](heritability.md) page the regression of offspring on midparent has slope $h^2$. If the regression is a straight line, a family with midparent $\bar P_\text{mid}$ has expected offspring value

$$
\operatorname{E}(P_o) = \bar P + h^2(\bar P_\text{mid} - \bar P) .
$$

2. **All families.** Average over the selected couples. The mean of their midparent values is the mean of the selected parents, $\bar P_s$, when both sexes are selected alike.
3. **Result.** The average offspring value is $\bar P_o = \bar P + h^2(\bar P_s - \bar P)$. Subtract $\bar P$ from both sides: $R = h^2S$.

Step 1 hides the main condition: parents picked for their phenotype must follow the same line as unselected ones. This holds if additive values and phenotypes are jointly normal, as many loci of small effect make them approximately, and if selection acts on the trait itself, not on something correlated with it.

If the sexes are selected differently, a child receives half from each side and $S = \tfrac12(S_f + S_m)$. Selecting only among fathers halves the response.

## How strong can selection be?

Suppose that a fraction $\pi$ of a normally distributed population is kept, namely everyone above a threshold. This is **truncation selection**. Let $\sigma_P = \sqrt{V_P}$, and let the threshold lie $t$ standard deviations above the mean. With $\varphi$ the standard normal density, the mean of the kept part, in standard deviations, is

$$
i = \frac{1}{\pi}\int_t^\infty z\,\varphi(z)\,\dd z = \frac{\varphi(t)}{\pi} ,
$$

because $z\varphi(z)$ is the derivative of $-\varphi(z)$. The number $i$ is the **selection intensity**, and $S = i\sigma_P$. So

$$
R = i\,h^2\sigma_P .
$$

| Fraction kept | 50% | 20% | 5% | 1% |
|---|---|---|---|---|
| Intensity $i$ | 0.80 | 1.40 | 2.06 | 2.67 |

Keeping 1% instead of 5% is five times more severe but raises the response by less than a third, and it leaves fewer parents.

## Worked example: one generation

The numbers are invented. A field has mean height 50 cm, $\sigma_P = 8\unit{cm}$ and $h^2 = 0.4$, and the tallest fifth is kept.

- The threshold is $t = 0.842$, a height of $50 + 0.842 \times 8 = 56.7\unit{cm}$.
- $S = 1.400 \times 8 = 11.2\unit{cm}$, so the parents average 61.2 cm.
- $R = 0.4 \times 11.2 = 4.5\unit{cm}$, so the offspring average 54.5 cm.

The remaining 6.7 cm of the parents' advantage is not passed on.

![Truncation selection on height. Top: the parents' generation, mean 50 cm, with the tallest fifth shaded; the mean of this fifth lies S = 11.2 cm above the population mean. Bottom: their offspring, whose mean lies only R = 4.5 cm above the old mean (dashed line). The ratio R/S is the heritability, 0.4.](../../../figures/genetics/quantitative-genetics/truncation-selection-response.svg)

## Reading the equation backwards

If $S$ and $R$ are both measured, their ratio is an estimate called the **realised heritability**. Had the offspring averaged 53 cm in the example, it would be $3/11.2 = 0.27$, less than the 0.4 assumed. Over several generations one plots the cumulative response against the cumulative differential and takes the slope. A control line, bred without selection in the same conditions, is needed: a good summer raises the mean too, and would be mistaken for response.

## Checks

**Limits.** If $h^2 = 0$, as in a pure line, selection changes nothing: the tall plants were only well placed. If $h^2 = 1$, the offspring equal the selected parents on average. If everyone reproduces equally, $S = 0$ and $R = 0$.

**Simulation.** We gave 40,000 individuals 200 unlinked loci of equal additive effect, with allele frequencies of one half, and an environmental scatter chosen to match the example. The mean of the offspring of the tallest fifth rose by 4.5 cm, as predicted. Selecting again in the same way gave a further 3.8 cm, less than the first time. The next section says why.

## Why the second generation responds less

The equation predicts one generation from the variances of that generation. Selection changes them.

1. Selected parents resemble one another: they occupy one tail. Their phenotypic variance is reduced by a fraction $k = i(i - t)$, here $1.400 \times 0.558 = 0.78$.
2. Their additive variance falls by the smaller fraction $h^2k = 0.31$, from 25.6 to $17.6\unit{cm^2}$.
3. In the offspring, half of the parental additive variance appears between families, $8.8\unit{cm^2}$. Segregation within families adds back half of the original value, $12.8\unit{cm^2}$, if there are many loci. The new $V_A$ is $21.6\unit{cm^2}$.
4. With $V_E = 38.4\unit{cm^2}$, $V_P = 60.0\unit{cm^2}$, so $h^2 = 0.36$ and $\sigma_P = 7.75\unit{cm}$. The predicted second response is $1.400 \times 0.36 \times 7.75 = 3.9\unit{cm}$, close to the simulated value.

This loss, the **Bulmer effect**, comes from associations between loci, not from lost alleles, and much of it fades when selection stops and mating is random. Over longer times favourable alleles do approach fixation and drift removes others, so $V_A$ declines. Mutation supplies new variation. A response may therefore continue for many generations or reach a plateau.

## Common mistakes and limits

- **Using $H^2$ for $h^2$.** Dominance adds to $V_G$ but, in a randomly mating population, not to the response. For plants propagated as clones the whole genotype is copied, and $H^2$ is the right factor.
- **Confusing $S$ with $R$.** The differential is measured within one generation, the response between two.
- **Extrapolating.** $R$ cannot be multiplied by 50 generations with $h^2$ held fixed.
- **Ignoring correlated traits.** Genes often affect several traits, so selection on one moves others. Selection on a correlated trait can speed up, cancel or reverse the expected response. For several traits the equation becomes $\vec R = \mathbf G\vec\beta$, with $\mathbf G$ the matrix of additive variances and covariances and $\vec\beta$ the vector of selection gradients.
- **Applying it freely to wild populations.** There the environment changes between generations. Well-fed animals may be both larger and more fertile, which creates a selection differential without a genetic response.
- **Treating a high response as improvement.** The equation concerns the mean of a trait, not the welfare or general fitness of its bearers.

## Connections

The equation combines the regression meaning of [heritability](heritability.md) with the normal distribution expected for [polygenic traits](polygenic-traits.md). It describes artificial selection and, in the same way, *directional selection* in nature, where differences in survival and fertility take the place of the breeder. It expresses in terms of a measured trait what *population genetics* follows as changes in allele frequencies.
