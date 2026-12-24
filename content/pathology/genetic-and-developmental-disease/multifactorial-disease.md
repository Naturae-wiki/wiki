---
id: pathology/genetic-and-developmental-disease/multifactorial-disease
title: "Multifactorial disease"
summary: "Common diseases arising from many genetic variants of small effect acting together with environmental factors, and the ideas of liability, threshold and heritability."
prerequisites: [pathology/genetic-and-developmental-disease/mendelian-disorders]
tags: [pathology, genetics, multifactorial-disease, heritability, liability, complex-traits]
aliases: [malattie multifattoriali, malattie complesse, ereditarietà poligenica]
references:
  - title: "Threshold model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Threshold_model"
    license: "CC-BY-SA-4.0"
    note: "Normally distributed liability with a threshold set by prevalence; Sewall Wright 1934 on guinea-pig toes; Falconer's use for human disease."
  - title: "Multiple Sclerosis Heritability Estimation on Sardinian Ascertained Extended Families Using Bayesian Liability Threshold Model"
    author: "A. Nova, T. Fazia, V. Saddi, M. Piras, L. Bernardinelli"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10454167/"
    license: "CC-BY-4.0"
    note: "Definition of heritability and its dependence on the population; estimates by birth cohort in 24 families; twin-based estimates by country."
  - title: "Birth defect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Birth_defect"
    license: "CC-BY-SA-4.0"
    note: "Pyloric stenosis as a multifactorial defect about five times as common in males."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most common diseases run in families, but not in the tidy ratios of a [single-gene disorder](mendelian-disorders.md). Having an affected brother or sister raises a person's risk, yet usually to a few per cent rather than to a quarter or a half. The usual explanation is that no single cause is decisive. Many genetic variants, each shifting the risk slightly, add up with diet, infections, smoking, chance and other influences, and disease appears when the total is large enough. Such diseases are called **multifactorial**, or complex. This page describes the model used to reason about them, and what its best-known number, the heritability, does and does not say.

## From many small effects to a normal curve

Suppose that hundreds of variants each add or subtract a small amount from a person's risk, and that environmental influences do the same. The sum of many small, roughly independent contributions tends towards a [normal distribution](../../probability-and-statistics/probability/gaussian-distribution.md), whatever the distribution of each part: this is the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md). Quantities such as height and blood pressure behave in this way, and nothing about them needs explaining away: tall and short people sit on one continuous curve.

A disease, though, is usually recorded as present or absent. The link between a continuous cause and a yes-or-no outcome was made by Sewall Wright, who in 1934 studied the number of toes in strains of guinea pigs. He proposed an underlying continuous scale, with a sharp change in the visible trait once a threshold was passed. Douglas Falconer later applied the same idea to human disease.

## Liability and threshold

**Liability** is the sum of everything, genetic and environmental, that makes a person more or less likely to develop the disease. It cannot be measured directly. By convention it is scaled so that in the general population it has mean 0 and standard deviation 1. In the simplest form of the model, everyone whose liability exceeds a **threshold** $T$ is affected and nobody else is.

The threshold is then fixed by the prevalence $K$, the proportion of the population affected (see [Incidence and prevalence](../../epidemiology-and-public-health/disease-frequency/incidence-and-prevalence.md)):

$$
K = 1 - \Phi(T),
$$

where $\Phi$ is the cumulative distribution function of the standard normal curve. A prevalence of 10 % puts the threshold at $T = 1.28$, one of 1 % at $2.33$ and one of 0.1 % at $3.09$. A hundredfold fall in prevalence moves the threshold by less than two standard deviations.

## Heritability

Write the variance of liability as a sum of a part due to the additive effects of genes, $V_A$, and a remainder due to everything else. The **narrow-sense heritability** is

$$
h^2 = \frac{V_A}{V_A + V_\text{other}},
$$

a dimensionless number between 0 and 1. The model makes relatives resemble each other in proportion to the genes they share. Parent and child share half of their autosomal variants, and full siblings share half on average, so if they share no relevant environment their liabilities have correlation

$$
r = \tfrac{1}{2} h^2 .
$$

For identical (monozygotic) twins the corresponding value is $h^2$, and for non-identical twins it is again $h^2/2$. If both kinds of twin share their environment to the same extent, that shared part cancels in the difference between the two correlations, which gives Falconer's estimate

$$
h^2 \approx 2\,(r_\text{MZ} - r_\text{DZ}).
$$

The estimate leans on that equal-environments assumption, and on the assumption that gene effects simply add.

## Worked example: risk to a sibling

Take an illustrative disease with prevalence $K = 1\ \%$ and heritability of liability $h^2 = 0.8$, with no shared environment. The threshold is $T = 2.33$.

First find how extreme affected people are. The mean liability of the part of a standard normal curve beyond $T$ is the height of the curve at $T$ divided by the area beyond it:

$$
i = \frac{\varphi(T)}{K} = \frac{0.0267}{0.01} = 2.67 .
$$

Next, a sibling's mean liability is this value multiplied by the correlation, $r = 0.8/2 = 0.4$:

