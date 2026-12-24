---
id: epidemiology-and-public-health/study-designs/epidemiological-study-designs
title: "Overview of epidemiological study designs"
summary: "The main families of studies, descriptive versus analytical and observational versus experimental, and what each can show."
prerequisites: [epidemiology-and-public-health/measures-of-association/risk-ratio-and-rate-ratio]
tags: [epidemiology, public-health, study-design, cohort-study, case-control-study, cross-sectional-study, randomised-trial]
aliases: [disegni di studio epidemiologici, tipi di studi epidemiologici]
references:
  - title: "Principles of Epidemiology in Public Health Practice, 3rd ed., Lesson 1: Introduction to Epidemiology, Section 7"
    author: "Centers for Disease Control and Prevention"
    url: "https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson1/section7.html"
    license: "public-domain"
    note: "Descriptive versus analytic, comparison group, experimental and observational studies, cohort, case-control and cross-sectional designs; Framingham; hepatitis A outbreak 2003."
  - title: "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration"
    author: "J. P. Vandenbroucke, E. von Elm, D. G. Altman, P. C. Gøtzsche, C. D. Mulrow, S. J. Pocock, C. Poole, J. J. Schlesselman, M. Egger"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2020496/"
    license: "CC-BY-4.0"
    note: "PLoS Med 2007, Box 1: hallmarks of the three observational designs and what each estimates; ambiguity of the words prospective and retrospective."
  - title: "The individualistic fallacy, ecological studies and instrumental variables: a causal interpretation"
    author: "T. Loney, N. J. Nagelkerke"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4350299/"
    license: "CC-BY-4.0"
    note: "Emerg Themes Epidemiol 2014: definition of ecological studies, ecological fallacy, when group-level exposure is informative."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A [risk ratio](../measures-of-association/risk-ratio-and-rate-ratio.md) is easy to compute and hard to earn. Before the division come the decisions that give the numbers their meaning: who is studied, who or what decides which of them are exposed, and whether they are watched forwards in time or asked about the past. These decisions form the **study design**. The picture to keep in mind is a camera and a population moving through time: some designs take one photograph, some film from beginning to end, some start from the last frame and rewind, and one design also directs the scene. The same population can be studied in each way, but not every way can answer the same question.

## Descriptive and analytical studies

A **descriptive study** reports how much disease there is and how it is distributed by person, place and time. Case reports, surveillance summaries and maps of mortality belong here. They reveal patterns and suggest explanations.

An **analytical study** tests an explanation, and its key feature is a **comparison group**. During an outbreak of hepatitis A in Pennsylvania in 2003, almost all the people who fell ill had eaten at one restaurant. That was a description. To find the food responsible, investigators also questioned people who had eaten there and stayed well. In the final report 91 % of the ill had eaten the mild salsa, against 35 % of the well, and the cause was traced to green onions in it. Without the second number the first proves little, because a popular dish is eaten by nearly everybody.

## Experimental and observational studies

Among analytical studies the first question is **who decides the exposure**.

In an **experimental study** the investigator does. In a *randomised controlled trial* chance assigns each person to the intervention or to the comparison, so that the groups differ at the start only by accident, in known and unknown characteristics alike. In a community trial, whole communities are assigned.

In an **observational study** the investigator only records exposures that arise from people's lives, work or medical care. The exposed may then differ from the unexposed in many ways. If people who are more severely ill are more often admitted to hospital, those admitted may die more often even if hospital care helps them. This mixing of effects is *confounding*.

Randomisation is therefore the stronger basis for a causal claim, but it is often impossible. Nobody may be assigned to smoke or to breathe asbestos, and a rare effect that takes thirty years to appear is out of reach of most trials.

## The observational designs

The second question is **how people enter the study**, and the third is **in which direction time runs**.

- A **cohort study** starts from people without the disease, classifies them by exposure, and follows them to see who becomes a case. The Framingham Study has followed residents of a town in Massachusetts since around 1950 in this way. A *historical* cohort does the same with existing records, so that exposure and outcome both lie in the past when the study begins.
- A **case-control study** starts from the outcome. It enrols people with the disease (cases) and a sample of people without it from the same population (controls), and compares their earlier exposures.
- A **cross-sectional study** examines a sample at one moment and records exposure and disease together, giving [prevalence](../disease-frequency/incidence-and-prevalence.md).
- An **ecological study** has groups, such as regions or years, as its units, or knows exposure only for groups.

