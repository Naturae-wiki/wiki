---
id: pharmacology/drug-development-and-safety/adverse-drug-reactions
title: "Adverse drug reactions"
summary: "Harmful unintended effects of drugs, classed as predictable reactions that follow from a drug's known pharmacology and unpredictable ones such as allergic and idiosyncratic reactions."
prerequisites: [pharmacology/pharmacodynamics/therapeutic-index, immunology/immune-disorders/hypersensitivity]
tags: [pharmacology, adverse-drug-reactions, drug-safety, idiosyncratic-reactions, drug-hypersensitivity, causality-assessment]
aliases: [reazioni avverse ai farmaci, effetti indesiderati dei farmaci, reazioni idiosincrasiche]
references:
  - title: "Adverse drug reaction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Adverse_drug_reaction"
    license: "CC-BY-SA-4.0"
    note: "Event versus reaction, types A to F, share of type A, seriousness versus severity, dose-time-susceptibility scheme, causality by stopping and restarting, enzyme variants."
  - title: "Idiosyncratic Drug-Induced Liver Injury: Mechanistic and Clinical Challenges"
    author: "A. Jee, S. C. Sernoskie, J. Uetrecht"
    url: "https://doi.org/10.3390/ijms22062954"
    license: "CC-BY-4.0"
    note: "Delay of onset, dose dependence, halothane, flucloxacillin and abacavir with HLA-B*57:01, reactive metabolites, isoniazid."
  - title: "Post-marketing withdrawal of 462 medicinal products because of adverse drug reactions: a systematic review of the world literature"
    author: "I. J. Onakpoya, C. J. Heneghan, J. K. Aronson"
    url: "https://doi.org/10.1186/s12916-016-0553-2"
    license: "CC-BY-4.0"
    note: "Liver toxicity (18 percent) and immune-related reactions (17 percent) as leading reasons for withdrawal."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Every drug is a stranger to the body. It was chosen because it does one useful thing, but it travels through the blood to nearly every organ, meets many proteins on the way and is taken apart by enzymes that were not made for it. Some of what it does on this journey is unwelcome.

It helps to ask one question first. *Could the harm have been predicted from what the drug does, or does it depend on something hidden in the person?* The answer decides who is at risk, whether a smaller amount would help, and whether trials are likely to reveal the problem before approval.

## Words that must be kept apart

- An **adverse event** is anything harmful that happens during treatment, whatever the cause. A person who breaks a leg in a trial has had an adverse event.
- An **adverse drug reaction** is an unintended harmful event for which a causal role of the drug is shown or reasonably suspected. Overdose is usually counted separately.
- **Severity** is the intensity: a headache can be severe. **Seriousness** is defined by the outcome: death, danger to life, admission to hospital, lasting disability or a birth defect. A severe headache need not be serious, while an event of moderate intensity is serious if it leads to hospital.

## Type A: too much of what the drug does

Type A reactions, for *augmented*, follow from the known pharmacology and grow with concentration. There are two sources.

1. **The intended action goes too far.** Warfarin prevents clots by reducing clotting factors, and the same action causes bleeding.
2. **The drug acts elsewhere.** The target may exist in other tissues, or the drug may bind other targets as well. Aspirin and related drugs block the cyclooxygenase enzymes, which take part in inflammation and also help to protect the stomach.