$$
r\,i = 0.4 \times 2.67 = 1.07 .
$$

Affected people are therefore only just past the threshold on average, and their siblings, as a group, sit a little over one standard deviation above the population mean but still well below the threshold. If the siblings' curve kept a standard deviation of 1, the fraction beyond the threshold would be $1 - \Phi(2.33 - 1.07) = 10.4\ \%$. The true curve is slightly narrower and skewed, and exact integration gives $8.7\ \%$.

![Two bell curves on the same axis of liability, in standard deviations of the general population, with a dashed vertical line at the threshold 2.33. In the general population the mean is 0 and 1.0 per cent lie beyond the threshold. Among siblings of affected people the mean is 1.07 and 8.7 per cent lie beyond it.](../../../figures/pathology/genetic-and-developmental-disease/liability-threshold-model.svg)

A modest shift of the whole curve multiplies the small tail almost nine times. The same calculation with $h^2 = 0.4$ gives a sibling risk of 3.4 %, and an identical twin with $h^2 = 0.8$ has a risk of 38 %, far from 100 % even though the twins' genes are the same.

## Checks and predictions

If $h^2 = 0$ then $r = 0$, and the siblings' risk equals the population prevalence, as it should. Several other predictions separate this model from single-gene inheritance.

- **Relative risk is larger for rarer diseases.** With $h^2 = 0.8$, a sibling's risk is 8.7 times the prevalence when $K = 1\ \%$, but about 29 times when $K = 0.1\ \%$. The absolute risk is still lower for the rarer disease, 2.9 % against 8.7 %.
- **Risk falls quickly with distance.** Halving the correlation, as for a grandparent or an uncle, cuts the excess risk by more than half in the first example: from 8.7 % to 3.4 %, against a baseline of 1 %. A dominant allele would halve the risk at each step.
- **Risk rises with each further affected relative**, because several affected members suggest that the family's mean liability is high. For a known Mendelian genotype, the risk to the next child stays the same.
- **Relatives of a person of the less often affected sex should be at higher risk.** Pyloric stenosis, a narrowing of the stomach outlet in infants, is about five times as common in boys. In the model girls have the higher threshold, so an affected girl has, on average, a more extreme liability. With assumed prevalences of 0.5 % in boys and 0.1 % in girls and $h^2 = 0.6$, a brother's risk is 3.7 % if the first affected child is a boy and 5.1 % if it is a girl. Real data need not agree: a Danish study of almost two million children, published in 2010, found strong clustering in families but no difference in the relative rates according to the sex of the affected relative.

## What heritability does not mean

Heritability describes the *variation* in one population under its own conditions. It is not the share of an individual's disease caused by genes, and it is not a constant of the disease. If everyone in a population had the same exposure, differences between people would be more genetic, and $h^2$ would rise with no change in anyone's DNA.

Multiple sclerosis shows how strongly the number depends on the setting. A study published in 2023 by Nova and colleagues analysed 24 extended Sardinian families, 790 people of whom 118 had the disease. The heritability of liability was estimated at 0.09 (95 % interval 0.00 to 0.31) in people born before 1946 and 0.82 (0.68 to 0.93) in those born later. Twin-based estimates quoted in the same paper run from about 25 % in Finland and France to about 75 % in the United Kingdom. The families were found through affected members in one province. The model corrects for that, but the values cannot be carried over to other populations, but the lesson is general. The authors also note that a low heritability would not show that genes play no causal part.

## From association to cause

The individual variants are found mainly by **genome-wide association studies**, which compare the frequency of very many variants in people with and without a disease. For multiple sclerosis more than 200 risk alleles are known outside the HLA region alone. An association shows that a marker and the disease travel together, not that the marker acts. The responsible variant may be a neighbour inherited with it, and differences in ancestry between the two groups can create an association with no biological link at all. The same caution applies to the environment. An exposure associated with a disease may cause it, may result from it, or may share a common cause with it; follow-up over time, a graded effect, a mechanism and, where possible, a randomised trial are needed to choose between these.

## Common mistakes

- **"It runs in the family, so it is genetic."** Families share kitchens, habits and infections as well as genes.
- **"80 % heritable means it cannot be prevented."** A change of environment shifts everyone's liability, whatever the heritability was before.
- **"A person with no risk variants is safe."** Almost everyone carries some; what differs is the total.
- **"The threshold is a real switch."** It is a device. For blood pressure or glucose the line between health and disease is partly a convention, and liability itself is inferred, never observed.
- **"One major gene rules out the model."** Many diseases are mixtures: a rare Mendelian form alongside a common multifactorial one.

## Connections

This page extends [single-gene disorders](mendelian-disorders.md) to many genes at once. The mechanisms that break Mendel's ratios in other ways are described in *Non-Mendelian inheritance in disease*, and many isolated birth defects follow the threshold pattern, as noted in *Congenital anomalies and teratogenesis*. *Atherosclerosis* and *Pathogenesis of diabetes mellitus* are worked examples of multifactorial disease, and *Risk ratio and rate ratio* covers the measures used to compare groups.
