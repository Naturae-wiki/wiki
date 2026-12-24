---
id: pathology/inflammation-and-repair/pathological-fibrosis
title: "Fibrosis"
summary: "Excess collagen deposition driven by persistent injury and TGF-beta-activated fibroblasts, which distorts tissue architecture and underlies cirrhosis, pulmonary fibrosis and chronic kidney disease."
prerequisites: [pathology/inflammation-and-repair/tissue-regeneration-and-repair, pathology/inflammation-and-repair/chronic-inflammation]
tags: [pathology, fibrosis, collagen, myofibroblast, tgf-beta, cirrhosis, extracellular-matrix]
aliases: [fibrosi, fibrosi patologica, sclerosi d'organo]
references:
  - title: "Noncoding RNAs: Master Regulator of Fibroblast to Myofibroblast Transition in Fibrosis"
    author: "H. Zhang, Y. Zhou, D. Wen, J. Wang"
    url: "https://doi.org/10.3390/ijms24021801"
    license: "CC-BY-4.0"
    note: "Myofibroblasts and what they do; TGF-beta receptors II and I, SMAD2/3 with SMAD4, transcription of fibrotic genes."
  - title: "Liver Fibrosis Resolution: From Molecular Mechanisms to Therapeutic Opportunities"
    author: "Q. Pei, Q. Yi, L. Tang"
    url: "https://doi.org/10.3390/ijms24119671"
    license: "CC-BY-4.0"
    note: "Stellate cells in the healthy and injured liver, regression after removal of the cause."
  - title: "Fibrosis and Hepatocarcinogenesis: Role of Gene-Environment Interactions in Liver Disease Progression"
    author: "A. Banerjee, P. Farci"
    url: "https://doi.org/10.3390/ijms25168641"
    license: "CC-BY-4.0"
    note: "Metalloproteinases and their inhibitors, regression after antiviral therapy, share of people with cirrhosis in whom fibrosis does not regress."
  - title: "LOXL2-A New Target in Antifibrogenic Therapy?"
    author: "A. Puente, J. I. Fortea, J. Cabezas, M. T. Arias Loste, P. Iruzubieta, S. Llerena, P. Huelin, E. Fábrega, J. Crespo"
    url: "https://doi.org/10.3390/ijms20071634"
    license: "CC-BY-4.0"
    note: "Fibrosis as a dynamic process, fate of stellate cells and macrophages in regression, portal hypertension, new vessels and point of no return."
  - title: "Pulmonary Stretch and Lung Mechanotransduction: Implications for Progression in the Fibrotic Lung"
    author: "A. Marchioni et al."
    url: "https://doi.org/10.3390/ijms22126443"
    license: "CC-BY-4.0"
    note: "Epithelial micro-injury, type 2 cells, fibroblastic foci, stiffness, honeycombing, mechanical strain as a cause of further damage."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A plaster cast is useful for some weeks around a broken arm. Suppose the plasterer never left, and went on adding layers year after year: the limb would end up protected from everything and able to do nothing. **Fibrosis** is repair that does not stop. The material is the same as in an ordinary scar, collagen above all, and so are the cells that make it. What differs is the control. This page explains who makes the matrix, what keeps production going, why the organ fails, and how far the process can be undone.

## Definition

Fibrosis is the accumulation of excess connective tissue matrix, mainly fibrillar collagen, in an organ or tissue, to a degree that disturbs its structure. It is a process and a finding, not a single disease.

It continues the two pages before it. [Tissue repair](tissue-regeneration-and-repair.md) ends in a small, mature scar when the injury happens once. In [chronic inflammation](chronic-inflammation.md) injury and repair overlap for years, and the scars add up. Some words name fibrosis in particular places. *Cirrhosis* is the advanced stage in the liver, in which bands of scar enclose nodules of regenerating cells. *Glomerulosclerosis* is scarring of the filters of the kidney.

## Mechanism, step by step

1. **Repeated injury.** A virus, alcohol, high glucose, inhaled dust or an unknown cause damages the epithelium again and again.
2. **Alarm and recruitment.** Injured epithelium and macrophages release signals, of which **TGF-β** is the most important; PDGF makes fibroblasts multiply.
3. **Activation of stored TGF-β.** Cells secrete TGF-β wrapped in a second protein that keeps it inactive, and this package is fastened to the matrix. Integrins on epithelial cells can set it free. A tissue thus carries a loaded store of the signal.
4. **Transformation.** TGF-β binds its receptors. These add phosphate to the proteins **SMAD2** and **SMAD3**, which join SMAD4, enter the nucleus and switch on genes for collagen and for contractile fibres. The cell is now a **myofibroblast**. It derives mostly from fibroblasts and similar cells already resident in the tissue; how much other cells contribute is debated.
5. **Deposition.** Myofibroblasts secrete collagen. The enzymes of the **lysyl oxidase** family tie the fibres together by cross-links, which makes them stiffer and harder to digest.
6. **Too little removal.** Matrix is normally renewed: **matrix metalloproteinases** (MMPs) cut it. In fibrosis their inhibitors, the **TIMPs**, increase, so that removal lags behind.
7. **Failure to stand down.** After ordinary repair most myofibroblasts die by apoptosis. In fibrosis they persist.

**Why it feeds itself.** Matrix is not an inert filler. Stiff matrix strains the cells attached to it, activates more fibroblasts and helps to release stored TGF-β. Thick matrix also hinders the diffusion of oxygen, and cells that lack oxygen are injured in turn. These are loops of *positive* feedback.

![Two graphs from an illustrative model. Left, rate against collagen in the tissue, normal equal to 1: a dashed line for removal and a solid S-shaped curve for production cross at three points, healthy at 1.0, threshold at 2.8 (open circle) and fibrosis at 4.6. Right, collagen against time: after an injury lasting 1.5 collagen lifetimes the level peaks at 2.1 and falls back to 1; after an injury lasting 4 it has passed the threshold and stays near 4.6 by itself.](../../../figures/pathology/inflammation-and-repair/fibrosis-threshold.svg)

## Worked example: a balance, then a threshold

Let $C$ be the amount of collagen in a tissue, with $C = 1$ in health. Cells make it at a rate $p$, and a fraction $k$ is removed per unit time:

$$
\frac{\dd C}{\dd t} = p - kC , \qquad C^* = \frac{p}{k} .
$$

The steady amount $C^*$ is a *ratio*. If production doubles and removal is halved, $C^* = 2/0.5 = 4$ times the normal. Two moderate changes give a large effect, and both are targets for repair.

With constant $p$ and $k$, though, the tissue would always recover once the injury ended. To see what feedback does, measure time in mean lifetimes of collagen, so that $k = 1$, and let production rise with the matrix already present:

$$
p(C) = 0.95 + 4.3\,\frac{C^4}{3^4 + C^4} .
$$

The numbers are chosen for illustration; only the S shape matters.

| $C$ | production $p$ | removal $kC$ | the tissue |
|---|---|---|---|
| 1 | 1.00 | 1 | stays healthy |
| 2 | 1.66 | 2 | returns to 1 |
| 3 | 3.10 | 3 | goes on to fibrosis |
| 4 | 4.22 | 4 | goes on to fibrosis |
| 5 | 4.76 | 5 | falls to 4.6 |

Between 2 and 3 lies a **threshold**, at $C = 2.8$. Let an injury add 1 to production. If it ends after 1.5 lifetimes, $C$ has reached 2.1, and the tissue heals. If it lasts 4 lifetimes, $C$ has passed 2.8, and fibrosis maintains itself although the cause has gone.

**Checks.** If the feedback term is removed, $p = 0.95$ and the only steady state is $C^* = 0.95$: no injury of limited duration can leave permanent fibrosis. If instead removal is increased, the outcome changes as well. For $C$ above the threshold $p(C)/C$ never exceeds 1.07 in this model, so a rise of $k$ by 10 % abolishes the fibrotic state. The real curves are not known in this detail. The model shows only that a "point of no return" can arise from feedback, without any single irreversible event.

## Three organs

| | Liver | Lung | Kidney |
|---|---|---|---|
| Typical causes | viral hepatitis, alcohol, fatty liver disease | dusts, autoimmune disease, often unknown (*idiopathic*) | diabetes, high blood pressure, glomerular disease |
| Main matrix-forming cell | hepatic stellate cell | fibroblasts of the alveolar wall | fibroblasts and pericytes between the tubules |
| What the scar disturbs | flow of blood through the sinusoids | expansion and gas exchange | filtration and the supply of the tubules |

**Liver.** In health the **stellate cells** lie between hepatocytes and sinusoids and store vitamin A. When activated they become myofibroblasts. Matrix fills the space through which plasma should reach the hepatocytes, and the sinusoid turns into an ordinary, tighter capillary. Resistance rises, and with it the pressure in the portal vein: **portal hypertension**.

**Lung.** In idiopathic pulmonary fibrosis, mainly a disease of older people, repeated small injuries seem to exhaust the type 2 cells that should renew the alveolar lining. Myofibroblasts gather in *fibroblastic foci*. The lung becomes stiff and small, and in advanced areas the airspaces are distorted into a *honeycomb*. Breathing itself then strains the tissue at the border of the scars and may damage it further.

**Kidney.** Fibrosis is the shared final appearance of chronic kidney disease of many causes: scarred glomeruli, lost tubules, fewer capillaries. *Progression of chronic kidney disease* follows this in detail.

## Can it be reversed?

For a long time fibrosis was held to be permanent. The liver has shown otherwise. When the cause is removed, for instance when a hepatitis virus is suppressed, stellate cells die or fall quiet, macrophages change from promoting scar to digesting it, and matrix can shrink. In one study without a control group, 348 people with chronic hepatitis B had a biopsy before and after five years of antiviral treatment. Of 96 who had cirrhosis at the start, 71 (74 %) no longer met the definition. Yet a review estimates that in 15 to 25 % of people with compensated cirrhosis from viral hepatitis the fibrosis does not regress even though treatment controls the virus.

Several things work against reversal: dense cross-linking, new vessels within the scar, and distorted architecture. Collagen may be digested, but a lost alveolus or nephron does not grow back with it. The lung and the kidney recover less readily than the liver.

## Misconceptions and limits

**"Fibrosis is caused by inflammation, so calming inflammation cures it."** Inflammation usually starts it. Once loops of matrix and myofibroblasts are established, they can run with little inflammation.

**"TGF-β is harmful."** It also restrains immune cells and the division of epithelium. This is why blocking it everywhere is difficult.

**"Cirrhosis and fibrosis are synonyms."** Cirrhosis needs nodules and distorted vessels as well as collagen.

**"More scar always means worse symptoms."** Organs have a reserve, and much matrix can build up silently. Where the scar lies matters as well as how much there is.

**Limits.** Many mechanisms were worked out in mice, in which fibrosis develops over weeks and often heals; in people it usually takes years.

## Place in the wiki

This page describes the unfavourable branch of [tissue regeneration and repair](tissue-regeneration-and-repair.md). *Progression of chronic kidney disease* builds on it, and matrix laid down by the same kind of cells also forms the cap of the plaque in *atherosclerosis* and stiffens the wall of the heart in *heart failure*.
