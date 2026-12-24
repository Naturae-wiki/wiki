---
id: pharmacology/central-nervous-system-drugs/antipsychotic-drug-classes
title: "Antipsychotic drugs"
summary: "How first- and second-generation antipsychotics block dopamine D2 and serotonin receptors, and how blockade in different brain pathways explains both their benefits and their motor and metabolic effects."
prerequisites: [neuroscience/neurons-and-synapses/synaptic-transmission, pharmacology/pharmacodynamics/agonists-and-antagonists]
tags: [pharmacology, nervous-system, antipsychotics, dopamine, serotonin, schizophrenia]
aliases: [farmaci antipsicotici, neurolettici, antipsicotici tipici e atipici]
references:
  - title: "Comparative efficacy and tolerability of 32 oral antipsychotics for the acute treatment of adults with multi-episode schizophrenia: a systematic review and network meta-analysis"
    author: "M. Huhn, A. Nikolakopoulou, J. Schneider-Thoma, M. Krause, M. Samara, N. Peter, T. Arndt, L. Bäckers, P. Rothe, A. Cipriani, J. Davis, G. Salanti, S. Leucht"
    url: "https://doi.org/10.1016/S0140-6736(19)31135-3"
    license: "CC-BY-4.0"
    note: "402 trials, 53 463 participants: effect sizes, antiparkinson medication, weight, prolactin, QTc, sedation, anticholinergic effects."
  - title: "Xanomeline-Trospium Validates Muscarinic Agonism as an Effective Non-Dopaminergic Treatment for Schizophrenia"
    author: "G. K. Mansour, A. W. Hajjar, A. H. Hajjar, A. Alissa, H. H. Sukkarieh"
    url: "https://doi.org/10.3390/ijms27135734"
    license: "CC-BY-4.0"
    note: "First approved antipsychotic that does not act on dopamine receptors; four dopamine pathways; extrapyramidal effects and prolactin from D2 block."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Turn down the main water valve of a house because one tap is dripping, and the shower and the garden hose suffer as well. Antipsychotic drugs are in a similar position. They reduce the action of dopamine at one type of receptor, but that receptor is used by several pathways of the brain, each for a different purpose.

**Antipsychotics** are drugs used to reduce hallucinations, delusions and disorganised thinking, as they occur in schizophrenia and some other conditions. Nearly all have in common an action at the dopamine **D2 receptor**, and this page is about them. Most are antagonists. A few, aripiprazole, brexpiprazole and cariprazine, are partial agonists, a distinction explained in [agonists and antagonists](../pharmacodynamics/agonists-and-antagonists.md). A recent exception is xanomeline, approved in the United States in 2024 in combination with trospium: it activates muscarinic receptors and does not block D2.

## One receptor in four pathways

Dopamine is made by small groups of cells that send their axons to different places. D2 receptors are coupled to a G protein that makes the receiving cell less excitable. What blockade does depends on which cell that is.

1. **Mesolimbic pathway**, from the ventral midbrain to limbic areas. In the current view its activity is raised during acute psychosis. Blockade here is thought to bring the wanted effect.
2. **Mesocortical pathway**, from the same region to the frontal cortex. Its role in the loss of drive and in cognitive difficulties is discussed, and what blockade does here is less certain.
3. **Nigrostriatal pathway**, from the substantia nigra to the striatum. It supports the control of movement. Blockade produces **extrapyramidal** effects: slowness, rigidity and tremor as in Parkinson's disease, abnormal postures (*dystonia*), and an inner restlessness (*akathisia*). *Tardive dyskinesia*, involuntary movements that appear after long use, belongs to the same group but probably arises differently.
4. **Tuberoinfundibular pathway**, from the hypothalamus to the pituitary. Dopamine there holds back the release of prolactin. Blockade lets prolactin rise, which can disturb menstruation and sexual function and cause milk secretion.

A tablet cannot choose between these pathways. The first is the aim; the third and fourth explain typical side effects.

![Left: four boxes list the dopamine pathways and what D2 blockade does in each. Mesolimbic: psychotic symptoms ease. Mesocortical: role less certain. Nigrostriatal: movement disorders. Tuberoinfundibular: prolactin rises. Right: share of D2 receptors occupied against drug concentration in units of Kd. The curve rises steeply and then flattens; the range from 65 to 80 percent is shaded. Red points mark odds ratios of movement side effects against zero occupancy: 1.22 at 60 percent, 1.73 at 80 percent, 2.96 at 90 percent.](../../../figures/pharmacology/central-nervous-system-drugs/dopamine-pathways-occupancy.svg)

## Two generations

Drugs such as haloperidol, chlorpromazine and pimozide are called **first-generation** antipsychotics. The **second generation** includes clozapine, olanzapine, risperidone, quetiapine and amisulpride. Many of the newer drugs also block the serotonin **5-HT2A receptor**, often more strongly than D2. It was long proposed that this extra action protects against movement disorders, because serotonin restrains the release of dopamine in the striatum.

The proposal does not explain everything. Amisulpride has little affinity for 5-HT2A, yet its risk of movement disorders seems comparable to that of risperidone, which blocks 5-HT2A. How much of D2 is occupied appears to matter more. Many antipsychotics also block other receptors, and each adds its own effect:

