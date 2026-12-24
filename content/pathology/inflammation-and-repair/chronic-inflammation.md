---
id: pathology/inflammation-and-repair/chronic-inflammation
title: "Chronic inflammation"
summary: "Prolonged inflammation in which tissue destruction, infiltration by macrophages and lymphocytes and attempts at repair go on together, often driven by persistent infection, autoimmunity or toxins."
prerequisites: [pathology/inflammation-and-repair/acute-inflammation]
tags: [pathology, inflammation, macrophages, lymphocytes, fibrosis, autoimmunity]
aliases: [infiammazione cronica, flogosi cronica, istoflogosi]
references:
  - title: "Inflammation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Inflammation"
    license: "CC-BY-SA-4.0"
    note: "Comparison of acute and chronic inflammation by cause, cells, mediators, duration and outcome; simultaneous destruction and healing; link with cancer."
  - title: "Netrin-1: A Modulator of Macrophage Driven Acute and Chronic Inflammation"
    author: "L. Ziegon, M. Schlegel"
    url: "https://doi.org/10.3390/ijms23010275"
    license: "CC-BY-4.0"
    note: "Failed resolution, macrophages that accumulate because they do not leave or clear debris, atherosclerotic plaque, adipose tissue in obesity."
  - title: "An introduction to immunology and immunopathology"
    author: "J. S. Marshall, R. Warrington, W. Watson, H. L. Kim"
    url: "https://doi.org/10.1186/s13223-018-0278-1"
    license: "CC-BY-4.0"
    note: "Th1 cells and interferon-gamma activate macrophages, Th17 cells in continuing inflammation, regulatory T cells, autoimmunity."
  - title: "Trained Immunity and Trained Tolerance: The Case of Helicobacter pylori Infection"
    author: "M. P. Dore, G. M. Pes"
    url: "https://doi.org/10.3390/ijms25115856"
    license: "CC-BY-4.0"
    note: "Acute-on-chronic gastritis, persistence, evasion of phagocytosis; atrophy and intestinal metaplasia as outcomes, raised risk of ulcer and cancer."
  - title: "Anti-Inflammatory Neutrophil Functions in the Resolution of Inflammation and Tissue Repair"
    author: "W. Loh, S. Vermeren"
    url: "https://doi.org/10.3390/cells11244076"
    license: "CC-BY-4.0"
    note: "Uptake of apoptotic cells turns macrophages towards repair; failure of clearance prolongs inflammation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Imagine a house in which a pipe keeps leaking while the builders replaster the wall. Demolition, water damage and repair go on at once, none of them finishes, and after some years the house is mostly patches. **Chronic inflammation** is this state in a tissue. The cause has not been removed, or the response will not stop, and so injury, defence and healing overlap for months or years. It is less spectacular than acute inflammation, often painless and unnoticed, and it is behind much long-term disease. This page explains what sustains it, which cells take part and what it leaves behind.

## Definition

Chronic inflammation is inflammation of long duration in which three processes occur at the same time:

1. **infiltration by mononuclear cells**: macrophages, lymphocytes and plasma cells;
2. **tissue destruction**, caused by the persisting agent and by the inflammatory cells themselves;
3. **attempts at repair**, with new small vessels and deposition of collagen.

Duration alone does not define it; the combination does. It can follow [acute inflammation](acute-inflammation.md) that fails to resolve, or begin quietly without any acute phase.

| | Acute | Chronic |
|---|---|---|
| Onset | minutes to hours | often slow and insidious |
| Duration | days | months to years |
| Main cells | neutrophils | macrophages, lymphocytes, plasma cells |
| Vessels | dilated, leaky | new ones formed |
| Tissue damage | usually limited | often progressive |
| Usual sequel | resolution | scarring, loss of function |

## Why it does not stop

- **Persistent infection.** Some microbes resist killing, and *Mycobacterium tuberculosis* even lives inside macrophages.
- **Immune reactions against harmless targets.** In autoimmune disease the target is the body itself, which cannot be eliminated. In inflammatory bowel disease, microbes of the gut appear to be involved.
- **Prolonged exposure to a toxic or indigestible material**, such as inhaled silica, or cholesterol accumulated in the wall of an artery.
- **Failure of resolution.** The cause is gone, but dead cells are not cleared, or macrophages do not leave.

## The cells and their conversation

**Macrophages** lead. They derive largely from blood monocytes, and in a tissue can live far longer than neutrophils. Depending on the signals received they lean towards one of two tasks. Microbial products and **interferon-γ** push them towards killing: they produce oxidants, proteases, TNF and IL-1. The uptake of apoptotic cells, and cytokines such as IL-4 and IL-10, push them towards repair: they produce TGF-β and other growth factors. In a real tissue there is a range between the two, and both activities can be present side by side.

**Lymphocytes** keep the process going through a loop:

1. macrophages present antigen to T cells and release cytokines that stimulate them;
2. T cells of the Th1 type answer with interferon-γ, which activates macrophages, while Th17 cells release IL-17, which recruits more leukocytes;
3. activated macrophages present more antigen and release more cytokines.

