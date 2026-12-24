---
id: pathology/neoplasia/tumour-grading-and-staging
title: "Tumour grading and staging"
summary: "The distinction between grade, how abnormal tumour cells look, and stage, how far the tumour has spread, and the logic of the TNM system of tumour, node and metastasis."
prerequisites: [pathology/neoplasia/invasion-and-metastasis]
tags: [pathology, neoplasia, tnm, grading, staging, prognosis, stage-migration]
aliases: [gradazione e stadiazione dei tumori, stadiazione TNM, grado e stadio del tumore]
references:
  - title: "TNM staging system"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/TNM_staging_system"
    license: "CC-BY-SA-4.0"
    note: "Meaning of T, N, M, prefixes, G and R, grouping into stages, exceptions, history from Denoix to the current editions."
  - title: "Will Rogers phenomenon"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Will_Rogers_phenomenon"
    license: "CC-BY-SA-4.0"
    note: "Why moving members between groups can raise both averages, and its description in cancer staging by Feinstein and colleagues in 1985."
  - title: "ISUP Grade Group Migration Between Prostate Biopsy and Radical Prostatectomy: A Systematic Review of Emerging Predictors"
    author: "V. Pasecinic, D. Novacescu, F. Zara, C.-S. Dumitru, A. Armega-Anghelescu, S. Latcu, and others"
    url: "https://doi.org/10.3390/biomedicines14081736"
    license: "CC-BY-4.0"
    note: "Five grade groups of prostate cancer, and how often the grade of a biopsy differs from that of the removed gland."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
To judge how serious a fire is, one may ask two things. How fiercely does it burn? And how much of the building has it reached? A fierce fire may still be confined to one room, and a slow one may have crept through three floors. The answers are related, but neither replaces the other. Pathology asks the same two questions of a malignant tumour. The first is answered by the **grade**, the second by the **stage**.

## Two questions, two answers

**Grade** describes how far the tumour differs, under the microscope, from the tissue it came from. It is judged on the cells and their arrangement. A *low-grade* tumour is well differentiated, still building, for example, recognisable glands. A *high-grade* tumour is poorly differentiated, with irregular nuclei, many divisions and little structure.

**Stage** describes how far the tumour has spread at a given moment: its size or depth, the lymph nodes, and distant organs. It is judged by examination, imaging, surgery and the pathologist's study of the tissue removed.

| | Grade | Stage |
|---|---|---|
| Asks | how abnormal? | how far? |
| Looks at | cells and architecture | the body |
| Seen as a sign of | behaviour, speed | extent reached so far |
| Typical scale | G1 to G3 or G4 | 0, I, II, III, IV |

Stage is often the stronger guide to outlook, because distant spread weighs so heavily. This varies with the tumour. In localised prostate cancer, grade is regarded as the most powerful single predictor.

![Above, three panels of tissue. Low grade: round regular glands with small even nuclei. Intermediate: misshapen, partly fused glands with larger nuclei. High grade: no glands, scattered nuclei of very different sizes. In the middle, the stage: four tumours T1 to T4 reach ever deeper through a wall of lining, submucosa, muscle and outer layer; two of three regional nodes contain tumour; a distant organ holds three deposits. Below, bars for an invented example, before and after a better scan: survival in the group called localised 73 and 80 %, in the group called metastatic 10 and 16 %, in all 100 people 48 and 48 %.](../../../figures/pathology/neoplasia/tumour-grading-and-staging.svg)

## How a grade is built

Each organ has its own system. Invasive breast cancer shows the principle well. In the Nottingham method three features each receive 1 to 3 points:

- **tubule formation**: tubules in more than 75 % of the tumour score 1, in 10 to 75 % score 2, in less than 10 % score 3;
- **nuclear pleomorphism**, the variation in size and shape of the nuclei;
- **mitoses** counted in a fixed area, with limits that depend on the field of the microscope.

A total of 3 to 5 is grade 1, 6 or 7 grade 2, 8 or 9 grade 3.

**A small calculation.** A tumour with tubules in 40 % of its area (2 points), very irregular nuclei (3) and an intermediate mitotic count (2) has a total of 7, grade 2. If the count had been slightly higher and scored 3, the total would be 8, grade 3. The tumour has hardly changed, but its label has. Grade cuts a continuous scale into boxes, and cases near an edge are uncertain. Pathologists who grade the same breast cancers agree only moderately to well, depending on the study.

