---
id: neuroscience/neurological-disorders/parkinsons-disease
title: "Parkinson's disease"
summary: "The loss of dopamine neurons in the substantia nigra and how it disturbs basal ganglia circuits to produce slowness, rigidity and tremor."
prerequisites: [neuroscience/neurological-disorders/neurodegeneration, neuroscience/motor-systems/basal-ganglia]
tags: [neuroscience, parkinsons-disease, dopamine, substantia-nigra, alpha-synuclein, basal-ganglia, movement-disorders]
aliases: [malattia di Parkinson, morbo di Parkinson]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Alterations in neuronal activity in basal ganglia-thalamocortical circuits in the parkinsonian state"
    author: "A. Galvan, A. Devergnas, T. Wichmann"
    url: "https://doi.org/10.3389/fnana.2015.00005"
    license: "CC-BY-4.0"
    note: "Signs of parkinsonism, regions that degenerate, MPTP, changes of firing rate and pattern in each nucleus, beta oscillations, dendritic spines, optogenetics in mice."
  - title: "Neuroprotective and Therapeutic Strategies against Parkinson's Disease: Recent Perspectives"
    author: "S. Sarkar, J. Raymick, S. Imam"
    url: "https://doi.org/10.3390/ijms17060904"
    license: "CC-BY-4.0"
    note: "Lewy bodies, mitochondrial complex I, oxidative stress, genes, microglia, possible start at the axon terminals."
  - title: "Parkinson's disease"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Parkinson%27s_disease"
    license: "CC-BY-SA-4.0"
    note: "Share of neurons lost at onset, tremor, non-motor symptoms, Braak stages and their exceptions, genes, frequency, levodopa and why it is given with an inhibitor."
---
In the middle of the brainstem lies a dark band of tissue, the **substantia nigra**, coloured by a pigment in its neurons. In people with **Parkinson's disease** the band is pale, because many of those neurons have died. They supplied **dopamine** to the *striatum*, the input station of the basal ganglia. Without enough of it, movements become slow, small and hard to start.

The muscles are not weak and the paths that command them are intact. What has changed is the ease with which a movement is *released*. The disease affects about 1 % of people over 65, and the share rises with age.

## The signs

Doctors use the word **parkinsonism** for a group of signs that can have several causes.

- **Bradykinesia**: movements are slow and become smaller as they are repeated. Handwriting shrinks, a face shows less expression.
- **Rigidity**: a relaxed limb resists being moved by someone else, at any speed.
- **Rest tremor**: a shaking of about $4$ to $6\unit{Hz}$, strongest when the limb is at rest. A quarter or somewhat more of the people with the disease do not have it.
- **Unsteady posture and gait**, usually later.

For the diagnosis of parkinsonism, bradykinesia together with rigidity or rest tremor is needed. The signs often begin on one side of the body.

Many people also have symptoms outside movement: constipation, a poor sense of smell, acting out dreams, low mood, a fall in blood pressure on standing and, in some, dementia. The first three can come years before the slowness. These symptoms remind us that dopamine is not the whole story.

## What happens in the cells

The surviving neurons often contain **Lewy bodies**, round inclusions rich in the protein **α-synuclein**, which normally sits at synaptic terminals. The general mechanisms are those of [neurodegeneration](neurodegeneration.md). Four findings point to this disease in particular.

1. **α-Synuclein can be the cause.** Extra copies or mutations of its gene, *SNCA*, produce inherited forms.
2. **Mitochondria matter.** *Complex I* of the respiratory chain works poorly in the substantia nigra of patients. In the 1980s some drug users developed parkinsonism after injecting a contaminant, **MPTP**, whose product blocks this complex. Loss of *PINK1* or *PRKN*, genes that help to clear damaged mitochondria, causes forms with early onset.
3. **The terminals may fail first**, before the cell bodies.
4. **Microglia** in the region are activated, which may add to the damage.

Some 5 to 10 % of cases run in families, and variants of single genes explain part of these. In most people no one cause is found, and age is the main risk factor.

