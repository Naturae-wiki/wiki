---
id: pharmacology/drug-development-and-safety/drug-discovery-and-preclinical-testing
title: "Drug discovery and preclinical testing"
summary: "How candidate drugs are found through target identification, screening and medicinal chemistry, then tested in cells and animals for activity, pharmacokinetics and toxicity before any use in people."
prerequisites: [pharmacology/pharmacodynamics/drug-receptor-interactions, pharmacology/pharmacokinetics/drug-absorption-and-distribution]
tags: [pharmacology, drug-discovery, high-throughput-screening, medicinal-chemistry, preclinical-testing, toxicology]
aliases: [scoperta dei farmaci, sviluppo preclinico, sperimentazione preclinica]
references:
  - title: "Mechanisms of Action for Small Molecules Revealed by Structural Biology in Drug Discovery"
    author: "Q. Li, C. Kang"
    url: "https://doi.org/10.3390/ijms21155262"
    license: "CC-BY-4.0"
    note: "Order of the stages from target identification to candidate, target-based and phenotypic screening, use of protein structures."
  - title: "In silico Strategies to Support Fragment-to-Lead Optimization in Drug Discovery"
    author: "L. R. de Souza Neto, J. T. Moreira-Filho, B. J. Neves, R. L. B. R. Maidana, A. C. R. Guimarães, N. Furnham, C. H. Andrade, F. P. Silva"
    url: "https://doi.org/10.3389/fchem.2020.00093"
    license: "CC-BY-4.0"
    note: "High-throughput and fragment screening, rule of three, ligand efficiency, ADMET, hERG as an anti-target."
  - title: "Chagas Disease Drug Discovery in Latin America—A Mini Review of Antiparasitic Agents Explored Between 2010 and 2021"
    author: "R. G. de Oliveira, L. R. Cruz, M. C. Mollo, L. C. Dias, J. M. Kratz"
    url: "https://doi.org/10.3389/fchem.2021.771143"
    license: "CC-BY-4.0"
    note: "Properties balanced in lead optimisation, compounds that interfere with assays, finding the target of a phenotypic hit."
  - title: "Three-Dimensional in Vitro Cell Culture Models in Drug Discovery and Drug Repositioning"
    author: "S. A. Langhans"
    url: "https://doi.org/10.3389/fphar.2018.00006"
    license: "CC-BY-4.0"
    note: "Cell assays in two and three dimensions compared with animal models; reasons for failure in phases 2 and 3."
  - title: "In Vitro Immune Organs-on-Chip for Drug Development: A Review"
    author: "A. Shanti, J. Teo, C. Stefanini"
    url: "https://doi.org/10.3390/pharmaceutics10040278"
    license: "CC-BY-4.0"
    note: "Time, cost and attrition estimates; limits of cell cultures and animal models in predicting human immune responses."
  - title: "Preclinical development"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Preclinical_development"
    license: "CC-BY-SA-4.0"
    note: "Aims of preclinical studies, good laboratory practice, species used, no-observed-adverse-effect level, attrition estimate."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Finding a drug resembles finding a key for a lock that nobody has seen clearly, in a house where thousands of other locks must stay shut. The key must fit. It must also reach the door through a long corridor, survive the journey, open nothing else, and be possible to manufacture. Most keys fail on one of these points, and a good search is arranged so that they fail early, when failure is cheap.

**Drug discovery** is the search, from an idea to one chosen molecule, the **candidate**. **Preclinical testing** is the set of studies in cells and animals that must show, before any person takes the candidate, that it does something useful and that its dangers are known well enough to begin with care.

## From target to candidate

![Top: five stages in a row, target, screen, hit to lead, optimise and preclinical, with a dashed arrow back from the last to the screen for failures. Middle: a screen with invented numbers. The library has 100 true actives among 99 900 inactives, 0.1 percent; compounds flagged once are 80 actives and 500 inactives, 14 percent; compounds flagged twice are 64 actives and 2.5 inactives, 96 percent. Bottom: on a logarithmic axis of unbound concentration, 20 nanomoles per litre is needed for the effect and 600 is the highest without harm seen in animals, a 30-fold margin.](../../../figures/pharmacology/drug-development-and-safety/discovery-pipeline.svg)

1. **Target identification and validation.** A target is a molecule, usually a protein, whose activity is thought to matter in the disease. Validation asks for evidence of cause. If the gene is switched off in cells or animals, does the disease process change? Do people born with a faulty version have less of the disease, or more? A wrong target cannot be saved by a perfect molecule.
2. **Screening.** A test, the **assay**, turns the target's activity into a signal that a machine can read, such as light. In **high-throughput screening** a large library of compounds is tested by robots. A compound that gives a signal is a **hit**.
3. **Hit to lead.** Hits are repeated, checked with a second method and compared with their chemical relatives. The best series become **leads**.
4. **Lead optimisation.** Chemists change the molecule piece by piece and test each version. The table that links changes to effects is the **structure–activity relationship**.
5. **Preclinical studies** of one or a few candidates.

There are other ways in. **Fragment screening** begins with very small molecules, usually below $300\unit{Da}$, which bind weakly but efficiently for their size; they are then grown or joined. **Structure-based design** uses the three-dimensional shape of the target. **Phenotypic screening** turns the order round: it looks for compounds that change the behaviour of a whole cell and searches for the target afterwards. Natural products and known drugs tried for new uses are further sources. Computer models can rank compounds before they are made, but the prediction still has to be tested.

## Worked example: why most first hits are false

Take a library of $100\,000$ compounds, of which $100$ really act on the target. The assay flags $80\,\%$ of true actives and, by accident, $0.5\,\%$ of inactives. These numbers are invented, but the lesson does not depend on them. The assay flags

