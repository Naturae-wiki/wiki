---
id: neuroscience/neurological-disorders/alzheimers-disease
title: "Alzheimer's disease"
summary: "The mechanism of the most common dementia: amyloid plaques, tau tangles and the loss of synapses in memory circuits."
prerequisites: [neuroscience/neurological-disorders/neurodegeneration, neuroscience/higher-functions/memory-systems]
tags: [neuroscience, alzheimers-disease, dementia, amyloid-beta, tau, synapse-loss, microglia]
aliases: [malattia di Alzheimer, morbo di Alzheimer]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Molecular Mechanisms of Synaptotoxicity and Neuroinflammation in Alzheimer's Disease"
    author: "M. Marttinen, M. Takalo, T. Natunen, R. Wittrahm, S. Gabbouj, S. Kemppainen, V. Leinonen, H. Tanila, A. Haapasalo, M. Hiltunen"
    url: "https://doi.org/10.3389/fnins.2018.00963"
    license: "CC-BY-4.0"
    note: "Plaques and tangles, cutting of APP, amyloid hypothesis and protective variant, effects on glutamate receptors, tau at synapses, microglia, complement, TREM2."
---
**Dementia** is a loss of memory and thinking severe enough to disturb daily life. It is a state, not one disease, and it has many causes. **Alzheimer's disease** is the most common, behind roughly two thirds of cases. It usually begins after the age of 65, with trouble in holding on to recent events, and advances over years.

The idea of this page in one sentence: two proteins that are normally harmless collect in the wrong form, one *outside* neurons and one *inside*, and the connections between neurons fail long before most of the neurons are gone. The two deposits are well described. How each leads to the lost connections is still debated.

## Two proteins, two deposits

**Amyloid-β** (Aβ) is a short fragment of a larger membrane protein, the **amyloid precursor protein** (APP). Two enzymes cut it out in turn, first *β-secretase*, then *γ-secretase*. Small amounts are made in every healthy brain, and neurons release more when they are active. If the level stays high, molecules stick together: first in small, soluble **oligomers**, then in fibrils, which gather between the cells as **plaques**.

**Tau** is a protein of the axon, where it binds microtubules, the tracks of transport. In the disease it carries too many phosphate groups, leaves the microtubules, and clumps into **neurofibrillary tangles** inside neurons.

Both kinds of deposit are needed for the diagnosis in tissue. They do not spread alike.

| | Amyloid plaques | Tau tangles |
|---|---|---|
| Where | between cells | inside neurons |
| Typical beginning | widely in the neocortex | near and in the *entorhinal cortex*, the gateway to the hippocampus |
| Later | hippocampus, deep nuclei, brainstem, cerebellum | hippocampus, then the temporal and other neocortex |
| Match with symptoms | weak | closer |

The path of tau explains the first complaint. The entorhinal cortex and hippocampus are needed to form new memories of events, while older ones depend more and more on the neocortex (see [memory systems](../higher-functions/memory-systems.md)). So yesterday's visit is lost while a childhood home is still remembered. Tangles in these regions are also common in old people without dementia; what matters is how far they go.

![Left, drawing of a neuron. A star-shaped plaque of amyloid-beta lies outside the cells with small oligomers near the synapse; tangles of tau lie inside the cell body, and tau is also in the axon; the synapse is marked as lost first. Right, toy model: the steady level of amyloid-beta against age from 50 to 90 while clearance falls by one hundredth per year. With normal production the level passes the assumed threshold for deposits, 1.3, at age 73; with 1.5 times the production it is above the threshold throughout; with 0.6 times it stays below](../../../figures/neuroscience/neurological-disorders/alzheimers-disease.svg)

## How synapses fail

The severity of dementia follows the loss of synapses more closely than the number of plaques. Several mechanisms have been found, mostly in cultured cells and mice.

1. **Oligomers disturb the receptors for glutamate.** Neurons take AMPA and NMDA receptors in from the synapse, which weakens it. This resembles *long-term depression*, a normal process, driven too far.
2. **NMDA receptors outside the synapse are overstimulated.** Calcium enters in the wrong place, which favours the damage called excitotoxicity.
3. **Tau turns up in the wrong compartment.** In dendrites it helps an enzyme, Fyn, to reach the NMDA receptors, and so makes the synapse more sensitive to Aβ. This is one link between the two proteins.
4. **Microglia remove synapses.** During development these immune cells prune surplus connections that carry a tag from the *complement* system. In mouse models the same tags reappear on synapses and microglia engulf them.

Microglia are not simply harmful. They also surround plaques and take up Aβ. Rare variants of *TREM2*, a receptor on microglia, raise the risk of the disease. This is evidence from human genetics that immune cells take part in the cause and are not only responding to damage.

## The amyloid hypothesis

