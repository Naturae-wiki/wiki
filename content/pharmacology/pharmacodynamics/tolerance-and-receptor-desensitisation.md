---
id: pharmacology/pharmacodynamics/tolerance-and-receptor-desensitisation
title: "Tolerance and receptor desensitisation"
summary: "How repeated exposure to a drug weakens its effect, through receptor desensitisation and down-regulation, faster metabolism or physiological adaptation, and how this differs from dependence."
prerequisites: [pharmacology/pharmacodynamics/agonists-and-antagonists]
tags: [pharmacology, pharmacodynamics, tolerance, desensitisation, dependence, receptors]
aliases: [tolleranza ai farmaci, desensibilizzazione recettoriale, tolleranza farmacologica]
references:
  - title: "Opioid receptor desensitization: mechanisms and its link to tolerance"
    author: "S. Allouche, F. Noble, N. Marie"
    url: "https://doi.org/10.3389/fphar.2014.00280"
    license: "CC-BY-4.0"
    note: "Definitions, steps from phosphorylation to recycling or lysosome, down-regulation not mandatory for tolerance, cAMP overshoot, respiratory tolerance."
  - title: "GRKs as Modulators of Neurotransmitter Receptors"
    author: "E. V. Gurevich, V. V. Gurevich"
    url: "https://doi.org/10.3390/cells10010052"
    license: "CC-BY-4.0"
    note: "GRK and arrestin mechanism; time scales of minutes, hours, and days to weeks; open question of how they are linked."
  - title: "Mechanisms Underlying Tolerance after Long-Term Benzodiazepine Use: A Future for Subtype-Selective GABA(A) Receptor Modulators?"
    author: "C. H. Vinkers, B. Olivier"
    url: "https://doi.org/10.1155/2012/416864"
    license: "CC-BY-3.0"
    note: "Tolerance differs between effects of benzodiazepines; dependence without tolerance and the reverse; withdrawal opposite to the acute effect."
  - title: "Pharmacokinetics of the CYP3A4 and CYP2B6 Inducer Carbamazepine and Its Drug-Drug Interaction Potential: A Physiologically Based Pharmacokinetic Modeling Approach"
    author: "L. M. Fuhr, F. Z. Marok, N. Hanke, D. Selzer, T. Lehr"
    url: "https://doi.org/10.3390/pharmaceutics13020270"
    license: "CC-BY-4.0"
    note: "Carbamazepine induces the enzymes that metabolise it (autoinduction)."
  - title: "The Generation of Nitric Oxide from Aldehyde Dehydrogenase-2: The Role of Dietary Nitrates and Their Implication in Cardiovascular Disease Management"
    author: "J. Maiuolo, F. Oppedisano, C. Carresi, M. Gliozzi, V. Musolino, R. Macrì, F. Scarano, A. Coppoletta, A. Cardamone, F. Bosco, R. Mollace, C. Muscoli, E. Palma, V. Mollace"
    url: "https://doi.org/10.3390/ijms232415454"
    license: "CC-BY-4.0"
    note: "Glyceryl trinitrate is activated by aldehyde dehydrogenase-2, which it inactivates; nitrate tolerance."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Walk into a bakery and the smell of bread is overwhelming. Ten minutes later you hardly notice it. The bread smells as before; you have changed. Cells and bodies treat many drugs in a similar way.

**Tolerance** is the weakening of an effect when a drug is present for long or given repeatedly. The same amount does less, and a larger amount is needed for the same effect. It is not one mechanism but a result that several mechanisms can produce. This page follows three: the receptor is switched off, the drug is removed faster, or the body pushes back.

## The receptor is switched off

**Desensitisation** is the loss of response of the receptor itself while the agonist is still there. Ligand-gated channels may simply close although the agonist remains bound. For G-protein-coupled receptors, introduced in [receptors and second messengers](../../physiology/cell-physiology/receptors-and-second-messengers.md), a chain of steps is known.

1. An agonist activates the receptor, and the G protein signals.
2. A **G-protein-coupled receptor kinase** (GRK) recognises the *active* receptor and attaches phosphate groups to its inner side.
3. The protein **arrestin** binds to the phosphorylated, active receptor. It occupies the place of the G protein, and the signal through the G protein stops. The receptor is *uncoupled*.
4. Arrestin links the receptor to the machinery that folds the membrane inwards, and the receptor is taken into the cell.
5. There it is either freed of its phosphate and **recycled** to the surface, or sent to the lysosome and broken down.

Because the kinase prefers active receptors, those in use are switched off. This form is called *homologous*. If instead activation of one receptor turns off others as well, it is *heterologous*.

When more receptors are lost than are made, their total number falls: **down-regulation**. The steps have different clocks. Phosphorylation and arrestin binding take minutes, uptake and down-regulation hours. Recovery is quick if receptors are recycled, and slow if new ones must be made.