Other regions degenerate too, among them the *locus coeruleus* and *raphe* nuclei of the brainstem. A well-known proposal, by Heiko Braak, says that the deposits climb in stages: from the olfactory bulb and lower brainstem, to the substantia nigra, to the cortex. It would explain why smell and digestion can suffer first, but in the series [collected in one review](https://doi.org/10.3389/fneur.2017.00037) only 51 to 83 % of people with the disease follow the scheme.

## From missing dopamine to a circuit with the brakes on

In the [basal ganglia](../motor-systems/basal-ganglia.md), dopamine favours the *direct* pathway, which releases movement, and restrains the *indirect* pathway, which holds it back. Take dopamine away and follow the signs.

1. Striatal cells of the indirect pathway become more active, and they inhibit the external pallidum (GPe) more.
2. GPe, now less active, inhibits the subthalamic nucleus (STN) less.
3. STN, more active, excites the output nuclei (GPi and SNr) more.
4. Meanwhile the direct pathway inhibits the output nuclei less.
5. Both routes leave the output nuclei too active. They inhibit the thalamus and the brainstem centres for movement.

Recordings in animals treated with MPTP agree with most of these steps. The **motor** part of the striatum loses most dopamine, which fits the early effect on movement.

![Left, circuit after loss of dopamine: the indirect pathway from the striatum inhibits the external pallidum more strongly; the external pallidum is less active, the subthalamic nucleus and the output nuclei are more active, the direct pathway is weaker, and the thalamus and brainstem are held back. Right, toy model of dopamine level against the share of terminals lost: without compensation it falls in a straight line; with compensation it stays high at first, crosses the limit for a weak action at 67 percent lost and that for a strong action at 90 percent](../../../figures/neuroscience/neurological-disorders/parkinsons-disease.svg)

The **pattern** of firing changes as well. Neurons in STN and GPi fire in bursts and in step, often at $13$ to $30\unit{Hz}$, the *beta* range. In patients these oscillations shrink with dopaminergic drugs and with electrical stimulation of the STN. Tremor is explained less well than slowness: it does not follow simply from outputs that are too active, and it probably involves other circuits.

## Worked example: why the disease is silent for so long

By the time movement is affected, an estimated 50 to 80 % of the dopamine neurons of the substantia nigra have been lost. Another review puts the loss at more than half of these neurons and 70 to 80 % of their terminals in the striatum. Why so late?

Let $s$ be the share of dopamine terminals still working. Each terminal does two jobs. It *releases* dopamine, and it *takes it back up*. If terminals disappear, both fall together. Balance release $rs$ against uptake $us$ plus a small loss by other routes, $\ell$, each in proportion to the level $D$:

$$
rs = (us + \ell)\,D \quad\Rightarrow\quad D = \frac{rs}{us+\ell} .
$$

Divide by the healthy value, at $s = 1$, and write $\kappa = \ell/u$, a pure number:

$$
d = \frac{D}{D_\text{healthy}} = \frac{s\,(1+\kappa)}{s+\kappa} .
$$

Take $\kappa = 0.2$, an assumed value. The toy model on the basal ganglia page let a *weakly* driven action through only if $d > 0.75$, and a *strongly* driven one only if $d > 0.4$.

| Terminals lost | $s$ | $d$ | What the model releases |
|---|---|---|---|
| 0 % | $1$ | $1$ | both actions |
| 50 % | $0.5$ | $0.6/0.7 = 0.86$ | both |
| 67 % | $0.33$ | $0.75$ | the weak action is at its limit |
| 80 % | $0.2$ | $0.24/0.4 = 0.60$ | the strong action only |
| 90 % | $0.1$ | $0.12/0.3 = 0.40$ | the strong action is at its limit |

In the model, two thirds of the terminals can go before any action is lost. Then the weak action fails, much as small, half-automatic movements such as arm swing fade early, while a strong cue can still release a step.

**Checks.** If all dopamine escaped by the other routes ($\kappa \to \infty$), $d = s$: there is no buffer, and the weak action fails after a loss of only 25 %. If there were no other route ($\kappa = 0$), $d = 1$ until the last terminal dies. With $s = 0$ and $\kappa > 0$, $d = 0$.

The model is a caricature. Real compensation also includes higher output per cell and more sensitive receptors, and the limits are invented. In this model a healthy selection between the two actions is not described, since at $d = 1$ both pass.

## Replacing dopamine

Dopamine itself does not cross from blood into brain in useful amounts. Its precursor **levodopa** does, and is converted there. It is given with a second substance that blocks conversion in the rest of the body. A [systematic review by an international society](https://doi.org/10.1002/mds.27372), covering studies up to 2016, found levodopa and several other drugs useful for the motor signs. It also found stimulation of the STN or GPi, through implanted electrodes, useful for motor complications. The same review found *no* treatment shown to be useful for preventing or delaying the progress of the disease.

After years of treatment many people have **fluctuations**, in which the effect wears off between doses, and **dyskinesia**, involuntary movements. A likely reason is that few terminals remain to store dopamine, so its level follows the supply of the drug. In the toy model a level that is too high releases unwanted actions as well.

## Common mistakes and limits

- **"Everyone with the disease trembles."** Slowness is the defining sign.
- **"A trembling hand means Parkinson's disease."** *Essential tremor* is stronger during action. Drugs that block dopamine receptors and other degenerative diseases also cause parkinsonism.
- **"It is a disease of dopamine only."** Several transmitters and many regions are affected, which is why dopamine does not relieve every symptom.
- **"The rate model explains it all."** Findings in the thalamus are inconsistent, and in rats a sudden block of dopamine impaired movement without raising beta activity in the STN.
- **"Lewy bodies prove what killed the cells."** They mark the disease, but whether they harm, protect or both is unsettled.
- **Animals.** MPTP kills dopamine neurons in days or weeks. The human disease takes years, so the models show the *consequence* better than the *cause*.

This page explains a mechanism and gives no advice on treatment.

## Place in the wiki

[Basal ganglia](../motor-systems/basal-ganglia.md) describes the healthy circuit and [neurodegeneration](neurodegeneration.md) the general process. *Associative learning* covers the other role of dopamine, the teaching signal. *Alzheimer's disease* shows the same logic in memory circuits.