- muscarinic acetylcholine receptors: dry mouth, constipation, blurred vision;
- histamine H1 receptors: sedation, and probably part of the weight gain;
- α1 adrenoceptors: a fall in blood pressure on standing up.

## Worked example: the narrow window

The occupancy of a receptor at drug concentration $C$ is

$$
\theta = \frac{C}{C + K_d}, \qquad\text{so}\qquad \frac{C}{K_d} = \frac{\theta}{1-\theta}.
$$

Imaging studies suggest that for most antagonists the benefit in acute psychosis appears at about 65 % occupancy and grows little above about 80 %. The odds ratio of extrapyramidal effects, compared with no occupancy, was estimated in a meta-analysis (Siafis and colleagues, 2023) as 1.22 at 60 %, 1.73 at 80 % and 2.96 at 90 %.

**Step 1.** Convert occupancy to concentration: 65 % needs $0.65/0.35 = 1.86\,K_d$, 80 % needs $4\,K_d$, 90 % needs $9\,K_d$.

**Step 2.** The window from 65 to 80 % is a factor of $4/1.86 = 2.2$ in concentration. Differences between people in the breakdown of a drug can easily be as large as this.

**Step 3.** Turn odds ratios into risks. Suppose, for illustration, that 10 % of people have such symptoms without D2 blockade, which is odds of $1/9$. At 80 % occupancy the odds are $1.73/9 = 0.192$, a risk of 16 %. At 90 % they are $2.96/9 = 0.329$, a risk of 25 %.

**Check.** Going from 80 to 90 % needs 2.25 times the concentration for 10 more points of occupancy. As $C$ grows without limit, $\theta$ approaches 1 and nothing further can be gained at this receptor, while weaker binding elsewhere keeps increasing.

Two exceptions are instructive. **Clozapine** works at an occupancy below 70 %. **Aripiprazole** occupies more than 80 % and still causes few parkinsonian effects: as a partial agonist it leaves some signal at every receptor it holds.

## What trials show

One of the largest comparisons, published in 2019, combined 402 randomised trials with 53 463 adults who had acute symptoms of schizophrenia. The trials lasted 3 to 13 weeks. Compared with placebo, the standardised mean difference in overall symptoms ranged from −0.89 for clozapine to −0.03 for levomepromazine, with a median of −0.42; for 26 of 32 drugs the difference from placebo was statistically clear.

What does 0.42 mean? If both groups follow normal distributions of equal width, the average treated person does better than $\Phi(0.42) = 66\ \%$ of those on placebo, instead of 50 %. The benefit is real and moderate, and the two groups overlap widely.

Side effects differed between the drugs more than efficacy did.

| effect | where it was larger | where it was small |
|---|---|---|
| use of antiparkinson medication, risk ratio against placebo | pimozide, 6.14 | clozapine, 0.46 |
| weight, mean difference from placebo | zotepine, +3.2 kg; also olanzapine and sertindole | ziprasidone, −0.2 kg |
| prolactin | paliperidone, risperidone, amisulpride, haloperidol | partial agonists |
| QTc interval of the electrocardiogram | sertindole, +24 ms | several drugs near zero |

As a tendency, older drugs cause more movement disorders and higher prolactin, newer ones more weight gain and sedation. Risperidone, paliperidone and amisulpride raise prolactin although they are "new".

## Rare and serious effects

- **Neuroleptic malignant syndrome** is a rare emergency with fever, generalised rigidity, altered consciousness and unstable circulation. D2 blockade in the hypothalamus and basal ganglia is thought to underlie it.
- **Loss of neutrophils** can follow clozapine. A meta-analysis of 108 studies found severe neutropenia in 0.9 % of people treated, most often around the first month. This is why blood counts are monitored.
- **Disturbance of heart rhythm.** A longer QTc interval, in overdose or with some of the drugs at ordinary exposure, raises the risk of dangerous arrhythmias.

## Misconceptions and limits

- *"Psychosis is an excess of dopamine."* The drugs show that lowering dopamine signalling can help. They do not show that excess dopamine is the cause, and some people respond poorly although D2 is well occupied.
- *"The new drugs are better."* The generations overlap in efficacy and in adverse effects. The labels mark history more than pharmacology.
- *"They are just sedatives."* Sedation comes largely from other receptors, and drugs with little of it still reduce psychotic symptoms.
- *"Blockade at the synapse is the whole story."* Receptors are occupied within hours, while improvement continues over weeks. Later adaptations must take part.
- **Limits.** The trial figures concern adults in acute episodes over some weeks, and confidence in many comparisons was low. They say little about years of treatment, about children or about older people. Occupancy values come from imaging of small groups. This page explains mechanisms and is not guidance on treatment.

## Place in the wiki

The [synapse](../../neuroscience/neurons-and-synapses/synaptic-transmission.md) supplies the setting and [drug-receptor interactions](../pharmacodynamics/drug-receptor-interactions.md) the occupancy formula. *Basal ganglia* explains why a lack of dopamine signalling slows movement, and *Neurotransmitters and their receptors* describes the receptor families. *Antidepressant drug classes* treats drugs that raise transmitter levels instead of blocking receptors.