The leading account, the **amyloid cascade hypothesis**, says that an imbalance between making and clearing Aβ comes first, and that altered tau, inflammation and synapse loss follow. The strongest support is genetic.

- In rare families, about 5 % of cases or fewer, a mutation in *APP*, *PSEN1* or *PSEN2* causes the disease, usually before 65. The last two genes encode the cutting part of γ-secretase.
- People with *Down syndrome* have three copies of chromosome 21, which carries *APP*. Most have plaques and tangles by their forties.
- A rare variant of *APP* reduces the cutting by β-secretase, and its carriers have a *lower* risk.

Most people have no such mutation. Their risk reflects age and many genes of small effect, with one of larger effect: the ε4 form of *APOE*, a carrier of lipids. It raises the risk but does not decide the outcome.

## Worked example: a balance that tips

Suppose Aβ is made at a constant rate $P$ and removed in proportion to its amount $A$, with a rate constant $k$:

$$
\frac{\dd A}{\dd t} = P - kA .
$$

The amount settles where the two are equal, at $A^* = P/k$. *Units:* if $P$ is in micrograms per day and $k$ in $1/\text{day}$, $A^*$ is in micrograms. Settling takes a time of order $1/k$. We assume that this is short beside the years of ageing, so that the level simply follows $P/k$.

Let $p$ and $c$ be production and clearance relative to a healthy person of 50. Then $A^*/A_0 = p/c$. Now assume, for illustration, that

- clearance falls by $0.01$ per year after 50, so $c = 1 - 0.01\,(\text{age} - 50)$;
- deposits begin when the level passes $1.3$.

| Production $p$ | Meaning | Level at 50 | Level at 90 ($c = 0.6$) | Passes 1.3 |
|---|---|---|---|---|
| $1$ | usual | $1$ | $1.67$ | when $c = 0.77$, at about 73 |
| $1.5$ | three gene copies instead of two | $1.5$ | $2.5$ | already above at 50 |
| $0.6$ | reduced cutting | $0.6$ | $1.0$ | not before 100 |

**What it shows.** The same excess can come from too much production or too little clearance: $1.5/1$ equals $1/0.67$. This is how a rare early form and a common late form could share a mechanism.

**Checks.** With $c = 1$ for ever, a person with $p = 1$ stays at $1$ and never forms deposits. In the model age matters only through clearance. If $c \to 0$, the level grows without limit, as it must when nothing is removed.

**What it leaves out.** Once deposits exist they grow by *seeding*, as the page on [neurodegeneration](neurodegeneration.md) shows, and no longer follow $P/k$. Tau is absent. The numbers were chosen for clarity and predict nothing about a person.

## What trials of antibodies tell us

If Aβ drives the disease, removing it should help. Antibodies can indeed clear plaques. A [Cochrane review of 2026](https://doi.org/10.1002/14651858.CD016297) included 17 trials of seven such antibodies with $20\,342$ people with mild impairment or mild dementia. After 18 months the average effect on cognition was too small to matter in daily life by the authors' threshold. Swelling on brain scans was more frequent, by about 107 cases per 1000 people treated.

Critics reply that early antibodies that cleared little amyloid should not be pooled with later ones, and that 18 months may be too short. [The authors answer](https://doi.org/10.1002/14651858.ED000182) that some of the earlier antibodies did remove amyloid and that none of the seven passed the threshold when analysed alone; they agree that longer effects are unknown.

What follows for the mechanism is limited. Plaques may be an early trigger that no longer controls the disease once tau and inflammation are under way. Or they may be the wrong target, less harmful than oligomers. Or Aβ may be one contributor among several. The trials do not separate these possibilities.

## Common mistakes and limits

- **"Dementia and Alzheimer's disease are the same."** The first is a syndrome. Vascular disease and Lewy bodies are other causes, and mixtures are common in old age.
- **"Plaques mean dementia."** Perhaps a third of older people without impairment have deposits. Why they cope is an open question.
- **"It is a normal part of ageing."** Some synapses are lost with age in healthy people. In the disease the loss is larger and concentrated in particular regions.
- **"It is inherited."** A mutation that causes the disease by itself is rare. A relative with the common late form raises risk moderately.
- **"Aβ is a poison."** At low levels it is a normal product, and it may help to regulate synapses.
- **Models.** Mice made to produce much human Aβ form plaques but lose few neurons and usually form no tangles, unless human tau is added. They reproduce part of the disease, which may be one reason why success in mice has not carried over.

This page explains a mechanism. It does not help to judge a person's memory.

## Place in the wiki

[Neurodegeneration](neurodegeneration.md) gives the general scheme of misfolding, seeding and inflammation, and [memory systems](../higher-functions/memory-systems.md) the circuits struck first. *Parkinson's disease* is the parallel case with another protein and other neurons.