Type A reactions are common. They made up 86 % of the 218 admissions with a reaction in one month in an [English teaching hospital](https://doi.org/10.1136/bmjopen-2021-055551), and about 80 % is a figure often quoted. In the same hospital, reactions caused or contributed to 16.5 % of 1187 medical admissions. Earlier reviews give lower values, from 3.6 to 15.6 %, partly because patients, medicines and methods differ.

**Why small changes matter.** The [quantal curves](../pharmacodynamics/therapeutic-index.md) of the therapeutic index apply directly. Suppose harm at concentration $C$ affects the share

$$
P(C) = \Phi\!\left(\frac{\ln (C/C_{50})}{\sigma}\right)
$$

of people, where $\Phi$ is the standard normal distribution function, $C_{50} = 100$ in arbitrary units is the concentration that harms half of them, and $\sigma = 0.5$ is the spread. At $C = 40$, $P = \Phi(-1.83) = 3.3\,\%$. Now kidney disease or a second drug halves the clearance. The steady concentration doubles to 80 and $P = \Phi(-0.45) = 33\,\%$, about ten times as much. The dose is unchanged; the person is not. This helps to explain why old age, many medicines and impaired liver or kidneys go together with a higher risk. In the English study 39 % of the reactions were judged avoidable or possibly avoidable.

## Type B: something about the person

Type B reactions, called *bizarre* or **idiosyncratic**, cannot be foreseen from the drug's main action. They are rarer, but often serious. Among 462 products withdrawn from the market because of adverse reactions, liver toxicity was the most frequent reason (18 %), closely followed by immune-related reactions (17 %), although not every such case was of type B. There are several mechanisms.

**Immune reactions.** The four types of [hypersensitivity](../../immunology/immune-disorders/hypersensitivity.md) can all be caused by drugs. Most drug molecules are too small to be recognised by lymphocytes alone. They become visible in at least two ways.

- *Hapten.* The drug, or a reactive product made from it, attaches to a body protein, and the modified protein looks foreign. The anaesthetic halothane is converted in the liver to a product that attaches to proteins there. People with halothane liver injury had antibodies against such proteins, and more than 80 % of cases followed more than one exposure, as expected if a first contact sensitises.
- *Changed self.* Abacavir, a drug against HIV, sits in the peptide groove of one particular MHC molecule, HLA-B\*57:01. Other peptides of the body then fit into the groove, and T cells take them for foreign.

**Unusual enzymes.** Some people inherit an enzyme variant that hardly breaks a drug down. The muscle relaxant suxamethonium is normally broken down in the blood by butyrylcholinesterase, and lasts longer in people with a poorly active variant of this enzyme. The effect is ordinary pharmacology in an unusual person, so the border with type A is not sharp.

**Unknown.** For many idiosyncratic reactions the mechanism is only partly understood.

**Is type B really independent of dose?** Not strictly. Let only a fraction $s$ of people be susceptible. The risk in the population is $s\,P(C)$. If susceptible people react at concentrations far below those in use, $P(C) \approx 1$ throughout the usual range and the risk is flat at $s$. The curve has a slope, but in a region nobody looks at. In agreement with this, idiosyncratic reactions are uncommon with drugs given in very small daily amounts.

![Top left: an invented type A curve, in which the share of people harmed rises steeply with concentration and reaches one third at the upper end of the usual range. Top right: an invented type B curve, which is flat at 2.7 percent in the usual range because only that share of people is susceptible. Bottom: of 1000 people like those in the PREDICT-1 trial, 944 do not carry HLA-B*57:01 and have no confirmed reaction to abacavir; of the 56 carriers, 27 react and 29 do not.](../../../figures/pharmacology/drug-development-and-safety/predictable-and-susceptible.svg)

## Worked example: one gene, two drugs

The PREDICT-1 trial (Mallal and colleagues, 2008) enrolled 1956 people with HIV, most of them white. HLA-B\*57:01 was present in 5.6 %. Hypersensitivity to abacavir, confirmed by a skin patch test, occurred in 47.9 % of carriers who received the drug and in no non-carrier. The expected frequency without testing is

$$
0.056 \times 0.479 = 0.027,
$$

the 2.7 % that was in fact observed in the arm without testing. In the arm where carriers did not receive the drug, no confirmed reaction occurred. (Reactions diagnosed from symptoms alone were more frequent, 7.8 % without testing and 3.4 % with it, because other illnesses can look alike.) In round numbers, one confirmed reaction is avoided for every $1/0.027 = 37$ people tested, and about two carriers go without the drug for each reaction avoided.

The antibiotic flucloxacillin can injure the liver, and the *same* gene variant is strongly associated with it, with an odds ratio of about 81. Yet fewer than 1 in 500 carriers develop serious injury. Avoiding one case would mean refusing the drug to more than 500 carriers, and testing more than $500/0.056 \approx 8900$ people in the same population. A strong association is not the same as a useful test. What counts is the *absolute* risk among carriers.

**Check.** If all carriers reacted, the observed frequency would equal the carrier frequency, 5.6 %. It is about half of that, so the gene is necessary for a confirmed reaction in these data but not sufficient. The carrier frequency differs between populations, and the numbers change with it.

## Time, and other letters

Two letters do not cover everything. Later schemes add **C** for reactions to long use, **D** for delayed ones, **E** for effects at the end of treatment and **F** for failure of the treatment. An alternative describes every reaction by three properties: **dose**, **time** and **susceptibility**.

Thalidomide shows why time and susceptibility matter. It was taken by adults as a sedative and against nausea in pregnancy, and it caused severe malformations in more than 10 000 children. This harm fell on a different person from the one who took the drug, at one stage of life, and was visible only at birth.

Onset is a clue to mechanism, as for hypersensitivity in general. Type I allergy usually takes minutes. Idiosyncratic liver injury typically appears after one to three months, and occasionally after more than a year.

## Was it the drug?

In one person the question can seldom be settled with certainty. Four observations are weighed.

1. **Timing.** Did the event follow the drug, after a plausible delay?
2. **Stopping** (*dechallenge*). Did it improve afterwards?
3. **Restarting** (*rechallenge*). Did it return? This is strong evidence, but often too dangerous to seek on purpose.
4. **Alternatives.** Could the disease, an infection or another drug explain it?

Scores such as the Naranjo scale make the judgement more uniform, not infallible. In the English study specialists called 21 % of the reactions definite, 36 % probable and 43 % possible.

## Misconceptions and limits

- *"Type A is mild and type B is dangerous."* Bleeding inside the skull under an anticoagulant is type A.
- *"Every reaction is an allergy."* Most are not immunological.
- *"Unpredictable means without a cause."* The abacavir reaction looked random until the gene was known. Afterwards most people could be told that their risk was low.
- *"No reaction the first time means no reaction later."* Sensitisation is silent, and some reactions need long exposure.
- **Limits.** A reaction often has more than one label, and hospital figures reflect how often a drug is used as well as how risky it is. They do not count the benefits.

## Place in the wiki

This page joins [Therapeutic index and therapeutic window](../pharmacodynamics/therapeutic-index.md), which treats harm that grows with dose, and [Hypersensitivity](../../immunology/immune-disorders/hypersensitivity.md). *Pharmacogenomics* and *Drug interactions* examine two reasons for differences between people. *Pharmacovigilance* explains how reactions too rare for trials are discovered.