This is positive feedback. It is useful against a microbe that hides in cells and dangerous when the antigen is permanent. Regulatory T cells and IL-10 normally restrain it.

**Plasma cells** make antibodies on the spot. **Eosinophils** are prominent in allergy and in infections by parasitic worms, and **mast cells** take part as well. Neutrophils need not be absent: when acute damage continues within a chronic process, one speaks of *acute-on-chronic* or active chronic inflammation. In one special form, *granulomatous inflammation*, macrophages gather in compact nodules around something they cannot destroy.

## Worked example: a balance of arrivals and departures

Let $M$ be the number of macrophages in a piece of tissue. Monocytes arrive at a rate $I$, and macrophages leave or die at a rate $k$ per cell per day (in a short time $\dd t$, each has the probability $k\,\dd t$). If they do not divide,

$$
\frac{\dd M}{\dd t} = I - kM .
$$

While the cause lasts, $M$ approaches the plateau

$$
M^* = \frac{I}{k} .
$$

Measure cells in units of one day's arrivals, so that $I = 1$ per day, and choose $k = 0.5\unit{day^{-1}}$ for illustration. Then $M^* = 2$.

- **Cause removed on day 3.** By then $M = 2\,(1 - e^{-1.5}) = 1.55$. Arrivals stop and $M$ falls by half every $\ln 2/0.5 = 1.4$ days. On day 10 it is $1.55\,e^{-3.5} = 0.047$: the infiltrate has practically gone.
- **Cause persists.** $M$ climbs to 2 and stays there as long as the cause lasts.
- **Exit is halved.** With $k = 0.25\unit{day^{-1}}$ the plateau doubles to 4, although no more cells arrive than before.

![Graph of macrophages in the tissue, in units of one day's arrivals, against time from 0 to 14 days. The solid curve, cause removed on day 3, rises to 1.55 and then halves every 1.4 days until almost nothing is left. The dashed curve, cause persists, rises and levels off at 2. The dotted curve, cause persists and exit is halved, is still rising towards 4.](../../../figures/pathology/inflammation-and-repair/macrophage-balance.svg)

**Check.** If $k$ tends to 0, no cell ever leaves and $M$ grows as $It$, without a plateau. If $I = 0$ the infiltrate always disappears. A lasting infiltrate therefore needs lasting arrivals, or cells that stay for good. The model also explains why a stable picture under the microscope is not a quiet one: at the plateau cells are replaced all the time, here one day's arrivals equal half of the cells present. In the atherosclerotic plaque, impaired departure of macrophages is thought to be part of the problem.

## A case: the stomach and *Helicobacter pylori*

This bacterium lives in the mucus of the stomach, where the acid does not easily reach it, and hinders its own destruction by phagocytes. After an acute phase, which often passes unnoticed, infection usually lasts for decades unless treated. The mucosa contains lymphocytes, plasma cells and macrophages, with neutrophils as a sign of continuing activity.

All three parts of the definition are present: the infiltrate, the damage to glands, and the attempts to replace them. In some people the glands are gradually lost (**atrophy**), or are replaced by epithelium of intestinal type (**metaplasia**). The infection raises the risk of peptic ulcer and of stomach cancer, but only a minority of infected people develop either. The same infection thus leads to different ends, depending on the strain, the host and the environment.

## What it leaves behind

- **Fibrosis.** TGF-β makes fibroblasts lay down collagen. A scar holds the tissue together but cannot do its work; see *fibrosis*.
- **Loss of function** of the organ, as in cirrhosis of the liver.
- **Cancer.** Cells that divide repeatedly to replace losses, in the presence of oxidants that damage DNA, have more chances to acquire mutations. Ulcerative colitis, viral hepatitis and the gastritis above all raise the risk. One estimate attributes to inflammation 15 to 25 % of human cancers; figures of this kind depend heavily on what is counted.
- **Effects at a distance**, such as anaemia and weight loss, through cytokines in the blood.

## Misconceptions and limits

**"Chronic means acute inflammation that has gone on too long."** Sometimes. Rheumatoid arthritis and atherosclerosis typically start without a recognisable acute stage.

**"Chronic means severe."** The word refers to time and pattern. Damage is often slow, and symptoms may be slight until much tissue is lost.

**"Macrophages are the villains."** They destroy tissue, but they also clear debris and direct repair.

**Limits of the model.** It has one kind of cell and constant rates. In reality arrivals depend on the cells already there, through the loop described above, and in some tissues macrophages multiply on the spot.

**A loose label.** "Chronic low-grade inflammation", used of obesity and ageing, usually means slightly raised markers in blood and an altered population of cells in tissue. It is a looser notion than the histological one used here.

## Place in the wiki

This page continues [acute inflammation](acute-inflammation.md). *Granulomatous inflammation* treats its most distinctive form, *tissue regeneration and repair* and *fibrosis* its sequel, *systemic effects of inflammation* its reach beyond the tissue, and *atherosclerosis* its most common consequence in arteries.
