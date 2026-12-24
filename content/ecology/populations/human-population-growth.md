---
id: ecology/populations/human-population-growth
title: "Human population growth"
summary: "The growth of the human population, the demographic transition, and what projections assume."
prerequisites: [ecology/populations/exponential-population-growth, ecology/populations/survivorship-and-life-tables]
tags: [ecology, demography, human-population, demographic-transition, fertility, population-projections]
aliases: [crescita della popolazione umana, transizione demografica, proiezioni demografiche]
references:
  - title: "Biology 2e, Human Population Growth"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66696/index.cnxml"
    license: "CC-BY-4.0"
    note: "Times to add people (123 years for the second billion, 24 years for two billion from 1975 to 1999), causes of growth, age structure, UN range of 6 to 16 billion in 2100."
  - title: "Global fertility in 204 countries and territories, 1950-2021, with forecasts to 2100"
    author: "GBD 2021 Fertility and Forecasting Collaborators"
    url: "https://doi.org/10.1016/S0140-6736(24)00550-6"
    license: "CC-BY-4.0"
    note: "Abstract, via PubMed: total fertility 4.84 (1950), 2.23 (2021), forecasts for 2050 and 2100 with intervals, births in 2016 and 2021, countries above 2.1."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The world's population took more than a century to go from one to two billion, and only 24 years, from 1975 to 1999, to go from four to six. Growth has continued since then, although the number of children per woman is lower than in 1950 in every country. These facts seem to pull in different directions. They fit together once births, deaths and ages are followed separately.

## Was the growth exponential?

[Exponential growth](exponential-population-growth.md) means a constant rate per person, $r = \ln(N_2/N_1)/\Delta t$. Test this on two intervals. The second billion took about 123 years, so

$$
r = \frac{\ln 2}{123} = 0.0056 \text{ per year}.
$$

Between 1975 and 1999,

$$
r = \frac{\ln(6/4)}{24} = 0.0169 \text{ per year}.
$$

The rate per person had tripled, from 0.56% to 1.7% a year. The curve was therefore *steeper* than one exponential over this period. Had 1.7% been permanent, the population would have doubled every 41 years; it has not been, because the rate later fell. "Exponential" is a fair description of a few decades at a time, and a poor one of the whole history.

What changed the rate? For the world as a whole nobody immigrates or emigrates, so $r = b - d$, the birth rate minus the death rate per person. The acceleration came mainly from a fall in $d$: more food through agriculture and, later, fossil energy; clean water and sanitation; vaccines and antibiotics. People did not begin to have many more children; more of the children survived.

## The demographic transition

Many countries have passed through a similar sequence, the **demographic transition**.

1. **High births, high deaths.** Both rates are high, and growth is slow and irregular.
2. **Deaths fall.** Mortality declines, above all among children. Births stay high and growth accelerates.
3. **Births fall.** Families have fewer children. Growth continues but slows.
4. **Low births, low deaths.** The rates are close again, in a much larger population. If births drop below deaths, the population shrinks unless immigration makes up the difference.

The growth comes from the *delay* between the two declines. Let $b(t)$ and $d(t)$ be the two rates. From $\dd N/\dd t = (b-d)N$,

$$
\ln \frac{N_{\text{end}}}{N_{\text{start}}} = \int (b-d)\,\dd t ,
$$

which is the shaded area between the curves in the figure. In that schematic case births fall about 60 years after deaths, the largest gap is 23 per 1000 per year, and the area is 1.93. The population multiplies by $e^{1.93} = 6.9$. A longer delay means a larger final population.

![Left: schematic birth and death rates per 1000; deaths fall first and births about 60 years later, and the shaded gap is the growth. Right: in a model population whose fertility falls at time 0, numbers rise to 1.9 times the initial size with replacement at once, to 3.3 times if the fall takes 40 years, and to 1.4 times before declining if fertility drops to 1.6.](../../../figures/ecology/populations/demographic-transition-and-momentum.svg)

The transition is a generalisation from history and not a law. Its timing and speed have varied widely, and in some populations fertility fell before or together with mortality. Lower child mortality, education of girls and women, access to contraception, urban life and the cost of raising children all go with lower fertility; how much each contributes is debated and differs between places.

## Fertility and replacement

