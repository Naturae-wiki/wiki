---
id: epidemiology-and-public-health/public-health/levels-of-prevention
title: "Levels of prevention"
summary: "Primary, secondary and tertiary prevention, which act before disease starts, detect it early, or limit its consequences."
prerequisites: [epidemiology-and-public-health/public-health/determinants-of-health]
tags: [epidemiology, public-health, prevention, primary-prevention, secondary-prevention, tertiary-prevention, screening]
aliases: [livelli di prevenzione, prevenzione primaria secondaria e terziaria]
references:
  - title: "Preventive healthcare"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Preventive_healthcare"
    license: "CC-BY-SA-4.0"
    note: "Definitions and examples of primordial, primary, secondary, tertiary and quaternary prevention; Leavell and Clark, 1940s; boundary depends on definitions; debate on cost savings."
  - title: "Celiac Disease Prevention"
    author: "C. Meijer, R. Shamir, H. Szajewska, L. Mearin"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6284033/"
    license: "CC-BY-4.0"
    note: "Front Pediatr 2018 review: Table 1 (three levels), infant feeding trials and meta-analyses showing no effect on risk, case finding and screening, adherence to the gluten-free diet."
  - title: "Effects of exercise-based cardiac rehabilitation delivery modes on exercise capacity and health-related quality of life in heart failure: a systematic review and network meta-analysis"
    author: "T. K. Tegegne, J. C. Rawstorn, R. A. Nourse, K. T. Kibret, K. Y. Ahmed, R. Maddison"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC9185675/"
    license: "CC-BY-4.0"
    note: "Open Heart 2022, abstract: 139 randomised trials, 18,670 participants; exercise capacity improved with several modes of delivery."
  - title: "Principles of Epidemiology in Public Health Practice, 3rd ed., Lesson 3: Measures of Risk, Section 5"
    author: "Centers for Disease Control and Prevention"
    url: "https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section5.html"
    license: "public-domain"
    note: "Varicella in Oregon schools, 2002: 18 of 152 vaccinated and 3 of 7 unvaccinated children became ill."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
"Prevention is better than cure" suggests that prevention is one thing, done before illness. In public health the word covers more: stopping a disease from starting, catching it before it is felt, and keeping an established disease from doing its worst. These are the three classic **levels of prevention**. The picture to keep in mind is a river with a waterfall downstream. One can fence the bank so that nobody falls in, watch the water and pull people out early, or build defences at the edge of the falls. All three save people, but they act at different places, on different people, and change different numbers. The scheme grew out of the work of Hugh Leavell and Gurney Clark, who coined the term *primary prevention* in the 1940s and later added the other two.

## The course of a disease

The levels are defined by when they act, so the starting point is a disease's **natural course**, simplified into stages. At first a person has no particular risk. Then one or more [determinants](determinants-of-health.md) put them at risk: a cigarette, a polluted street, an absent vaccine. At some point the disease begins, often silently. Later come symptoms, usually followed by diagnosis, and then recovery, disability or death.

Two moments matter most. **Onset** separates people without the disease from people with it. The **usual time of diagnosis**, when symptoms bring a person to care, separates hidden from recognised disease. The interval between them is a window in which the disease exists and might be found, but has not announced itself.

![Top: the course of a disease in four stages, no risk factor, at risk without disease, disease without symptoms, and symptoms, divided by exposure, onset and usual diagnosis; primordial, primary, secondary and tertiary prevention act on the four stages in that order. Bottom: bars of cases and deaths in an invented population of 100 000: no programme 2000 cases and 840 deaths; primary prevention 1500 and 630; secondary 2000 and 520; tertiary 2000 and 680; all three together 1500 and 330.](../../../figures/epidemiology-and-public-health/public-health/levels-of-prevention-timeline.svg)

## The three levels

**Primary prevention** acts before onset, on people who do not have the disease. It removes or reduces a cause, or makes people resistant to it. Vaccination, clean water, limits on exposure to hazards at work and measures against smoking all belong here. Its signature is a fall in **incidence**: fewer people become cases. In an outbreak of varicella in Oregon schools in 2002, for example, 12 % of vaccinated and 43 % of unvaccinated children fell ill (18 of 152 against 3 of 7, so a small comparison).

**Secondary prevention** acts between onset and the usual diagnosis. It aims to find disease early and treat it while treatment can achieve more. Its main tool is *screening*, the testing of people without symptoms, always completed by a confirmatory test and an effective treatment. It does not stop the disease from starting. Its signature is a **shift towards earlier stages** and, if early treatment works, fewer deaths or complications per case.

