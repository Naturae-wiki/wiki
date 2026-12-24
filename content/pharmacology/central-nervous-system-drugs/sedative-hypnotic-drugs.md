---
id: pharmacology/central-nervous-system-drugs/sedative-hypnotic-drugs
title: "Sedative-hypnotics and anxiolytics"
summary: "How benzodiazepines, barbiturates and related drugs enhance chloride currents through GABA-A receptors to reduce anxiety and induce sleep, and why they cause tolerance and dependence."
prerequisites: [neuroscience/neurons-and-synapses/synaptic-transmission, pharmacology/pharmacodynamics/tolerance-and-receptor-desensitisation]
tags: [pharmacology, nervous-system, sedatives, anxiolytics, gaba, dependence]
aliases: [farmaci sedativo-ipnotici, ansiolitici, benzodiazepine e barbiturici]
references:
  - title: "Mechanisms Underlying Tolerance after Long-Term Benzodiazepine Use: A Future for Subtype-Selective GABA(A) Receptor Modulators?"
    author: "C. H. Vinkers, B. Olivier"
    url: "https://doi.org/10.1155/2012/416864"
    license: "CC-BY-3.0"
    note: "Receptor subunits and binding site, effects by alpha subtype, zolpidem and zaleplon, tolerance by effect, withdrawal, adverse effects."
  - title: "GABAA receptor subtypes and benzodiazepine use, misuse, and abuse"
    author: "E. Engin"
    url: "https://doi.org/10.3389/fpsyt.2022.1060949"
    license: "CC-BY-4.0"
    note: "Opening frequency, left shift with unchanged maximum, binding sites, misuse with opioids, withdrawal including seizures."
  - title: "Pediatric Epilepsy Mechanisms: Expanding the Paradigm of Excitation/Inhibition Imbalance"
    author: "L.-R. Shao, C. W. Habela, C. E. Stafstrom"
    url: "https://doi.org/10.3390/children6020023"
    license: "CC-BY-4.0"
    note: "Phenobarbital prolongs opening, benzodiazepines raise its frequency; GABA depolarises early in development; shunting."
  - title: "Barbiturate"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Barbiturate"
    license: "CC-BY-SA-4.0"
    note: "Direct opening at high concentration, toxicity in overdose, additive effect with other depressants, enzyme induction, dependence."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A room full of talking people can be calmed in two ways. One can hand a louder microphone to those who are already asking for silence, or one can switch off the lights whether or not anybody asked. Drugs that sedate do both kinds of thing to the brain, and much of the difference in their danger comes from which of the two they do.

An **anxiolytic** reduces anxiety, a **sedative** reduces alertness and activity, and a **hypnotic** brings on sleep. The three words name effects, not separate groups of drugs: many substances do all three as their concentration rises. The two classical classes are the **benzodiazepines** (diazepam, lorazepam, midazolam and others) and the older **barbiturates** (phenobarbital, pentobarbital). Both act on the same protein, the GABA-A receptor.

## The common target

GABA is the main inhibitory transmitter of the adult brain. As [synaptic transmission](../../neuroscience/neurons-and-synapses/synaptic-transmission.md) explains, a transmitter crosses the cleft and opens channels in the next cell. The GABA-A receptor is such a channel. It is a ring of five subunits around a pore that lets chloride through. The commonest form in the brain has two α, two β and one γ subunit.

GABA binds at two places, where β meets α. Benzodiazepines bind at a third, between α and γ. That site exists only if the α subunit is of type 1, 2, 3 or 5; receptors with α4 or α6 do not respond. Barbiturates bind elsewhere on the same protein. All of these drugs are **positive allosteric modulators**: they occupy a site of their own and strengthen what GABA does.

![Left: the GABA-A receptor seen from outside the cell, five circles in a ring labelled gamma, beta, alpha, beta, alpha around a chloride pore. Two triangles mark the GABA sites between beta and alpha, one diamond marks the benzodiazepine site between alpha and gamma. Right: model curves of chloride conductance against GABA concentration on a logarithmic axis. With a benzodiazepine the curve lies to the left of the curve for GABA alone but reaches the same maximum. With a high concentration of barbiturate it starts at 50 percent even with almost no GABA.](../../../figures/pharmacology/central-nervous-system-drugs/gaba-a-modulators.svg)

## Two ways of strengthening GABA

A single channel flickers between open and closed. The current it carries on average depends on how often it opens and on how long each opening lasts.

- **Benzodiazepines** make openings more *frequent*. The curve of effect against GABA concentration moves to the left, but its maximum stays the same. Without GABA they do essentially nothing.
- **Barbiturates** make each opening *longer*. At higher concentrations they also open the channel when no GABA is there. They have further targets, among them receptors for glutamate.

The chain from binding to effect then runs as follows.

1. The drug binds beside GABA, and more chloride conductance results from the same amount of transmitter.
2. In most adult neurons chloride is held low inside the cell, so its equilibrium potential lies near or below the resting potential.
3. The larger conductance ties the membrane to that potential. An excitatory input of the same size now depolarises the cell less.
4. Fewer cells reach threshold, and networks that keep a person alert or anxious become less active.