![Five designs compared in rows, with E for exposure and O for outcome placed on a time axis of past, study start and future. In a randomised trial chance sets the exposure at the start and people are followed to the outcome; in a cohort people are chosen by exposure and followed; in a historical cohort past exposure and later outcome both come from records; in a case-control study people are chosen by outcome and the past exposure is looked up; in a cross-sectional study exposure and outcome are recorded at the same moment.](../../../figures/epidemiology-and-public-health/study-designs/study-designs-in-time.svg)

## What each design can measure

| design | natural measure | main strength | main weakness |
|---|---|---|---|
| randomised trial | risk or rate ratio | groups comparable at the start | cost, ethics, selected participants |
| cohort | risk or rate ratio | exposure recorded before disease; many outcomes | inefficient for rare diseases; losses to follow-up |
| case-control | odds ratio | efficient for rare diseases; many exposures | no risks; choice of controls; memory |
| cross-sectional | prevalence, prevalence ratio | quick; useful for planning | time order often unclear; favours long-lasting disease |
| ecological | correlation between groups | uses existing data; suits group-wide exposures | may not hold for individuals |

The last weakness is the **ecological fallacy**. Countries that eat more chocolate per head have been reported to win more Nobel prizes, but that does not show that the laureates were the ones eating it.

## One population, three studies

The numbers here are **invented**. In a closed population of 10 000 people without the disease, 2000 are exposed. Over ten years 60 of them become cases, and so do 80 of the 8000 unexposed.

**As a cohort.** Following everyone gives risks of $60/2000 = 3\,\%$ and $80/8000 = 1\,\%$, so $\text{RR} = 3$. The price is ten years of following 10 000 people to observe 140 cases.

**As a case-control study.** Take all 140 cases, and at the end of the period sample 280 controls from the $10\,000 - 140 = 9860$ people without the disease. Of those 9860, $2000 - 60 = 1940$ are exposed, so about $280 \times 1940/9860 = 55$ controls will be. The odds of exposure are $60/80 = 0.75$ in the cases and $55/225 = 0.244$ in the controls, and their ratio is

$$
\text{OR} = \frac{0.75}{0.244} = 3.07 ,
$$

close to the risk ratio of 3, from 420 people instead of 10 000. Something has been lost, though. In this sample $140/420 = 33\,\%$ of people are cases, a figure fixed by the investigator's decision to take two controls per case. It says nothing about the risk of disease, and the risks of 3 % and 1 % cannot be recovered without outside information. Why the *odds ratio* survives when the risks do not is explained on its own page.

**As a cross-sectional study.** A survey counts people who have the disease *now*. In a steady state the prevalence is about incidence times mean duration when the disease is rare. Suppose the exposure triples the incidence but the illness of exposed people lasts half as long, because they recover sooner or die sooner. Then

$$
\frac{P_1}{P_0} \approx \frac{3 I_0 \times \tfrac12 D_0}{I_0 D_0} = 1.5 .
$$

The survey would report a ratio of 1.5 for an exposure that triples the rate of disease. It measures having the disease, which combines getting it and keeping it.

**Checks.** If the exposure had no effect, exposed people would make up the same share of cases and controls and the odds ratio would be 1. If it did not affect duration, the prevalence ratio would return to about 3.

**Why rarity decides.** A cohort of $n$ people with risk $R$ yields about $nR$ cases. For a disease with a ten-year risk of 1 in 10 000, following 10 000 people for ten years would yield about one. A case-control study begins with the cases already found.

## Common mistakes

**Ranking designs without a question.** Trials stand high for the effect of a treatment, but to learn how many people have diabetes today a survey is the right tool.

**Calling case-control studies "cohorts in reverse with the same output".** They are chosen by outcome, so a risk computed inside the sample is meaningless.

**Using "prospective" and "retrospective" as names of designs.** The words are used in several incompatible ways. It is clearer to say when exposure, outcome and selection of participants took place.

**Believing that a large study is an unbiased one.** Size reduces random error. It does nothing against confounding, biased selection or poor measurement, which it only makes more precise.

**Expecting proof from one study.** Causal conclusions rest on several studies with different weaknesses pointing the same way.

## Place in the wiki

This page uses the [risk ratio and rate ratio](../measures-of-association/risk-ratio-and-rate-ratio.md) and the measures of [incidence](../disease-frequency/incidence-rate-and-person-time.md) behind them. Separate pages take up *cross-sectional studies*, *cohort studies*, *case-control studies* and *randomised controlled trials*, and *systematic reviews and meta-analysis* combine their results. The ways in which each can go wrong are treated under *selection bias*, *information bias* and *confounding*.