**Tertiary prevention** acts once the disease is established. It aims to limit complications, disability and loss of function, through treatment and rehabilitation. Its signature is **better outcomes among people with the disease**. Exercise-based rehabilitation for people with heart failure is an example: a systematic review of 139 randomised trials found that it improves exercise capacity, although about half of the trials had a high risk of bias.

Two further terms extend the scheme at its ends. **Primordial prevention** acts before the risk factors themselves appear, for instance by keeping the air clean or shaping cities so that people walk. **Quaternary prevention** protects people from unnecessary medical intervention and the harm it does. It is not a later stage on the time line: overtreatment can occur at any level.

## One disease at three levels

Coeliac disease, an immune reaction to gluten in genetically susceptible people, shows that the levels are questions to be answered by evidence, not guarantees.

- *Primary:* could it be avoided? Researchers hoped that the timing of the first gluten in an infant's diet, or breastfeeding, would lower the risk. Early retrospective studies were encouraging, but randomised trials and later meta-analyses found no effect. No proven primary prevention followed.
- *Secondary:* many people have the disease without knowing it. Testing people with suggestive symptoms or in high-risk groups, such as close relatives, finds some of them early. Screening everybody would find more, but whether the benefits justify it is debated.
- *Tertiary:* in people with the diagnosis, support in following a gluten-free diet reduces the impact of the disease.

## What each level changes: a worked model

Take $N$ people without the disease. Let $r$ be the risk of developing it over some period, $s$ the share of cases found early, and $f_e$ and $f_l$ the fraction of cases found early and late who die of it. The cases number $Nr$. Of these $Nrs$ are found early and $Nr(1-s)$ late, so

$$
\text{deaths} = N r\left[s f_e + (1 - s) f_l\right] .
$$

Primary prevention lowers $r$, secondary raises $s$, and tertiary, in this simple version, lowers $f_l$.

All the values that follow are invented. Let $N = 100\,000$, $r = 2\,\%$, $s = 20\,\%$, $f_e = 10\,\%$ and $f_l = 50\,\%$. There are 2000 cases, 400 found early and 1600 late, and $400 \times 0.1 + 1600 \times 0.5 = 840$ deaths.

| programme | change | cases | deaths | deaths avoided |
|---|---|---|---|---|
| none | | 2000 | 840 | |
| primary | $r$: 2 % to 1.5 % | 1500 | 630 | 210 |
| secondary | $s$: 20 % to 60 % | 2000 | 520 | 320 |
| tertiary | $f_l$: 50 % to 40 % | 2000 | 680 | 160 |
| all three | all of the above | 1500 | 330 | 510 |

Two lessons do not depend on the invented numbers. First, only primary prevention changes the number of cases. Secondary and tertiary prevention save lives among the same 2000 people, who still have to live with the disease and its treatment. Second, the effects do not add. Separately the programmes avoid $210 + 320 + 160 = 690$ deaths, together only 510, because a death can be avoided only once: someone who never falls ill cannot also be saved by early detection.

**Checks.** If $r = 0$ there are no cases and no deaths, and the other levels have nothing to do. If $s = 1$, tertiary prevention of late cases has no effect. If $f_e = f_l$, then $s$ cancels and deaths are $N r f_l$: finding a disease early is useless when early treatment does no better than late treatment. This last case is the most important condition behind any screening programme.

The levels also move [prevalence](../disease-frequency/incidence-and-prevalence.md) differently. Since prevalence is roughly incidence times duration when it is low, primary prevention lowers it, while tertiary prevention that prolongs life *raises* it. A growing number of people living with a disease can be a sign of success.

## Common mistakes and limits

**Thinking that screening prevents the disease.** Usually it finds it. Some screening does prevent, when what is found and removed is a precursor, so the label depends on what is counted as "the disease".

**Attaching a level to an action rather than to a target.** Treating high blood pressure is often listed as secondary prevention, because it acts on a condition found early. With stroke as the target, the same treatment comes before onset and is primary. The level has no meaning until the disease is named.

**Judging early detection by survival after diagnosis.** Moving the diagnosis earlier lengthens the measured survival even if death comes on the same day. The *biases of screening* have their own page.

**Assuming that prevention always saves money or always helps.** Primary and secondary prevention are offered to many people who would never have fallen ill, so small harms and costs are multiplied by large numbers. Some measures save money, others are worth their cost without saving any, and some fail when tested.

**Taking the stages literally.** Many diseases have no sharp onset, some never progress, and one person can be at different stages of several diseases at once.

## Place in the wiki

This page turns the [determinants of health](determinants-of-health.md) into points of action: primordial and primary prevention act on them directly. Next come *population and high-risk prevention strategies*, which ask whether to act on everyone or on those at highest risk, and *screening programmes*, which set out the conditions that secondary prevention must meet.