The prostate uses the *Gleason* system, based on architecture alone. Its scores are now condensed into five **grade groups**, from 1 (score up to 6) to 5 (score 9 or 10).

## The logic of TNM

The most widely used system was developed by Pierre Denoix between 1943 and 1952. Three letters follow the path described in [invasion and metastasis](invasion-and-metastasis.md).

- **T**, the primary *tumour*: T1 to T4 for growing size or depth, **Tis** for carcinoma in situ, T0 if no primary is found.
- **N**, the regional lymph *nodes*: N0 if they are free, N1 to N3 for growing involvement.
- **M**, distant *metastasis*: M0 or M1.

The meaning of the numbers is defined separately for each organ. In some, such as the breast, T depends largely on diameter. In the bowel it depends on depth: T1 reaches the submucosa, T2 the muscle layer, T3 passes through it, and T4 reaches the outer surface or neighbouring structures.

Small letters say how the information was obtained. **c** is clinical, from the evidence gathered before treatment; **p** is pathological, from the tissue removed; **y** marks assessment after earlier treatment; **r** a recurrence. So cT2 and pT3 for the same tumour do not contradict each other. The second examination saw more. An X, as in NX, means *not assessable*, which is not the same as zero.

**From letters to stages.** Four T, four N and two M categories already give $4\times4\times2 = 32$ combinations, too many to compare. They are therefore grouped by similar outlook. As a rough rule:

- stage 0: Tis;
- stages I and II: confined to the organ of origin;
- stage III: regional nodes involved;
- stage IV: distant metastasis.

Two examples: pT1 pN0 M0 is typically stage I, while any tumour with M1 is typically stage IV, however small the primary. Many organs depart from the rule, and some groupings now include grade or molecular markers.

## Worked example: everyone improves, nobody benefits

Stage depends on how hard one looks. Take 100 people with the same cancer, with invented numbers for survival at five years:

- 50 with truly localised disease, survival 80 %;
- 10 with metastases too small for the old scan, survival 40 %;
- 40 with visible metastases, survival 10 %.

**Old scan.** The 10 are counted as localised. Survival in that group is

$$
\frac{50\times0.80 + 10\times0.40}{60} = \frac{44}{60} = 73\,\%,
$$

and in the metastatic group 10 %.

**New scan.** The 10 are moved. The localised group is now the 50 alone, with 80 %. The metastatic group has

$$
\frac{10\times0.40 + 40\times0.10}{50} = \frac{8}{50} = 16\,\% .
$$

Survival has risen *in both groups*. Yet the same 48 of 100 people are alive, before and after. This is **stage migration**, or the **Will Rogers phenomenon**, described in cancer by Alvan Feinstein and colleagues in 1985.

**Why it works.** The people moved do worse than the average of the group they leave and better than the average of the one they join. **Check:** if the 10 had the same survival as the localised group, 80 %, moving them would leave that group unchanged at 80 % and raise only the other. The effect needs a difference.

The lesson is practical. Survival by stage should be compared between hospitals or decades only if the methods of staging were alike. The figure for all patients together is immune to the shift.

## What the labels are for

Grade and stage make groups of people with similar outlook. They help to choose treatments, to compare results and to select people for trials. They also allow doctors in different countries to describe a tumour in the same few symbols. They describe *groups*. For one person they give a probability, on which age, general health, molecular features and response to treatment also bear.

## Misconceptions and limits

**"Grade 3 and stage III are the same thing."** They answer different questions. A grade 3 tumour can be stage I, and a grade 1 tumour can be stage IV.

**"The stage is updated as the disease changes."** By convention the stage at diagnosis is kept. Later events are described in addition, for example with the prefix r.

**"M0 means there are no metastases."** It means none was detected. Cells below the limit of the method escape.

**"The biopsy gives the final grade."** A needle samples a small part of a varied tumour. In studies of prostate cancer the grade group of the removed gland agreed with the biopsy in only 44 to about 70 % of men, and was more often higher than lower.

**Not every cancer fits.** Leukaemias, which have no single primary site, and tumours of the brain are not staged by TNM. Lymphomas have a system of their own.

**The rules change.** Revised editions appear every few years, so a stage should be read with the edition used.

## Place in the wiki

This page puts into numbers the journey told in [invasion and metastasis](invasion-and-metastasis.md) and the differences in appearance introduced in [benign and malignant tumours](benign-and-malignant-tumours.md). The changes that raise the grade over time belong to *multistep carcinogenesis*.
