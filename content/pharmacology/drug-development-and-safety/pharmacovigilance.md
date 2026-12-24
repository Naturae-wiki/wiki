---
id: pharmacology/drug-development-and-safety/pharmacovigilance
title: "Pharmacovigilance"
summary: "The monitoring of medicines after approval through spontaneous reporting, health databases and observational studies, to detect rare or delayed adverse reactions that trials were too small or short to reveal."
prerequisites: [pharmacology/drug-development-and-safety/adverse-drug-reactions, pharmacology/drug-development-and-safety/drug-trial-phases]
tags: [pharmacology, pharmacovigilance, drug-safety, signal-detection, spontaneous-reporting, disproportionality]
aliases: [farmacovigilanza, segnalazione spontanea, sorveglianza post-marketing]
references:
  - title: "Can Electronic Health Records Databases Complement Spontaneous Reporting System Databases? A Historical-Reconstruction of the Association of Rofecoxib and Acute Myocardial Infarction"
    author: "V. K. Patadia, M. J. Schuemie, P. M. Coloma, R. Herings, J. van der Lei, M. Sturkenboom, G. Trifirò"
    url: "https://doi.org/10.3389/fphar.2018.00594"
    license: "CC-BY-4.0"
    note: "Rofecoxib signal in European health records from 2000, in spontaneous reports from late 2004; reports surged after withdrawal; confounding not corrected."
  - title: "Post-marketing withdrawal of 462 medicinal products because of adverse drug reactions: a systematic review of the world literature"
    author: "I. J. Onakpoya, C. J. Heneghan, J. K. Aronson"
    url: "https://doi.org/10.1186/s12916-016-0553-2"
    license: "CC-BY-4.0"
    note: "Case reports as evidence in 71 percent of withdrawals, median of 6 years from first report to first withdrawal, regulatory options."
  - title: "Sudden Sensorineural Hearing Loss after COVID-19 Vaccination: A Review of the Available Evidence through the Prism of Causality Assessment"
    author: "H. Thai-Van, H. Bagheri, M.-B. Valnet-Rabier"
    url: "https://doi.org/10.3390/vaccines12020181"
    license: "CC-BY-4.0"
    note: "Individual versus population causality; myocarditis after mRNA vaccines as a signal validated by reports, rates and case-control data."
  - title: "Pharmacovigilance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pharmacovigilance"
    license: "CC-BY-SA-4.0"
    note: "Four elements of a valid report, WHO programme run by the Uppsala Monitoring Centre since 1978, VigiBase."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A bridge is tested with loaded lorries before it opens. The engineers still inspect it afterwards, because years of traffic, frost and heavy trucks will find weaknesses that a test day cannot. A medicine is approved after a test of a few hundred or a few thousand people. Then the traffic begins: hundreds of thousands of users, older, with other diseases and other drugs, for years.

**Pharmacovigilance** is the inspection. It covers the detection, assessment, understanding and prevention of adverse effects and other problems of medicines. Its central difficulty is easy to state. Harm that happens *after* taking a drug is not always harm *caused by* it, and the data come mostly from everyday life, where nobody tossed a coin.

## What trials cannot see

The page on [trial phases](drug-trial-phases.md) derives two results that are needed here. A reaction with risk $r$ appears at least once among $n$ people with probability $1-(1-r)^n$, and after $n$ people without a case the risk may still be as high as about $3/n$.