## Worked example: louder, but only if somebody speaks

Take a cell with a leak conductance of 10 units reversing at −70 mV, an excitatory input of 4 units reversing at 0 mV, and a chloride conductance $g$ reversing at −76 mV. Its threshold is −55 mV. The steady potential is the average of the reversal potentials weighted by conductance:

$$
V = \frac{10\,(-70) + 4\cdot 0 + g\,(-76)}{10 + 4 + g}\ \unit{mV}.
$$

Let $g = 10\,x/(1+x)$, where $x$ is the GABA concentration divided by its half-maximal value. In this model a benzodiazepine multiplies $x$ by 3. A high barbiturate concentration does the same and in addition holds half of the channels open. The numbers are invented; only the pattern matters.

| GABA, $x$ | drug | $g$ | $V$ |
|---|---|---|---|
| 0.1 | none | 0.9 | −51.6 mV, above threshold |
| 0.1 | benzodiazepine | 2.3 | −53.7 mV, above threshold |
| 0.2 | none | 1.7 | −52.8 mV, above threshold |
| 0.2 | benzodiazepine | 3.8 | −55.5 mV, below threshold |
| 0 | benzodiazepine | 0 | −50.0 mV, above threshold |
| 0 | barbiturate, high | 5.0 | −56.8 mV, below threshold |

At $x=0.2$ the benzodiazepine turns a firing cell into a silent one. **Check the two ends.** With no GABA the benzodiazepine changes nothing. With very much GABA, $x=100$, $g$ is 9.90 without the drug and 9.97 with it: again almost no change, because the ceiling was already reached. The barbiturate has no such brake at the lower end, since it silences the cell without any GABA.

This is the usual explanation for a clinical fact: in overdose barbiturates are more dangerous than benzodiazepines, and they cause coma, shallow breathing and death. Largely for this reason benzodiazepines replaced them in routine use.

## Effects and subtypes

Benzodiazepines reduce anxiety, sedate, bring on sleep, impair the formation of new memories, suppress seizures and relax muscle. Experiments, mostly in genetically modified mice, link the effects to different α subunits: α1 to sedation, amnesia and part of the antiseizure action, α2 (and perhaps α3) to relief of anxiety and muscle relaxation, α5 to learning and memory. **Zolpidem** and **zaleplon** are not benzodiazepines in their chemistry but use the same site, with a preference for receptors with α1. How far the mouse results carry over to people is still being worked out.

Not every hypnotic works through GABA. Suvorexant and lemborexant, for example, block receptors for orexin, a peptide that promotes wakefulness.

## Adverse effects, tolerance and dependence

The unwanted effects are mostly the wanted ones at the wrong time: drowsiness, poor coordination, impaired memory and thinking. Accidents and hip fractures have been associated with benzodiazepine use. Barbiturates also induce liver enzymes of the cytochrome P450 family and can thereby speed up the removal of other drugs.

**Tolerance**, described in [its own page](../pharmacodynamics/tolerance-and-receptor-desensitisation.md), develops unevenly. With benzodiazepines it comes quickly for sedation and sleep and more slowly for the antiseizure effect. For the effects on anxiety and memory there is no convincing evidence of it. Convincing evidence that sleep remains improved in long-term use is also lacking.

**Dependence** shows itself when the drug is stopped or reduced abruptly. The adapted brain is left without the added inhibition, and the symptoms mirror the drug's effects: anxiety, insomnia, heightened sensitivity to stimuli and, in severe cases, seizures. Withdrawal from barbiturates can also be life-threatening. Dependence can arise without marked tolerance, and neither is the same as addiction, which is a pattern of compulsive use. Most people who take benzodiazepines for long do not keep raising the amount.

**Combinations** matter more than any one drug. Alcohol at high concentration acts on GABA-A receptors too, and opioids depress breathing by another route. Benzodiazepines and opioids are often taken together in misuse, and regulators warn of severe respiratory depression when they are combined.

## Misconceptions and limits

- *"Benzodiazepines open the channel."* They make GABA open it more often. The distinction explains the ceiling in the figure.
- *"The ceiling makes them harmless."* It limits one mechanism in one receptor. It does not protect a person who has also taken alcohol or an opioid.
- *"They act like more GABA everywhere."* Receptors without the right α and γ subunits are untouched, including many outside synapses.
- *"Chloride current always hyperpolarises."* In immature neurons chloride is higher inside, and GABA can depolarise. Even in adults much of the inhibition is shunting, as in step 3.
- **Limits.** The model treats one cell at a steady state. Real sedation is a property of networks, and sensitivity varies between people, notably with age and other medicines. The page describes mechanisms and does not compare the drugs as treatments.

## Place in the wiki

The balance of conductances comes from the [resting membrane potential](../../physiology/cell-physiology/resting-membrane-potential.md), and the idea of a modulator from [agonists and antagonists](../pharmacodynamics/agonists-and-antagonists.md). The antiseizure use of the same drugs is taken up in *Antiseizure drug mechanisms*, their interaction with morphine-like drugs in *Opioid analgesics*, and the normal course of the night in *Sleep stages and their regulation*.
