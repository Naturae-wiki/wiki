---
id: epidemiology-and-public-health/study-designs/cohort-studies
title: "Cohort studies"
summary: "Studies that follow exposed and unexposed people over time to compare how often disease develops, prospectively or from records."
prerequisites: [epidemiology-and-public-health/study-designs/epidemiological-study-designs]
tags: [epidemiology, study-design, cohort-study, follow-up, person-time, healthy-worker-effect]
aliases: [studi di coorte, studio di coorte]
references:
  - title: "Principles of Epidemiology in Public Health Practice, 3rd ed., Lesson 1: Introduction to Epidemiology, Section 7"
    author: "Centers for Disease Control and Prevention"
    url: "https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson1/section7.html"
    license: "public-domain"
    note: "Definition, prospective and retrospective cohorts, Framingham, Nurses' Health Studies, the 2004 cyclosporiasis outbreak."
  - title: "Strengthening the Reporting of Observational Studies in Epidemiology (STROBE): explanation and elaboration"
    author: "J. P. Vandenbroucke, E. von Elm, D. G. Altman, P. C. Gøtzsche, C. D. Mulrow, S. J. Pocock, C. Poole, J. J. Schlesselman, M. Egger"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2020496/"
    license: "CC-BY-4.0"
    note: "PLoS Med 2007: open and closed cohorts, risks and rates, ambiguity of prospective and retrospective, matching, selective loss to follow-up and the HIV programme example."
  - title: "Semiconductor Work, Leukemia, and Cancer Risk: A Systematic Review and Meta-Analysis"
    author: "K. Kim, H. K. Sung, K. Lee, S. K. Park"
    url: "https://doi.org/10.3390/ijerph192214733"
    license: "CC-BY-4.0"
    note: "Cancer incidence and mortality ratios against the general population (0.87, 0.70) and against other workers (1.00); healthy worker effect."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In 2004 an outbreak of cyclosporiasis, an intestinal infection, struck a residential facility in Pennsylvania. The people at risk could be listed. Investigators asked what each had eaten, compared how often illness followed each dish, and traced the outbreak to snow peas. That is a **cohort study** in its shortest form. Start with people who could all become ill, sort them by exposure, and count who does.

The strength of the idea is that it runs in the direction of cause and effect: exposure first, disease later. Its difficulty is also contained in the definition. People have to be *followed*, and following people is slow, expensive and never complete.

## Definition and forms

A **cohort** is a group of people who share a starting point and are observed over time. In a cohort study

1. the participants are free of the outcome at the start, so that every case counted is a *new* case;
2. they are classified by exposure, which the investigator observes but does not assign;
3. all groups are followed in the same way, and the occurrence of the outcome is compared.

The unexposed group supplies the baseline: how much disease there would be anyway, if the two groups are otherwise alike.

**When are the data collected?** In a **prospective** cohort the exposure is recorded now and disease is awaited. The Framingham Study has followed more than 5000 residents of one town in this way since around 1950, and the Nurses' Health Studies, begun in 1976 and 1989, more than 100 000 nurses each. In a **historical** or retrospective cohort, exposure and outcome have both already happened and are reconstructed from records. This suits groups that can be listed afterwards, such as the workers of a factory or the guests at a wedding. The logic is the same, from exposure to outcome. Authors use the two words in different ways, so it is better to state when each item was recorded.

**Can people join or leave?** In a **closed** cohort membership is fixed at the start, and both risks and rates can be calculated. In an **open** cohort, such as the population of a town, people enter and leave during the study. Each contributes only the time they are observed, so the natural measure is the [incidence rate](../disease-frequency/incidence-rate-and-person-time.md).

## What is measured

With $a$ cases among $n_1$ exposed people and $c$ among $n_0$ unexposed, the risks over the whole period are $R_1 = a/n_1$ and $R_0 = c/n_0$, and their ratio is RR. If follow-up differs between people, let $T_1$ and $T_0$ be the person-time at risk in each group. The rates are $a/T_1$ and $c/T_0$, and

$$
\text{IRR} = \frac{a/T_1}{c/T_0}.
$$

These are the measures of the page on the [risk ratio and rate ratio](../measures-of-association/risk-ratio-and-rate-ratio.md). Because absolute risks and rates are known, differences can be reported too. One cohort can also study many outcomes of the same exposure, since any disease that appears may be counted.

## Worked example: a cohort with losses

The numbers are invented. A group of 2000 exposed and 4000 unexposed people is followed for ten years.

| | start | cases | lost to follow-up |
|---|---|---|---|
| exposed | 2000 | 120 | 200 |
| unexposed | 4000 | 90 | 300 |

**Risks, counting nobody lost as a case.** $R_1 = 120/2000 = 6.0\,\%$ and $R_0 = 90/4000 = 2.25\,\%$, so $\text{RR} = 2.67$.