$$
0.80 \times 100 = 80 \ \text{actives}, \qquad 0.005 \times 99\,900 \approx 500 \ \text{inactives}.
$$

Only $80/580 \approx 14\,\%$ of the hits are real, although the assay is wrong about inactives once in $200$ times. The cause is that true actives are rare. It is the same arithmetic that governs the screening of healthy people for a rare disease; see [sensitivity and specificity](../../epidemiology-and-public-health/diagnostic-tests-and-screening/sensitivity-and-specificity.md).

Now repeat the assay on the $580$. If the errors are independent, $0.8 \times 80 = 64$ actives and $0.005 \times 500 = 2.5$ inactives remain, and the share of real ones rises to $64/66.5 \approx 96\,\%$. The price is $36$ actives lost along the way.

**When the check fails.** Independence is the weak point. Some compounds glow, clump together or react with many proteins, and give the same false signal *every* time. Repeating the assay does not remove them. A second assay with a different principle does, since a compound that glows cannot deceive a test that does not use light.

## Optimising many properties at once

Strong binding is only the first demand. By the law of mass action a target with dissociation constant $K_d$ is occupied to the share

$$
\theta = \frac{C}{C + K_d},
$$

where $C$ is the free concentration *at the target* (see [drug–receptor interactions](../pharmacodynamics/drug-receptor-interactions.md)). A molecule with $K_d = 1\unit{nmol/L}$ that reaches only $0.1\unit{nmol/L}$ occupies $9\,\%$. One that binds ten times more weakly, $K_d = 10\unit{nmol/L}$, but reaches $30\unit{nmol/L}$ occupies $75\,\%$. The weaker binder wins.

So a lead is improved on several fronts together:

- **potency** at the target;
- **selectivity** against related proteins;
- **ADME**: absorption, distribution, metabolism and excretion;
- **safety**, including the absence of effects on known danger points. One is the heart's potassium channel **hERG**: drugs that block it can cause dangerous arrhythmias.

These aims pull against each other. Adding fatty groups often strengthens binding and helps the molecule through membranes, but it lowers solubility and tends to increase metabolism and unwanted binding. As the page on [absorption and distribution](../pharmacokinetics/drug-absorption-and-distribution.md) shows, solubility and permeability must both suffice. Optimisation is therefore a search for a good compromise, seldom for the best value of anything.

## What preclinical studies ask

**Does it work in a living model?** Cells come first, being quick and cheap. Flat layers of cells on plastic lack the structure of a tissue, so three-dimensional cultures and chips lined with human cells are being developed. Animal models then add blood flow, immunity and behaviour.

**What does the body do to it?** Its concentration in blood is followed over time, and its metabolites are compared with those formed by human liver cells or enzymes. If an animal does not form an important human metabolite, it cannot warn of its effects.

**What harm can it do?** Usual parts are:

- *safety pharmacology*: heart, breathing and nervous system;
- *repeated administration*, normally in a rodent and a non-rodent species, with examination of all organs;
- *genotoxicity*: damage to DNA or chromosomes;
- where relevant, effects on reproduction and the risk of cancer.

The studies on which safety decisions rest generally follow **good laboratory practice**, a set of rules on how work is planned, recorded and checked. It makes data traceable. It does not make a poor question a good one.

Toxicology looks for harm on purpose, using exposures well above those intended. The result is a **no-observed-adverse-effect level** (NOAEL), the highest level tested at which no harmful effect was seen. What is best compared between species is not the amount given but the *exposure*, the unbound concentration in blood. If the effect needs $20\unit{nmol/L}$ and the NOAEL corresponds to $600\unit{nmol/L}$, the margin is $600/20 = 30$. Whether that is enough depends on the harm: a reversible effect that can be measured in blood is judged differently from sudden damage without warning. The first human studies then start far below the NOAEL, with a safety factor.

## How much gets through

Estimates of attrition differ, because they start counting at different points. One review gives about 1 approved drug in $10\,000$ new chemical entities; an encyclopaedia article gives 1 in $5000$ compounds that enter preclinical development. The review also speaks of up to twelve years and over 1.7 billion US dollars for each approved drug. Cost figures of this kind include the failures and depend strongly on the assumptions.

Preclinical success is not a promise. According to one review, lack of efficacy accounts for more than half of the failures in the later clinical phases, and safety for about a third. This points back to the first step: a molecule may do exactly what it was designed to do, while its target matters less in people than in the model.

## Common mistakes and limits

- **"It cured mice, so it will work in people."** The disease in the animal is often induced and only resembles the human one. Species also differ in immunity, metabolism and the target itself.
- **"Not toxic in animals means safe."** Rare harms do not appear in small groups. If a harm strikes 1 in 1000, a study of 40 animals will miss it 96 % of the time, even if the animals are as sensitive as people.
- **"NOAEL means no effect."** It means that none was *observed*, among the levels tested, with the methods and numbers used.
- **"The strongest binder is the best drug."** See the example above.
- **"The stages follow one another once."** In practice the work goes back and forth, and toxicity often sends chemists back to the leads.
- The page describes mainly small molecules. Antibodies, vaccines and cell therapies share the logic but need other tests, partly because an antibody may not recognise the animal's version of its target.

## Place in the wiki

This page joins [Drug–receptor interactions](../pharmacodynamics/drug-receptor-interactions.md) and [Drug absorption and distribution](../pharmacokinetics/drug-absorption-and-distribution.md) in one practical task. *Phases of clinical drug trials* continues the story in people. *Therapeutic index* treats the margin between effect and harm, and *Adverse drug reactions* the harms that appear in use.
