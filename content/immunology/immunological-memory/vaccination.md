---
id: immunology/immunological-memory/vaccination
title: "Vaccination"
summary: "The principle of inducing protective immunological memory by exposure to a harmless form or part of a pathogen."
prerequisites: [immunology/immunological-memory/primary-and-secondary-immune-responses]
tags: [immunology, vaccination, immunological-memory, vaccine-effectiveness, public-health]
aliases: [vaccinazione, immunizzazione attiva, profilassi vaccinale]
references:
  - title: "Principles of Vaccination (Pink Book, chapter 1)"
    author: "Centers for Disease Control and Prevention"
    url: "https://www.cdc.gov/pinkbook/hcp/table-of-contents/chapter-1-principles-of-vaccination.html"
    license: "public-domain"
    note: "Active and passive immunity, memory B cells, live and inactivated vaccines, number of doses, interference by antibody."
  - title: "Contribution of vaccination to improved survival and health: modelling 50 years of the Expanded Programme on Immunization"
    author: "A. J. Shattock, H. C. Johnson, S. Y. Sim, A. Carter, P. Lambach, et al."
    url: "https://doi.org/10.1016/S0140-6736(24)00850-X"
    license: "CC-BY-4.0"
    note: "Model estimate of 154 million deaths averted since 1974 by vaccines against 14 pathogens, 146 million in children under 5."
  - title: "Role of Multivalency and Antigenic Threshold in Generating Protective Antibody Responses"
    author: "M. K. Slifka, I. J. Amanna"
    url: "https://doi.org/10.3389/fimmu.2019.00956"
    license: "CC-BY-4.0"
    note: "Long-lived plasma cells, repetitive antigens, stable antibody after HPV vaccination, protection against hepatitis B after antibody has waned."
  - title: "Generation of High Quality Memory B Cells"
    author: "T. Inoue, R. Shinnakasu, T. Kurosaki"
    url: "https://doi.org/10.3389/fimmu.2021.825813"
    license: "CC-BY-4.0"
    note: "Standing antibody as first defence, memory B cells and variants, conserved targets of influenza virus."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The [secondary response](primary-and-secondary-immune-responses.md) is fast and strong, but it has an awkward entry requirement: one must first survive the primary one. For some infections that is a dangerous examination to sit without preparation.

**Vaccination** gets round this. It shows the immune system the marks by which it can recognise a pathogen, in a form that does not cause the disease. The first response then takes place at leisure. When the real pathogen arrives, it meets a body that behaves as if it had been there before. A fire drill works in the same way: the route is learnt without the fire.

## The principle

A **vaccine** is a preparation that induces a protective immune response, and usually [immunological memory](immunological-memory.md), without causing the disease it protects against. It must satisfy three demands.

1. **The right antigen.** It must contain, or cause the body to make, structures of the pathogen against which a response is protective. For tetanus this is the toxin, for measles virus chiefly its surface proteins.
2. **A danger signal.** An antigen alone, however foreign, often provokes little. Dendritic cells must be alerted through their sensors for microbes and damage. A live or whole microbe brings such signals with it. Purified proteins usually need an added substance, an **adjuvant**, such as an aluminium salt.
3. **Harmlessness.** The capacity to cause disease must be removed or strongly reduced.

The demands pull against each other. The more a vaccine resembles the real infection, the more complete the response, and the more care its safety needs. How weakened live organisms, inactivated ones, single components, toxoids, conjugates, viral vectors and mRNA resolve this conflict is the subject of *types of vaccines*.

## From injection to protection

- **Hours to days.** Cells at the site take up the antigen, and dendritic cells carry it to the draining lymph node.
- **First weeks.** The matching clones of T and B cells are selected and multiply. Short-lived plasma cells give a first wave of antibody. Germinal centres begin to improve it.
- **Afterwards.** Most of the cells die. Long-lived plasma cells, memory B cells and memory T cells remain.
- **Further doses.** A later dose calls up memory. It raises the level of antibody and its affinity, and often the number of long-lived plasma cells. That is why many vaccines without live organisms are given as a series. If the interval is short, the response has less time to mature.

**How it then protects.** Nearly all vaccines in routine use are thought to act mainly through antibody that is present *before* the pathogen arrives. If its level is high enough, the infection is stopped at the start or while still small. If the level has fallen, memory cells must respond. That takes days, which suffices against a slow disease such as hepatitis B and may be too long against a fast one such as meningococcal disease. T cells matter for help throughout, and for limiting an infection that has got through.

![Top, the principle: a vaccine with antigen and danger signal leads in the lymph node to selection of clones and a first response; antibody and memory B and T cells stay. On exposure, enough antibody stops the pathogen; with too little, recall needs days and is in time if the disease is slow. Bottom left, areas to scale for 1000 children of whom 95 percent are vaccinated: 43 of 950 vaccinated children fall ill, 4.5 percent, and 45 of 50 unvaccinated, 90 percent. Bottom right, share of all cases who were vaccinated against the share of children vaccinated, for effectiveness of 0, 80 and 95 percent; at 95 percent effectiveness and 95 percent coverage it is 49 percent, and all curves reach 100 percent when everybody is vaccinated.](../../../figures/immunology/immunological-memory/vaccination-principle.svg)

## Measuring the effect