The **total fertility rate** (TFR) is the number of children a woman would have if she lived through her reproductive years with the birth rates that apply at each age in a given year. To link it with the [net reproductive rate](survivorship-and-life-tables.md), count daughters and allow for early death. About 105 boys are born for every 100 girls, so daughters are a fraction $100/205 = 0.488$ of births. If $s$ is the probability that a girl survives to the usual age of motherhood,

$$
R_0 \approx 0.488\, s \times \text{TFR} .
$$

**Replacement fertility** is the TFR that makes $R_0 = 1$. With $s = 0.98$ it is $1/(0.488 \times 0.98) = 2.09$, the origin of the familiar 2.1. With $s = 0.60$, as where many children die, it is 3.4. Replacement is therefore not the same number in all populations.

According to a study of 204 countries and territories, the world TFR fell from 4.84 in 1950 to 2.23 in 2021. Fertility was still above 2.1 in 94 of them. Annual births reached a maximum of about 142 million in 2016 and were about 129 million in 2021.

## Why growth outlasts high fertility

If fertility fell to replacement today, growth would not normally stop today. In a population that has been growing, the young outnumber the old. For some decades the number of women of childbearing age goes on rising, while the few old people account for few deaths. This is **population momentum**.

A model with five-year age classes and an invented survival schedule shows its size. The population starts with the stable age mixture produced by a TFR of 5. Fertility then drops at once to replacement, which is 2.18 in this model. After 50 years there are 1.74 times as many women as at the start, and the number levels off near 1.85 times. If the drop is spread over 40 years, the final factor is 3.3. If fertility falls at once to 1.6, well *below* replacement, numbers still rise by 36% over 50 years before they decline.

The same argument works in reverse. A population that has had low fertility for decades has few young women. A return to replacement does not immediately stop its decline.

## What projections assume

A projection carries the present population forward by age and sex. Each year, or each five years, every group is aged, reduced by its deaths, increased by births and corrected for migration. The arithmetic is safe. The assumptions about future fertility, mortality and migration are not.

Over a few decades the results are fairly robust, because most adults of that time are already born. Over a century, fertility dominates. The study quoted above forecasts a world TFR of 1.83 in 2050 and 1.59 in 2100, with a 95% interval for 2100 of 1.25 to 1.96.

**Worked example.** What do such values mean if they last? Take $s = 0.98$ and a generation of 30 years. For a TFR of 1.59,

$$
R_0 = 0.488 \times 0.98 \times 1.59 = 0.760, \qquad
r \approx \frac{\ln 0.760}{30} = -0.0091 \text{ per year},
$$

and the population would eventually halve every 76 years. At 1.96, $R_0 = 0.937$: after 80 years at the steady rate 84% would be left. At 1.25, $R_0 = 0.598$, and only 25% would be left. A difference of 0.7 children per woman changes the outcome more than threefold.

**Check.** A TFR of 2.09 gives $R_0 = 1.00$ and $r = 0$, as it must.

This sensitivity explains the wide ranges that are published. *Biology 2e* quotes a United Nations range from 6 to 16 billion for 2100. The ends of such a range are the consequences of different assumptions, not equally likely forecasts.

## Is there a carrying capacity for humans?

Estimates of a fixed limit are hard to defend. The number of people the Earth can support depends on farming, energy, diet, inequality and the damage accepted, and all of these change. In the logistic model crowding lowers survival or fertility; the recent fall in human fertility has mostly accompanied *better* survival and rising income, which is not that mechanism. This does not make growth harmless. Pressure on the environment depends on numbers multiplied by consumption per person, and the latter differs greatly between countries.

Predictions of imminent disaster have also failed: in 1968 Paul Ehrlich foresaw hundreds of millions of deaths by starvation in the 1970s, which did not happen on that scale. Nor does that failure prove that no limit exists.

## Common mistakes

- **Confusing growth rate with growth.** The yearly percentage can fall while the number added each year still rises, if the population is large enough.
- **Reading low life expectancy as an absence of old people.** High child mortality lowers the average at birth strongly; many who survived childhood still grew old.
- **Treating the TFR as completed family size.** It combines the rates of one year. If women postpone births, it falls temporarily even when they finally have as many children.
- **Treating a projection as a prediction.** It states what follows if the assumptions hold.

## Connections

The page combines the constant-rate model of [exponential growth](exponential-population-growth.md) with the [life table](survivorship-and-life-tables.md), whose $R_0$ and generation time appear in the replacement level. *Age-structured populations* gives the matrix method behind both momentum and projections. *Biodiversity loss* considers the effects of human numbers and consumption on other species.
