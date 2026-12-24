---
id: epidemiology-and-public-health/diagnostic-tests-and-screening/screening-programmes
title: "Screening programmes"
summary: "Testing apparently healthy populations to find disease early, and the Wilson-Jungner criteria for when screening is worthwhile."
prerequisites: [epidemiology-and-public-health/diagnostic-tests-and-screening/predictive-values]
tags: [epidemiology, public-health, screening, wilson-jungner, secondary-prevention, early-detection, programme-evaluation]
aliases: [programmi di screening, screening di popolazione, criteri di Wilson e Jungner]
references:
  - title: "Screening (medicine)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Screening_(medicine)"
    license: "CC-BY-SA-4.0"
    note: "Definition, types of screening, the ten Wilson and Jungner principles (1968) and the 2008 additions, harms, neuroblastoma screening in Japan, value of randomised trials."
  - title: "Effectiveness of Colorectal Cancer (CRC) Screening on All-Cause and CRC-Specific Mortality Reduction: A Systematic Review and Meta-Analysis"
    author: "S. Zheng, J. J. A. Schrijvers, M. J. W. Greuter, G. Kats-Ugurlu, W. Lu, G. H. de Bock"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10093633/"
    license: "CC-BY-4.0"
    note: "Cancers 2023: pooled trial results for bowel cancer and all-cause mortality, compliance-adjusted results; Tables 1 and 2, deaths, person-years and adherence of the UK sigmoidoscopy trial."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A person with chest pain goes to a doctor and asks for an answer. In screening the direction is reversed: the health service goes to people who feel well and offers them a test they did not ask for. Most of them do not have the disease and cannot benefit from finding it. The few who do have it may gain a great deal, but only if early treatment is better than late. **Screening** is therefore a bargain struck across a population: a small burden for many in exchange for a large benefit to a few. A screening *programme* is everything needed to make the bargain a good one.

## What screening is

**Screening** is the use of a test in people without symptoms of a disease, to separate those who probably have it, or are at high risk of it, from those who probably do not. It does not make a diagnosis. A positive screen leads to a second, diagnostic step.

It may be **universal**, offered to everyone in a group defined for example by age, or **targeted** at people with a known risk factor, such as a family history. An **organised** programme keeps a list of those eligible, invites them, repeats the test at intervals and checks its own results. In **opportunistic** screening a test is offered when someone happens to visit a doctor.

For screening to be possible, the disease must pass through a **detectable preclinical phase**: a time when the test can find it but the person has noticed nothing. Its length is called the **sojourn time**. For screening to be *useful*, treatment in this phase must also give a better outcome than treatment after symptoms appear. The first condition is a fact about the test and the disease. The second must be proved.

## The chain and its weakest link

The invented programme in the figure invites 100 000 people. The prevalence of detectable disease is $p = 0.4\,\%$, the uptake (the share who come) is $u = 0.60$, and the test has $\text{Se} = 0.75$ and $\text{Sp} = 0.95$. For simplicity those who come and those who stay away have the same prevalence.

- $60\,000$ are tested, of whom $240$ have the disease and $59\,760$ do not.
- The test finds $0.75 \times 240 = 180$ and misses 60.
- It wrongly flags $0.05 \times 59\,760 = 2988$.
- The [positive predictive value](predictive-values.md) is $180/(180 + 2988) = 0.057$. About one positive in 18 is a true one.

![Flow of an invented screening round. Of 100 000 people invited, 60 000 are tested and 40 000 do not come. Of those tested 3168 are positive, 180 of them with the disease and 2988 false positives, a predictive value of 5.7 percent; 56 832 are negative, 60 of them falsely reassured. Below, a bar for the 400 people in the population who have the disease: 180 found, 45 percent; 60 missed by the test, 15 percent; 160 never tested, 40 percent.](../../../figures/epidemiology-and-public-health/diagnostic-tests-and-screening/screening-cascade.svg)

Seen from the population, 400 of those invited have the disease and 180 are found. The share is

$$
\frac{N u\,p\,\text{Se}}{N p} = u \times \text{Se} = 0.60 \times 0.75 = 0.45 .
$$

Further links multiply in the same way. If only 90 % of those with a positive test attend the diagnostic step, the share falls to $0.45 \times 0.90 = 0.41$. A better test helps little if few people come. **Checks:** the product is 1 only if every link is perfect, and it is 0 if any one of them is.

**Later rounds find less.** The first round meets all the disease that has accumulated. While the disease is rare, the detectable prevalence is the rate $I$ at which it enters the detectable phase multiplied by the mean sojourn time $S$, by the rule [prevalence = incidence × duration](../disease-frequency/incidence-and-prevalence.md). With $I = 1$ per 1000 per year and $S = 4$ years, $p = 0.004$, as in the example. If a perfect test had cleared the population, a second round two years later would meet at most what had entered since, $0.001 \times 2 = 0.002$. Halving the prevalence roughly halves the predictive value, to 2.9 % with the same test, while the number of false positives stays almost the same. More frequent screening finds fewer cases that would otherwise have been missed, for each additional test.

