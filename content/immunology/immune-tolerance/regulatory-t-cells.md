---
id: immunology/immune-tolerance/regulatory-t-cells
title: "Regulatory T cells"
summary: "A T cell population, marked by the transcription factor FOXP3, that suppresses immune responses and maintains self-tolerance."
prerequisites: [immunology/immune-tolerance/peripheral-tolerance]
tags: [immunology, regulatory-t-cells, foxp3, tolerance, interleukin-2]
aliases: [linfociti T regolatori, cellule Treg]
references:
  - title: "IPEX Syndrome: Genetics and Treatment Options"
    author: "I. Ben-Skowronek"
    url: "https://doi.org/10.3390/genes12030323"
    license: "CC-BY-4.0"
    note: "FOXP3 gene and protein, inheritance, age at onset, frequency of the main features, IPEX-like syndromes without a FOXP3 variant."
  - title: "Peripheral tolerance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Peripheral_tolerance"
    license: "CC-BY-SA-4.0"
    note: "Role of regulatory T cells in peripheral tolerance; Nobel Prize of 2025 to Brunkow, Ramsdell and Sakaguchi."
  - title: "Regulation of the Germinal Center Response"
    author: "M. Stebegg, S. D. Kumar, A. Silva-Cayetano, V. R. Fonseca, M. A. Linterman, L. Graca"
    url: "https://doi.org/10.3389/fimmu.2018.02469"
    license: "CC-BY-4.0"
    note: "Follicular regulatory T cells and their control of the germinal centre."
  - title: "Tolerance through Education: How Tolerogenic Dendritic Cells Shape Immunity"
    author: "M. P. Domogalla, P. V. Rostan, V. K. Raker, K. Steinbrink"
    url: "https://doi.org/10.3389/fimmu.2017.01764"
    license: "CC-BY-4.0"
    note: "Induction of regulatory T cells by dendritic cells, with TGF-beta and retinoic acid."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most cells of the immune system are described by what they attack. **Regulatory T cells**, or **Treg cells**, are described by what they prevent. They recognise antigens, many of them the body's own, and answer by calming the cells around them. If they are missing from birth, the rest of the immune system turns against the gut, the skin and the glands within the first months of life.

They are less like police who arrest a suspect and more like people who keep a crowd calm. Few in number, they change the conditions in which everybody else acts: how much growth factor is available, how many encouraging signals a dendritic cell shows, which messages are in the air.

## What defines them

Most are CD4 T cells, with a T cell receptor like others. Two features mark them.

- **FOXP3** is a transcription factor whose gene lies on the X chromosome. It holds down genes for aggression, among them the gene for IL-2, and supports those for suppression. In mice and people without working FOXP3, functional Treg cells are lacking.
- **CD25**, the α chain of the IL-2 receptor, is present in large amounts. It gives the receptor a high affinity, so that the cell can take up IL-2 when there is little of it.

The combination has a consequence. A Treg cell needs IL-2 to survive but makes hardly any. It lives on what activated T cells around it produce, and so its numbers and activity rise when a response begins. Suppression follows activation like a shadow.

In human blood about 5 to 10 % of CD4 cells are Treg cells; values depend on age, health and the definition used.

## Where they come from

1. **In the thymus.** During [negative selection](central-tolerance.md) some cells that bind self fairly strongly are not deleted but switch on FOXP3. They are **thymic** Treg cells, and mostly recognise self.
2. **In the periphery.** A naive CD4 cell that meets its antigen on a calm dendritic cell, with TGF-β present, can also switch on FOXP3. Retinoic acid, made from vitamin A by some dendritic cells, favours this. Such **peripheral** Treg cells are important in the gut, where food and harmless microbes must be tolerated although they are not self.

TGF-β thus stands at a fork. Alone with IL-2 it favours Treg cells; together with IL-6, a sign of inflammation, it favours the Th17 cells described with the *helper T cell subsets*.

No single marker separates the two origins reliably.

## How they suppress

- **Consumption.** They take up IL-2 and leave less for other T cells.
- **Stripping the dendritic cell.** They carry **CTLA-4** at all times. It binds CD80 and CD86 more tightly than CD28 does, and can pull them off the dendritic cell. The next T cell that arrives finds less co-stimulation. In mice, removing CTLA-4 from the Treg cells alone causes fatal autoimmune disease.
- **Calming messages.** They release IL-10, TGF-β and IL-35, and enzymes on their surface make adenosine, which also restrains T cells.
- **Killing.** They can kill some cells with granzyme and perforin.

Which of these matters most depends on the tissue and the situation. Several usually act together. A Treg cell has to be activated through its own receptor, but can then restrain neighbours that recognise other antigens, the **bystander effect**. It is why a tolerance to one antigen can protect a whole tissue.

Some Treg cells specialise. **Follicular** ones enter the [follicle](../antigen-presentation/lymphoid-organs.md) and limit the germinal centre. Others live in tissues such as fat and skin, where they also take part in repair.