Let $r_\text{v}$ be the risk of the disease in vaccinated people, and $r_\text{u}$ the risk in comparable unvaccinated people over the same period. The **vaccine effectiveness** is the fraction of the risk that is removed:

$$
VE = \frac{r_\text{u} - r_\text{v}}{r_\text{u}} = 1 - \frac{r_\text{v}}{r_\text{u}} .
$$

In a randomised trial the same quantity is called *efficacy*. A Cochrane review of vaccines against [measles, mumps, rubella and varicella in children](https://doi.org/10.1002/14651858.CD004407.pub5) pooled cohort studies and found a risk ratio of 0.05 for measles after one dose, so $VE = 1 - 0.05 = 95\,\%$ (confidence limits of the ratio 0.02 to 0.13, or 87 to 98 % effectiveness).

$VE$ depends on what is counted. A vaccine may prevent severe disease better than mild disease, and mild disease better than infection.

## Worked example: why vaccinated children appear among the sick

A school has 1000 children, and 95 % of them are vaccinated. Measles enters. Suppose that 90 % of the unvaccinated fall ill and that $VE = 95\,\%$. The attack rate is chosen for the illustration.

- Unvaccinated: 50 children, $50 \times 0.90 = 45$ cases.
- Vaccinated: 950 children with a risk of $0.90 \times 0.05 = 4.5\,\%$, so $950 \times 0.045 = 43$ cases.

Nearly half of the sick, 43 of 88, were vaccinated. One might conclude that the vaccine hardly works. Yet an unvaccinated child had a risk of 90 % and a vaccinated one of 4.5 %, twenty times less. Without the vaccine there would have been 900 cases.

In general, with a vaccinated share $c$, the share of cases who are vaccinated is

$$
f = \frac{c\,(1-VE)}{c\,(1-VE) + (1-c)} .
$$

**Checks.** If the vaccine does nothing, $VE = 0$ and $f = c$: vaccinated people are represented as in the population. If it is perfect, $f = 0$. And if *everybody* is vaccinated, $f = 1$ for any imperfect vaccine: all the remaining cases, however few, are in vaccinated people. The share alone says nothing until it is compared with $c$. Here 49 % is far below 95 %.

The calculation is also pessimistic. Where so many are immune, an outbreak often dies out before it reaches everyone. Those who are not immune are then protected by the immunity of the others, because chains of transmission break. How large the immune share must be is worked out under *herd immunity threshold*. This indirect effect requires that the vaccine reduces transmission. It does not exist for tetanus, which is caught from the environment and not from other people.

## Why some vaccines last and others do not

- **Form of the antigen.** Surfaces that repeat an epitope many times, like the shell of a virus, tend to give long-lived plasma cells. After vaccination against human papillomavirus the antibody level stays nearly constant for years.
- **Help.** Pure polysaccharides recruit no T cells and leave little memory. Linked to a protein, the same sugar does.
- **Age.** Infants respond less well and lose antibody sooner, partly because of antibody from the mother. In old age responses are weaker again.
- **Change of the target.** Protection against influenza fades partly because the virus alters the sites that antibodies recognise. Some parts change little, but they are poor at attracting B cells.

For several important infections, among them HIV infection, vaccines remain missing or only partly effective. Where a natural infection does not itself leave solid immunity, a vaccine must do better than nature.

## Risks

A vaccine is given to healthy people, so harm is weighed strictly. Soreness, fatigue and fever for a day or two are signs of the innate response and are common. Serious effects are rare, and so can be detected only in very large groups. The Cochrane review mentioned above estimated one additional febrile seizure for every 1150 to 1700 doses of vaccine against measles, mumps and rubella, and about one case of immune thrombocytopenia, a shortage of platelets, for every 40 000. It found no evidence of an association with autism in studies of about 1.2 million children. Live vaccines can multiply without restraint in people with severe immunodeficiency.

## A note on history

Scratching material from smallpox scabs into the skin, *variolation*, was practised in Asia long before it came to England around 1720. It protected, but sometimes killed. In 1798 Edward Jenner published his experiments with the milder cowpox, and the Latin word for cow, *vacca*, gave the method its name. Smallpox was declared eradicated in 1980. A modelling study estimated that vaccination against 14 diseases has averted 154 million deaths since 1974, most of them in children under five. Such a number rests on a comparison with a world that did not exist, and is an estimate.

## Misconceptions and limits

- *"A vaccine works like a drug against the microbe."* It acts on the person. The protection is made by the body and takes days to weeks to appear.
- *"Vaccinated means immune."* A few people do not respond, and in others protection wanes. $VE$ is an average.
- *"No antibody left means no protection."* After hepatitis B vaccination, people who once responded usually remain protected against chronic infection when antibody is no longer measurable. For fast infections the statement is closer to the truth.
- *"Many vaccines overload the immune system."* Each concerns a tiny part of an enormous repertoire of clones.
- **Limits.** The formula assumes that vaccinated and unvaccinated people are equally exposed. Often they are not, which is why observational estimates need adjustment.

## Place in the wiki

This page applies [immunological memory](immunological-memory.md) and the [difference between first and second responses](primary-and-secondary-immune-responses.md). *Types of vaccines* describes the designs, *passive immunity* the alternative of borrowed antibody, and *herd immunity threshold* the effect on populations.