## When is it worthwhile?

In 1968 J. M. G. Wilson and G. Jungner set out ten principles in a report for the World Health Organization. In our words, grouped by subject:

**The disease**
1. It is an important health problem.
2. It has a recognisable latent or early stage.
3. Its natural course, from latent to declared disease, is adequately understood.

**The test**

4. A suitable test exists.
5. The test is acceptable to the population.

**Treatment and services**

6. There is an accepted treatment for people found to have the disease.
7. Facilities for diagnosis and treatment are available.
8. There is an agreed policy on whom to treat.

**The programme**

9. The cost of finding cases, including diagnosis and treatment, is in reasonable proportion to medical spending as a whole.
10. Finding cases is a continuing process, not a single campaign.

Later lists add what experience taught: defined objectives and a target population, scientific evidence that the programme works, quality control, informed choice, equal access, evaluation planned from the start, and the explicit demand that overall benefit exceed harm.

The principles are questions, not a score. A disease may be grave, and the test excellent, and screening still pointless because finding it early changes nothing.

## Does it work? Evidence from trials

Screening is judged by whether it reduces death or serious illness *in the whole group invited*, compared with a similar group not invited. Counting cases found, or how long they survive after diagnosis, will not do. Both can improve even when nobody lives longer, for reasons explained under *lead-time, length and overdiagnosis bias*. *Randomised controlled trials* avoid the problem.

Bowel cancer shows how the evidence is read. In a British trial, 57 098 people were invited to a single examination of the lower bowel (flexible sigmoidoscopy) and 112 936 were not. After a median of 17 years:

| | deaths from bowel cancer | person-years | rate per 100 000 per year |
|---|---|---|---|
| invited | 353 | 902 198 | 39.1 |
| not invited | 996 | 1 780 738 | 55.9 |

The *rate ratio* is $39.1/55.9 = 0.70$. In absolute terms the difference is 16.8 per 100 000 person-years. Counted per person, $353/57\,098 = 0.62\,\%$ of those invited died of bowel cancer during the follow-up, and $996/112\,936 = 0.88\,\%$ of the others. The difference is 264 deaths per 100 000 invited, or one for every 380 or so. The relative and the absolute figures describe the same result.

**Invited is not screened.** Only 71 % of those invited were examined. If screening multiplies the death rate of those who attend by $r$, does nothing for the others, and the two kinds of people would otherwise have had equal rates, then

$$
\text{RR} = u\,r + (1 - u) \quad\Longrightarrow\quad r = 1 - \frac{1 - \text{RR}}{u} = 1 - \frac{0.30}{0.71} = 0.58 .
$$

A systematic review that pooled five such trials found rate ratios of 0.76 (95 % interval 0.68 to 0.84) for those invited and, from the two trials that reported it, 0.59 after allowing for attendance. For an older stool test (guaiac faecal occult blood) the pooled ratio among those invited was 0.88 (0.80 to 0.96). Neither showed a fall in deaths from *all* causes in the groups invited: the ratios were 1.02 and 1.00. Bowel cancer causes only a small share of all deaths, so an effect of this size would be lost among the others.

## Harms

Benefits go to a few, harms can reach anyone tested.

- **False positives** bring anxiety and further tests, some with complications. Over repeated rounds they accumulate: with $\text{Sp} = 0.95$ and independent errors, the chance of at least one in ten rounds is $1 - 0.95^{10} = 40\,\%$.
- **False negatives** may reassure someone who then ignores symptoms.
- **Overdiagnosis** is the detection of disease that would never have caused trouble. These people are treated and cannot benefit. In Japan, screening of infants for neuroblastoma, a childhood tumour, was stopped after a committee concluded in 2003 that it caused overdiagnosis and that evidence of fewer deaths was lacking.

## Misconceptions

**"Early detection is always better."** It is better only if early treatment changes the outcome. Otherwise it lengthens the time spent as a patient.

**"A negative result means I am clear."** In the example, 60 of the 240 people with the disease who came were told that nothing was found. New disease can also arise between rounds.

**"More people should be tested, more often, for more things."** Each extension moves towards lower prevalence, where predictive value falls and harms weigh more.

**"Those who attend do better, so screening works."** People who accept an invitation tend to be healthier than those who do not. That is why trials compare groups by invitation.

**Limits of the arithmetic.** The equality of attenders and non-attenders assumed above is rarely true, sensitivity is lower for the earliest stages, and a trial result applies to the test, ages and treatment of its time.

## Place in the wiki

Screening puts [sensitivity and specificity](sensitivity-and-specificity.md) and [predictive values](predictive-values.md) to work in a population. It is the main form of secondary prevention among the *levels of prevention*. The next page, on *lead-time, length and overdiagnosis bias*, shows how a useless programme can look successful.