![Left: life cycle of a receptor. An agonist activates it, a kinase adds phosphate, arrestin replaces the G protein, the receptor is taken into the cell and is either recycled to the membrane or broken down in the lysosome, while new receptors are made. Right: computed effect of a drug present from day 0 to day 10. The drug's own push stays at 10 units, adaptation grows towards 8, and the observed effect falls from 10 to about 2. When the drug stops, the effect jumps to about minus 8 and fades over days.](../../../figures/pharmacology/pharmacodynamics/desensitisation-and-adaptation.svg)

## Worked example 1: losing receptors

Let receptors be made at a constant rate $s$ and removed with rate constant $k_0$. While the agonist is present an extra loss $k_1$ is added (taken as constant). The number $N$ of receptors obeys

$$
\frac{\dd N}{\dd t} = s - (k_0 + k_1)N ,
$$

and in the steady state $N = s/(k_0+k_1)$. Compared with the number before, $N_0 = s/k_0$, the share left is

$$
q = \frac{k_0}{k_0+k_1} .
$$

With $k_0 = 0.05$ per hour and $k_1 = 0.45$ per hour (invented), $q = 0.10$: nine receptors in ten are lost. After the agonist is gone the deficit shrinks with $k_0$ alone, with a half-life of $\ln 2/0.05 = 14$ hours.

What does this do to the effect? That depends on the receptor reserve. A simple model gives the effect of an agonist, as a share of the greatest response of the tissue, as

$$
E = \frac{\tau x}{1+(1+\tau)x},\qquad x = \frac{[\mathrm A]}{K_A},
$$

where $\tau$ is proportional to the number of receptors. (It is derived on the page *dose-response relationship*.) Compare two tissues at $x=1$:

| | before | after losing 90 % of receptors |
|---|---|---|
| large reserve, $\tau = 99$ | 98 % | $\tau = 9.9$: 83 % |
| small reserve, $\tau = 3$ | 60 % | $\tau = 0.3$: 13 % |

The same loss costs one tissue about a seventh of its effect and the other nearly four fifths. One drug can therefore show strong tolerance for one effect and little for another. It also follows that an agonist of low efficacy, with a small $\tau$, loses more than one of high efficacy in the same tissue.

**Check.** With $k_1=0$, $q=1$ and nothing changes. For $\tau\ll1$ the effect is proportional to $\tau$, so it falls by the same 90 % as the receptors.

## The drug is removed faster

In **pharmacokinetic** tolerance the receptor may be unchanged, but less drug reaches it. Some drugs make the liver produce more of the enzymes that break them down. Carbamazepine is the classic case: it induces CYP3A4 and CYP2B6, which take part in its own metabolism.

If a drug is supplied at a constant rate and removed with clearance $CL$, supply and removal balance at the concentration rate$/CL$. Doubling the clearance halves the concentration. The curve of effect against *concentration* has not moved; the curve against *dose* has. This is how the two kinds of tolerance are told apart: measure the concentration.

## The body pushes back

A drug that disturbs a regulated quantity is met by the [feedback](../../physiology/homeostasis/homeostasis-and-feedback.md) that normally keeps it steady. Suppose that the drug pushes with constant strength $D$ and that the body builds up an opposing adaptation $A$, which moves with rate constant $k$ towards a fraction $g$ of the push:

$$
y = D - A, \qquad \frac{\dd A}{\dd t} = k\,(gD - A).
$$

**While the drug is present**, starting from $A=0$, the solution is $A = gD(1-e^{-kt})$, and the observed effect is

$$
y = D\big(1 - g + g\,e^{-kt}\big).
$$

It starts at $D$ and sinks to $(1-g)D$: tolerance.

**When the drug stops**, its push vanishes at once, but the adaptation fades slowly. What remains is $y = -A$, an effect of *opposite sign*: a **rebound**.

With $D=10$, $g=0.8$ and $k=0.5$ per day (invented) the effect falls from 10 to 2.1 in ten days. On stopping it jumps to $-7.9$, and two days later it is still $-2.9$. No receptor has been lost in this model.

**Check.** For $g=0$ there is neither tolerance nor rebound. For $g=1$ the effect vanishes entirely in time, and the rebound is as large as the original effect.

Real examples are mixtures. After long exposure to morphine, cells make more cAMP than normal once it is withdrawn: a pathway that was held down has been strengthened. With glyceryl trinitrate, the enzyme that activates the drug, aldehyde dehydrogenase-2, is inactivated by it, and the sympathetic nervous system also becomes more active.

## Tolerance is not dependence

**Physical dependence** means that the body has adapted so that stopping the drug causes withdrawal symptoms. These are often opposite to the drug's first effects, as the model predicts. It may share a mechanism with tolerance, but the two do not always go together. For benzodiazepines, dependence has been described without tolerance, and tolerance without dependence.

Neither word means **addiction**, which is defined by behaviour: compulsive use despite harm. A person may develop tolerance or withdrawal symptoms while using a medicine exactly as intended.

## Why it matters that effects differ

With benzodiazepines, tolerance to the sedative effect develops fairly quickly, to the antiseizure effect more slowly, and to the effect on anxiety little if at all. With opioids, tolerance to slowed breathing is smaller than to pain relief. As more is needed for the wanted effect, the distance to the dangerous one shrinks. This has been proposed as one reason for fatal overdoses.

## Misconceptions and limits

- *"Tolerance means that the receptors are gone."* Uncoupled receptors may still be there, and with opioids down-regulation is not required for tolerance.
- *"Desensitisation in minutes explains tolerance over weeks."* It may start the process. How the fast molecular steps lead to changes lasting weeks is not settled.
- *"Tolerance to one effect is tolerance to all."* See the section above.
- *"A weaker effect always means tolerance."* The disease may have progressed, or the drug may no longer be taken or absorbed as before.
- **Limits.** Much of the molecular evidence comes from cultured cells and mice. In mice without arrestin-3, tolerance to morphine was reduced, but not that to fentanyl or methadone, so one mechanism does not cover even one class of drugs. Both models here are sketches with invented numbers.

## Place in the wiki

The page adds time to [agonists and antagonists](agonists-and-antagonists.md): the efficacy and the number of receptors defined there are not constant. The model of receptor reserve is worked out in *dose-response relationship*, the shrinking margin of safety in *therapeutic index*, enzyme induction in *hepatic drug metabolism*, and the drugs used as examples in *opioid analgesics* and *sedative-hypnotic drugs*.