![Top left, a regulatory T cell and four actions: it takes up IL-2 and leaves less for other T cells; with CTLA-4 it pulls CD80 and CD86 off a dendritic cell; it releases the calming cytokines IL-10 and TGF-beta; it can kill with granzyme and perforin. Bottom left, two origins: young cells in the thymus with a fairly strong bond to self, and naive CD4 cells in the tissues that meet antigen with TGF-beta. Right, range of IL-2 in cell diameters against the share of consuming cells from 0 to 30 percent: 15.7 at 5 percent, 11.1 at 10 percent, 9.0 at 15 percent; a measured value at 10 percent, 13.5 plus or minus 1.6, lies somewhat above the line.](../../../figures/immunology/immune-tolerance/regulatory-t-cells-and-il2.svg)

## Worked example: few cells, long reach

Why can a small minority matter? The *cytokines* page gives the distance that IL-2 travels before it is consumed, $\lambda = \sqrt{D/(nk)}$, where $n$ is the density of consuming cells, $D$ the diffusion coefficient and $k$ the uptake per cell. If a share $f$ of all cells consumes, $n$ is proportional to $f$, and

$$
\lambda(f) = \frac{\lambda_1}{\sqrt{f}} .
$$

In layers of cells that all consumed IL-2, Oyler-Yaniv and colleagues measured $\lambda_1 = 3.5$ cell diameters in 2017. They put Treg cells at 5 to 15 % of the helper T cells in a lymphoid organ. Take a region packed with helper cells in which Treg cells are the only consumers:

| Share $f$ | Range $\lambda$, cell diameters | Volume, relative to $f = 5\,\%$ |
|---|---|---|
| 5 % | 15.7 | 1 |
| 10 % | 11.1 | 0.35 |
| 15 % | 9.0 | 0.19 |

The volume goes as $\lambda^3$, that is as $f^{-3/2}$. Three times as many Treg cells shrink the region that one IL-2 source can reach by $3^{3/2} = 5.2$. A modest change in a small population has a large effect on who hears the signal.

**Checks.** At $f = 1$ the formula gives back 3.5. As $f \to 0$ the range grows without limit: without consumers IL-2 spreads through the whole tissue, and even distant T cells are stimulated. At $f = 10\,\%$ the measured value was $13.5\pm 1.6$ against 11.1 from the formula, the right size but not an exact match.

**What the example leaves out.** Activated T cells also raise CD25 and consume IL-2. And consumption is one mechanism among several: a mouse whose Treg cells lack CTLA-4 is not saved by their appetite for IL-2.

## When they are missing

**IPEX syndrome** stands for *immune dysregulation, polyendocrinopathy, enteropathy, X-linked*. It is caused by variants in *FOXP3*, and is estimated to affect fewer than one person in a million. Because the gene lies on the X chromosome, almost all those affected are boys. The illness usually begins in the first year of life. In a review of 195 published cases the gut was involved in 97.7 % of cases, the skin in 62.1 % and endocrine glands in 53.3 %. Type 1 diabetes in the first months is typical, and IgE is often high. Mice with a defect in the same gene, called *scurfy*, have a similar disease.

Women with one altered copy are usually well. Each of their cells uses one X chromosome, and conventional T cells are found with either copy in use, but their Treg cells are those that use the healthy one. These evidently suffice to restrain all the others. The defect is in the control, not in the cells controlled.

About half of the children with this picture in one study had no variant in *FOXP3*. Some had changes in other genes of the same circuit, such as *IL2RA*, which encodes CD25, and *CTLA4*. The first two mechanisms above thus have their human counterparts.

## Too much of a good thing

Treg cells also collect in many tumours and restrain T cells that could attack them. What protects the healthy tissue here protects the cancer. In persistent infections they can limit both the damage and the clearance of the microbe. Whether more or fewer Treg cells would be desirable depends on the situation, and changing their number for treatment is a subject of research.

## Misconceptions and limits

- *"FOXP3 means Treg cell."* In mice this is a good rule. Human T cells can make some FOXP3 for a short time after activation without becoming suppressive. A stable state also requires lasting changes in the packing and methylation of DNA.
- *"Treg cells are the only suppressors."* Other cells, such as T cells that make much IL-10 without FOXP3, and some B cells and macrophages, restrain responses too.
- *"Autoimmune disease means too few Treg cells."* In common autoimmune diseases their number is often normal. They may work less well, or the other T cells may resist them.
- *"They suppress everything at all times."* Strong inflammation, with much co-stimulation and IL-6, can override them. Otherwise no infection could be fought.
- **Limits.** The clearest experiments remove the cells or a gene in mice. Human evidence rests on rare disorders and on blood, whereas most Treg cells act in tissues.

## A note on history

Suppressor T cells were discussed in the 1970s, but the idea lost credit for want of a marker. In the 1990s Shimon Sakaguchi and colleagues identified CD4 cells with CD25 that prevent autoimmunity in mice. Mary Brunkow and Fred Ramsdell found the gene behind the scurfy mouse, and its human counterpart was linked to IPEX. The three received the Nobel Prize in Physiology or Medicine in 2025.

## Place in the wiki

This page completes the survey of [peripheral tolerance](peripheral-tolerance.md) with its third party. It adds the fifth group to the *helper T cell subsets*. The consequences of failure continue in *autoimmunity* and *primary immunodeficiencies*, and the attempts to obtain tolerance to a transplant in *allorecognition*.