A real example is a rotavirus vaccine made in India. Its trial before approval involved 6799 infants, too few to detect a small extra risk of intussusception, a folding of the bowel into itself that had been linked to other rotavirus vaccines. Even if every infant had received the vaccine and none had been affected, a risk of $3/6799$, about 1 in 2270, could not have been excluded. [Surveillance in 27 hospitals](https://doi.org/10.1056/NEJMoa2002276) was therefore set up after the introduction. It found no increase in risk. Vigilance can reassure as well as warn.

Trials miss more than rarity. They are short, so late effects escape. They often exclude pregnant women, frail people and those with several diseases. And they watch most closely for what is expected.

## Spontaneous reports

The basic instrument is simple: a doctor, pharmacist, nurse or patient who suspects a reaction reports it. A valid report needs four elements: an identifiable patient, an identifiable reporter, a suspected drug and an adverse event. National systems pass their reports on. The programme of the World Health Organization, run since 1978 by a centre in Uppsala, collects them from more than 150 countries in one database.

Its root is a disaster. In 1961 William McBride in Australia and Widukind Lenz in Germany independently linked thalidomide to severe malformations in newborn children. McBride's letter to a medical journal asked whether others had seen the same. Such questions now have a permanent address.

The strength of the method is its reach: all drugs, all users, from the first day. It has two weaknesses.

- **There is no denominator.** The reports do not say how many people took the drug.
- **Most reactions are not reported.** A [systematic review of 37 studies](https://doi.org/10.2165/00002018-200629050-00003) found a median under-reporting of 94 %, with half of the studies between 82 and 98 %. Twelve reports might then stand for $12/0.06 = 200$ cases, but also for 67 or for 600.

So a rate cannot be computed from reports alone.

## Finding a signal: compare shares, not rates

One can ask something else. *Among the reports about this drug, does the event take up a larger share than among reports about other drugs?*

| Reports | event Y | other events |
|---|---|---|
| drug X | $a$ | $b$ |
| other drugs | $c$ | $d$ |

$$
\text{PRR} = \frac{a/(a+b)}{c/(c+d)}, \qquad \text{ROR} = \frac{ad}{bc} .
$$

These are the **proportional reporting ratio** and the **reporting odds ratio**. This approach is called **disproportionality analysis**.

**Why the missing denominator cancels.** Let $n_X$ people take drug X, let $I_{XY}$ be their risk of event Y and $I_{XO}$ that of all other events together, and let a fraction $\rho_X$ of all events be reported. Then $a = \rho_X n_X I_{XY}$ and $b = \rho_X n_X I_{XO}$, so

$$
\frac{a}{b} = \frac{I_{XY}}{I_{XO}} .
$$

Neither the number of users nor the reporting fraction is left. The same holds for the other drugs, and the ROR becomes

$$
\text{ROR} = \frac{I_{XY}}{I_{0Y}} \times \frac{I_{0O}}{I_{XO}} ,
$$

where 0 stands for the other drugs. The first factor is the ratio of risks that we want. The second equals 1 only if drug X causes other events as often as the rest do. The derivation also needs event Y to be reported as readily as the others. These are strong conditions, and they explain the errors discussed below.

## Worked example

A database holds one million reports. Drug X appears in 1000 of them, 12 with event Y. Among the other 999 000 reports, 1200 mention Y. These numbers are invented. So $a = 12$, $b = 988$, $c = 1200$, $d = 997\,800$.

- **Expected.** If drug and event were unrelated, we would expect $1000 \times 1212/10^6 = 1.2$ reports. There are 12.
- **Ratios.** $\text{PRR} = 0.012/0.001201 = 10.0$ and $\text{ROR} = 12 \times 997\,800/(988 \times 1200) = 10.1$.
- **Chance.** For the logarithm of the ROR,

$$
\text{SE} = \sqrt{\tfrac1{12}+\tfrac1{988}+\tfrac1{1200}+\tfrac1{997\,800}} = 0.292,
$$

and the 95 % interval runs from $10.1\,e^{-1.96\times0.292} = 5.7$ to $10.1\,e^{1.96\times0.292} = 17.9$.

A common rule flags a pair when the lower limit exceeds 1 and there are at least three reports. This pair is flagged. Almost all of the uncertainty comes from the $1/12$: precision depends on the smallest number.

**Check.** If X behaved like the other drugs, $a/b = c/d$ and both ratios would be 1. And a caution: if 10 000 well-filled pairs without any causal link were tested, about 2.5 % of them, some 250, would exceed the limit by chance. A flag is a reason to look, not a finding.

## What distorts the ratio

![Top: 100 000 users with 10 extra cases in a year. For a rare event with 1 case expected, 11 observed lie far outside chance; for a common event with 500 expected, 510 lie well within two standard deviations. Middle: with a true ratio of 10, the proportional reporting ratio stays at 10 when nine of ten cases of every kind go unreported, rises to 29 when a news story triples the reports of this pair, and falls to 5 when the drug doubles all other reports. Bottom: the path from reports to signal, validation, study and action, with a dashed return to the reports.](../../../figures/pharmacology/drug-development-and-safety/signal-and-background.svg)

- **Attention.** A warning or a news story makes one pair more likely to be reported (*notoriety bias*).
- **Masking.** If a drug has one very frequent, well-known effect, its reports fill up with it and hide the others.
- **Indication.** Diabetes itself raises the risk of pancreatitis, so drugs for diabetes appear beside it in reports.
- **Common events.** Suppose 100 000 users have 10 extra cases in a year. If the event is so rare that 1 case is expected, 11 stand out. If 500 are expected, chance alone gives a standard deviation of $\sqrt{500} \approx 22$, and 510 look normal.

The last point has a famous case. Rofecoxib, an anti-inflammatory drug, was withdrawn in 2004 because it raised the risk of myocardial infarction. Heart attacks are common, and a painkiller is not the first suspect when one occurs. A [later meta-analysis](https://doi.org/10.1016/S0140-6736(04)17514-4) found that the trials available by the end of 2000 already gave a relative risk of 2.30 (95 % interval 1.22 to 4.33). A later reconstruction with European health records found a signal from 2000 on. In the international database of reports it appeared only in the last quarter of 2004, after the withdrawal, about four years later. The authors warn that their method did not correct for confounding. The same study shows the effect of attention: 93 % of the reported infarctions had happened before the withdrawal, but were reported after the warnings.

## From signal to decision

A **signal** is information that suggests a new causal link, or a new aspect of a known one, and is convincing enough to justify checking. The steps are:

1. **Validation.** Is it new? Are the cases well documented, with plausible timing and no better explanation?
2. **Study with a denominator.** Health records and insurance data give the number of users. Cohort and case-control studies compare risks. In a **self-controlled case series** only people who had the event are studied: was it more frequent in the weeks after exposure than at other times of the *same* person's life? Fixed traits such as sex or genes then cancel. The Indian surveillance used this method.
3. **Action.** A warning, a restriction, a further study or withdrawal, always weighed against the benefit.

Myocarditis after mRNA vaccines against COVID-19 went through these steps: individual reports in young people, a comparison of reporting rates, then confirmation in a case-control study.

Single reports still carry weight. In a review of 462 withdrawals, case reports were the best evidence in 71 %. Between the first report and the first withdrawal lay a median of 6 years, or 3 years for drugs launched after 1960.

## Misconceptions and limits

- *"A PRR of 10 means ten times the risk."* It means ten times the share of reports.
- *"The drug with more reports is more dangerous."* It may be used more, be newer, or be in the news.
- *"No signal means safe."* Absence may reflect silence.
- *"A report proves causation."* It records a suspicion, and is asked for on those terms.
- **Limits.** Health records were not made for research. Doses taken, smoking and the reason for treatment are often missing, so *confounding* remains even in very large data. Size removes chance, not bias.

## Place in the wiki

The page completes the story of [Phases of clinical drug trials](drug-trial-phases.md) and [Adverse drug reactions](adverse-drug-reactions.md). The odds ratio, *case-control studies*, *confounding* and *Bradford Hill criteria* are treated in epidemiology, and *Public health surveillance* applies the same watchfulness to diseases.