**Rates.** A person who becomes a case or is lost stops contributing time. If this happens on average halfway, each such person removes 5 of the 10 years:

$$
T_1 = 2000\times 10 - (120+200)\times 5 = 18\,400, \qquad T_0 = 4000 \times 10 - (90+300)\times 5 = 38\,050
$$

person-years. The rates are $120/18\,400 = 6.52$ and $90/38\,050 = 2.37$ per 1000 person-years. Their ratio is $\text{IRR} = 2.76$ and their difference is $4.2$ cases per 1000 person-years.

**How much could the lost people matter?** Leaving them out gives $\text{RR} = (120/1800)/(90/3700) = 2.74$, which assumes that they had the same risk as those who stayed. Nobody knows that, but the limits can be calculated. If every lost exposed person had become a case and no lost unexposed person had, then $\text{RR} = (320/2000)/(90/4000) = 7.1$. In the opposite extreme $\text{RR} = (120/2000)/(390/4000) = 0.62$, and the association would be reversed.

![Top: bars drawn to scale for 2000 exposed people, of whom 1680 stay free of disease, 200 are lost and 120 become cases, and 4000 unexposed people, of whom 3610 stay free, 300 are lost and 90 become cases. Bottom: the risk ratio on a logarithmic scale is 7.11 if all lost exposed people became cases and no lost unexposed person did, 2.74 if the lost had the same risk as those kept, 2.67 if none of the lost became a case, and 0.62 if all lost unexposed people became cases and no lost exposed person did.](../../../figures/epidemiology-and-public-health/study-designs/cohort-losses.svg)

The extremes are implausible, yet they teach something. Losses of 10 % and 7.5 % sound small, but the study lost 500 people and observed only 210 cases. **Losses should be compared with the number of cases, not with the size of the cohort.**

**Checks.** With no losses the first two risk ratios coincide, and the two extremes close on them. With equal risks in both groups the ratios are 1. When the disease is uncommon in both groups, RR and IRR should be close, and they are.

## Why losses can bias

Losing people at random costs only precision. The danger is loss that depends on what is going to happen. In a report on treatment programmes for people with HIV, those lost to follow-up had a lower median CD4 count at the start than those who stayed, 64 against 123 cells per microlitre, in the programmes that did not actively trace them. Those who disappeared were therefore more ill, and results based on the remainder looked too good. If such loss is also more common in one exposure group, the comparison itself is distorted. This is a form of *selection bias*.

## Choosing the comparison

The unexposed should resemble the exposed in everything but the exposure. Internal comparisons, between more and less exposed members of one group, usually come closer to this than a comparison with the general population. Employed people are on average healthier than the whole population, which includes those too ill to work. This is the **healthy worker effect**.

A meta-analysis of studies on semiconductor workers shows how much the choice may matter. Compared with the general population, workers had fewer cancers than expected, with a ratio of 0.87 (95 % confidence interval 0.82 to 0.92). When people who worked in chip fabrication were compared with colleagues in offices or assembly, the ratio was 1.00 (0.93 to 1.07). The apparent protection vanished. The two comparisons do not ask quite the same question, and neither number alone proves the absence of a hazard.

Careful choice of the comparison and *matching* reduce differences between groups. They cannot remove unknown ones, so *confounding* remains the main threat in cohorts.

## Common mistakes and limits

- **Using cohorts for rare diseases.** With $n$ people and risk $R$ the expected number of cases is $nR$. For a risk of 1 in 10 000 over the study period, even 50 000 people yield about 5 cases. A *case-control study* is then more efficient. A rare *exposure*, by contrast, suits a cohort, because exposed people can be recruited deliberately.
- **Counting time before exposure as exposed time.** Suppose everybody has a death rate of 10 per 100 person-years. A thousand people start a drug after waiting one year on average, and are then observed for two years, with 200 deaths. The correct rate is $200/2000 = 10$ per 100. If the waiting year is included, it becomes $200/3000 = 6.7$, and a useless drug seems to prevent a third of the deaths. During the wait these people could not have died and still be counted as users. The time is called *immortal*.
- **Assuming exposure is fixed.** People stop smoking and change jobs. A single measurement at the start slowly becomes out of date, and long studies measure again.
- **"Prospective means reliable."** A historical cohort with good records can be better than a prospective one that loses half its members. What matters is that exposure was recorded without knowledge of the outcome.
- **"A cohort proves causation."** It shows that exposure came before recorded disease. It does not show that the groups were otherwise alike.

## Place in the wiki

The [overview of study designs](epidemiological-study-designs.md) places cohorts beside the alternatives. *Randomised controlled trials* share their structure but let chance decide the exposure, and *case-control studies* can be read as an efficient way of sampling from a cohort. *Random error and confidence intervals in epidemiology* shows how precise the ratios are.
